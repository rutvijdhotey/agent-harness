#!/usr/bin/env python3
"""Layer 2 trigger-routing evaluator for agent-harness skills.

Sends only skill metadata (name + description) and each prompt from
tests/routing_cases.json to a model backend, then grades exact-match accuracy
deterministically in Python.
"""

from __future__ import annotations

import argparse
from concurrent.futures import ThreadPoolExecutor
import json
import os
from pathlib import Path
import re
import sys
from typing import Callable
import urllib.error
import urllib.parse
import urllib.request

from lint_skills import _parse_frontmatter

Caller = Callable[[str, str], str]

MAX_RESPONSE_BYTES = 1_048_576  # 1 MiB
MAX_PARSE_CHARS = 4096
TOKEN_WORD_RE = re.compile(r"[a-z0-9-]+")


class _NoRedirectHandler(urllib.request.HTTPRedirectHandler):
    """Refuse HTTP redirects so API keys and URL checks cannot be bypassed."""

    def redirect_request(self, req, fp, code, msg, headers, newurl):  # type: ignore[override]
        raise urllib.error.HTTPError(req.full_url, code, f"Refusing HTTP redirect ({code})", headers, fp)


def load_skill_catalog(skills_dir: Path) -> list[dict[str, str]]:
    """Load sorted {name, description} entries from skills/*/SKILL.md."""
    catalog: list[dict[str, str]] = []
    for entry in sorted(skills_dir.iterdir()):
        if not entry.is_dir() or entry.name.startswith("."):
            continue
        skill_md = entry / "SKILL.md"
        if not skill_md.is_file():
            continue
        meta, err = _parse_frontmatter(skill_md.read_text(encoding="utf-8"))
        if err or not meta:
            raise ValueError(f"{skill_md}: {err or 'invalid frontmatter'}")
        catalog.append({"name": meta["name"], "description": meta["description"]})
    return catalog


def build_system_prompt(catalog: list[dict[str, str]]) -> str:
    """Build a compact routing prompt containing only skill names & descriptions."""
    lines = [
        "You are a skill router. Given a user request, pick the SINGLE best skill name from the list below.",
        'Respond ONLY with JSON in this exact format: {"skill": "<name>"} (or {"skill": "none"} if none apply).',
        "",
        "Available skills:",
    ]
    for item in catalog:
        lines.append(f"- {item['name']}: {item['description']}")
    return "\n".join(lines)


def parse_skill_pick(raw_response: str, valid_skills: set[str]) -> str:
    """Extract a single skill name from a bounded model response."""
    text = raw_response[:MAX_PARSE_CHARS].strip()
    # Strip optional markdown code fences before attempting JSON parse
    cleaned = text
    if cleaned.startswith("```"):
        fence_lines = [ln for ln in cleaned.splitlines() if not ln.strip().startswith("```")]
        cleaned = "\n".join(fence_lines).strip()

    candidate = ""
    start, end = cleaned.find("{"), cleaned.rfind("}")
    if 0 <= start < end:
        try:
            parsed = json.loads(cleaned[start : end + 1])
            if isinstance(parsed, dict) and isinstance(parsed.get("skill"), str):
                candidate = parsed["skill"].strip()
        except json.JSONDecodeError:
            candidate = ""

    if not candidate:
        candidate = cleaned.strip("` \n\r\t\"'")
    if candidate == "none":
        return "none"
    if candidate in valid_skills:
        return candidate
    for token in TOKEN_WORD_RE.findall(candidate.lower()):
        if token in valid_skills:
            return token
    return "invalid"


def _validate_https_url(url: str) -> str:
    parsed = urllib.parse.urlparse(url)
    if not parsed.hostname:
        raise ValueError("Endpoint URL must include a hostname")
    if parsed.username or parsed.password:
        raise ValueError("Refusing endpoint URL with embedded credentials")
    is_localhost = parsed.hostname in {"localhost", "127.0.0.1", "::1"}
    if parsed.scheme != "https" and not (parsed.scheme == "http" and is_localhost):
        safe_label = f"{parsed.scheme}://{parsed.hostname}{parsed.path}"
        raise ValueError(f"Refusing non-HTTPS endpoint URL: {safe_label}")
    return url


def _http_post_json(url: str, headers: dict[str, str], payload: dict) -> dict:
    safe_url = _validate_https_url(url)
    body = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(safe_url, data=body, headers=headers, method="POST")
    opener = urllib.request.build_opener(_NoRedirectHandler())
    try:
        with opener.open(req, timeout=30) as resp:
            raw = resp.read(MAX_RESPONSE_BYTES + 1)
            if len(raw) > MAX_RESPONSE_BYTES:
                raise RuntimeError(f"Response exceeded {MAX_RESPONSE_BYTES} byte limit")
            return json.loads(raw.decode("utf-8"))
    except urllib.error.HTTPError as exc:
        parsed = urllib.parse.urlparse(safe_url)
        safe_label = f"{parsed.scheme}://{parsed.hostname}{parsed.path}"
        detail = exc.read(300).decode("utf-8", errors="replace")
        raise RuntimeError(f"HTTP {exc.code} from {safe_label}: {detail}") from exc


def make_openai_compat_caller(model: str, base_url: str) -> Caller:
    api_key = os.environ.get("OPENAI_API_KEY", "").strip()
    if not api_key:
        raise ValueError("OPENAI_API_KEY environment variable is required for openai-compat backend")
    endpoint = _validate_https_url(base_url.rstrip("/") + "/chat/completions")

    def call(system_prompt: str, user_prompt: str) -> str:
        data = _http_post_json(
            endpoint,
            {"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"},
            {
                "model": model,
                "temperature": 0,
                "max_tokens": 32,
                "messages": [
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_prompt},
                ],
            },
        )
        return str(data["choices"][0]["message"]["content"])

    return call


def make_anthropic_caller(model: str) -> Caller:
    api_key = os.environ.get("ANTHROPIC_API_KEY", "").strip()
    if not api_key:
        raise ValueError("ANTHROPIC_API_KEY environment variable is required for anthropic backend")
    endpoint = "https://api.anthropic.com/v1/messages"

    def call(system_prompt: str, user_prompt: str) -> str:
        data = _http_post_json(
            endpoint,
            {
                "x-api-key": api_key,
                "anthropic-version": "2023-06-01",
                "Content-Type": "application/json",
            },
            {
                "model": model,
                "max_tokens": 32,
                "temperature": 0,
                "system": system_prompt,
                "messages": [{"role": "user", "content": user_prompt}],
            },
        )
        return str(data["content"][0]["text"])

    return call


def make_gemini_caller(model: str) -> Caller:
    api_key = os.environ.get("GEMINI_API_KEY", "").strip()
    if not api_key:
        raise ValueError("GEMINI_API_KEY environment variable is required for gemini backend")
    safe_model = urllib.parse.quote(model, safe="-_.")
    endpoint = f"https://generativelanguage.googleapis.com/v1beta/models/{safe_model}:generateContent"

    def call(system_prompt: str, user_prompt: str) -> str:
        data = _http_post_json(
            endpoint,
            {"x-goog-api-key": api_key, "Content-Type": "application/json"},
            {
                "systemInstruction": {"parts": [{"text": system_prompt}]},
                "contents": [{"parts": [{"text": user_prompt}]}],
                "generationConfig": {"temperature": 0, "maxOutputTokens": 32},
            },
        )
        return str(data["candidates"][0]["content"]["parts"][0]["text"])

    return call


def make_mock_caller(catalog: list[dict[str, str]]) -> Caller:
    """Offline token-overlap baseline for testing the runner pipeline without network calls."""
    skill_tokens = {
        item["name"]: set(TOKEN_WORD_RE.findall((item["name"] + " " + item["description"]).lower()))
        for item in catalog
    }

    def call(_system_prompt: str, user_prompt: str) -> str:
        prompt_words = set(TOKEN_WORD_RE.findall(user_prompt.lower()))
        best_skill = max(
            skill_tokens,
            key=lambda name: len(prompt_words & skill_tokens[name]),
        )
        return json.dumps({"skill": best_skill})

    return call


def evaluate_cases(
    catalog: list[dict[str, str]],
    cases: list[dict[str, str]],
    caller: Caller,
    *,
    workers: int = 1,
) -> dict:
    """Run all routing cases and return a deterministic score report."""
    system_prompt = build_system_prompt(catalog)
    valid_skills = {item["name"] for item in catalog}

    def run_one(case: dict[str, str]) -> dict[str, object]:
        raw = caller(system_prompt, case["prompt"])
        got = parse_skill_pick(raw, valid_skills)
        expected = case["expected_skill"]
        return {
            "prompt": case["prompt"],
            "expected": expected,
            "got": got,
            "passed": got == expected,
        }

    if workers > 1:
        with ThreadPoolExecutor(max_workers=workers) as pool:
            results = list(pool.map(run_one, cases))
    else:
        results = [run_one(case) for case in cases]

    passed = sum(1 for r in results if r["passed"])
    total = len(results)
    failures = [r for r in results if not r["passed"]]
    return {
        "total": total,
        "passed": passed,
        "accuracy": (passed / total) if total else 0.0,
        "failures": failures,
        "results": results,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Run Layer 2 trigger-routing eval for agent-harness.")
    parser.add_argument(
        "--root",
        type=Path,
        default=Path(__file__).resolve().parent.parent,
        help="Repository root directory.",
    )
    parser.add_argument(
        "--backend",
        choices=("gemini", "anthropic", "openai-compat", "mock"),
        default="gemini",
        help="Model backend to evaluate (use 'mock' for offline pipeline checks).",
    )
    parser.add_argument(
        "--model",
        default="gemini-2.5-flash",
        help="Model identifier for the selected backend.",
    )
    parser.add_argument(
        "--base-url",
        default="https://api.openai.com/v1",
        help="Base URL for openai-compat backend (HTTPS or localhost only).",
    )
    parser.add_argument(
        "--workers",
        type=int,
        default=4,
        help="Parallel worker count for API calls (default: 4).",
    )
    parser.add_argument(
        "--limit",
        type=int,
        default=0,
        help="Optional cap on number of routing cases to run (0 = all).",
    )
    parser.add_argument(
        "--min-accuracy",
        type=float,
        default=0.95,
        help="Minimum accuracy required to exit 0 (default: 0.95).",
    )
    parser.add_argument(
        "--out",
        type=Path,
        default=None,
        help="Optional path to write full JSON evaluation report.",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Print system prompt size and estimated token budget without calling any model.",
    )
    args = parser.parse_args(argv)

    catalog = load_skill_catalog(args.root / "skills")
    cases_path = args.root / "tests" / "routing_cases.json"
    cases = json.loads(cases_path.read_text(encoding="utf-8"))["cases"]
    if args.limit > 0:
        cases = cases[: args.limit]

    system_prompt = build_system_prompt(catalog)
    est_sys_tokens = max(1, len(system_prompt) // 4)
    est_total_input = est_sys_tokens * len(cases) + sum(len(c["prompt"]) // 4 for c in cases)

    if args.dry_run:
        print(f"Skills loaded: {len(catalog)} | Cases: {len(cases)}")
        print(f"System prompt: ~{est_sys_tokens} tokens | Est. total input across {len(cases)} calls: ~{est_total_input} tokens")
        return 0

    try:
        if args.backend == "mock":
            caller = make_mock_caller(catalog)
        elif args.backend == "gemini":
            caller = make_gemini_caller(args.model)
        elif args.backend == "anthropic":
            caller = make_anthropic_caller(args.model)
        else:
            caller = make_openai_compat_caller(args.model, args.base_url)
    except ValueError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2

    workers = 1 if args.backend == "mock" else max(1, args.workers)
    report = evaluate_cases(catalog, cases, caller, workers=workers)
    report["backend"] = args.backend
    report["model"] = args.model

    print(
        f"Routing eval ({args.backend}/{args.model}): "
        f"{report['passed']}/{report['total']} passed ({report['accuracy'] * 100:.1f}%)"
    )
    for fail in report["failures"]:
        print(f"  MISS: expected '{fail['expected']}', got '{fail['got']}' | {fail['prompt']}")

    if args.out is not None:
        args.out.parent.mkdir(parents=True, exist_ok=True)
        flags = os.O_WRONLY | os.O_CREAT | os.O_TRUNC | getattr(os, "O_NOFOLLOW", 0)
        fd = os.open(args.out, flags, 0o644)
        with os.fdopen(fd, "w", encoding="utf-8") as handle:
            handle.write(json.dumps(report, indent=2) + "\n")

    return 0 if report["accuracy"] >= args.min_accuracy else 1


if __name__ == "__main__":
    raise SystemExit(main())
