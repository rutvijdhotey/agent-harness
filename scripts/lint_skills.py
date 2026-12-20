#!/usr/bin/env python3
"""Layer 1 deterministic linter for the portable 3-layer agent harness."""

from __future__ import annotations

import argparse
from pathlib import Path
import re
import sys

MAX_SKILL_LINES = 80

# Generic terms that indicate model- or platform-specific leakage.
FORBIDDEN_TERMS: list[tuple[str, re.Pattern[str]]] = [
    ("Opus", re.compile(r"\bopus\b", re.IGNORECASE)),
    ("Sonnet", re.compile(r"\bsonnet\b", re.IGNORECASE)),
    ("Haiku", re.compile(r"\bhaiku\b", re.IGNORECASE)),
    ("xcrun", re.compile(r"\bxcrun\b", re.IGNORECASE)),
    ("docs.py", re.compile(r"\bdocs\.py\b", re.IGNORECASE)),
]

LINK_RE = re.compile(r"\[[^\]]*\]\(([^)]+)\)")
README_SKILL_LINK_RE = re.compile(r"\(skills/([a-z0-9-]+)/SKILL\.md\)")


def _parse_frontmatter(text: str) -> tuple[dict[str, str] | None, str]:
    lines = text.splitlines()
    if len(lines) < 3 or lines[0].strip() != "---":
        return None, "missing opening YAML frontmatter (---)"
    end_idx = None
    for idx in range(1, len(lines)):
        if lines[idx].strip() == "---":
            end_idx = idx
            break
    if end_idx is None:
        return None, "missing closing YAML frontmatter (---)"

    meta: dict[str, str] = {}
    for line in lines[1:end_idx]:
        stripped = line.strip()
        if not stripped or stripped.startswith("#"):
            continue
        if ":" not in stripped:
            continue
        key, val = stripped.split(":", 1)
        meta[key.strip()] = val.strip().strip('"').strip("'")
    return meta, ""


def _check_links(md_path: Path, repo_root: Path) -> list[str]:
    errors: list[str] = []
    text = md_path.read_text(encoding="utf-8")
    for match in LINK_RE.finditer(text):
        target = match.group(1).strip()
        if not target or target.startswith(("#", "http://", "https://", "mailto:")):
            continue
        target_no_anchor = target.split("#", 1)[0]
        if not target_no_anchor:
            continue
        resolved = (md_path.parent / target_no_anchor).resolve()
        rel = md_path.relative_to(repo_root)
        if not resolved.is_relative_to(repo_root):
            errors.append(f"{rel}: link escapes repo root -> {target}")
        elif not resolved.exists():
            errors.append(f"{rel}: broken link -> {target}")
    return errors


def _check_forbidden_terms(
    md_path: Path,
    repo_root: Path,
    extra_terms: list[tuple[str, re.Pattern[str]]] | None = None,
) -> list[str]:
    errors: list[str] = []
    text = md_path.read_text(encoding="utf-8")
    rel = md_path.relative_to(repo_root)
    terms = list(FORBIDDEN_TERMS) + (extra_terms or [])
    for label, pattern in terms:
        if pattern.search(text):
            errors.append(f"{rel}: forbidden project/model-specific term '{label}'")
    return errors


def _load_extra_terms(path: Path | None) -> list[tuple[str, re.Pattern[str]]]:
    if path is None:
        return []
    terms: list[tuple[str, re.Pattern[str]]] = []
    for line in path.read_text(encoding="utf-8").splitlines():
        word = line.strip()
        if not word or word.startswith("#"):
            continue
        terms.append((word, re.compile(rf"\b{re.escape(word)}\b", re.IGNORECASE)))
    return terms


def lint_repo(
    repo_root: Path,
    *,
    strict_readme: bool = False,
    extra_forbidden: list[tuple[str, re.Pattern[str]]] | None = None,
) -> list[str]:
    errors: list[str] = []
    repo_root = repo_root.resolve()

    skills_dir = repo_root / "skills"
    readme_path = repo_root / "README.md"
    readme_text = readme_path.read_text(encoding="utf-8") if readme_path.exists() else ""
    readme_skill_links = set(README_SKILL_LINK_RE.findall(readme_text))

    # 1. Lint every skill folder under skills/<name>/
    actual_skills: set[str] = set()
    if skills_dir.exists():
        for entry in sorted(skills_dir.iterdir()):
            if not entry.is_dir() or entry.name.startswith("."):
                continue
            actual_skills.add(entry.name)
            skill_md = entry / "SKILL.md"
            if not skill_md.exists():
                errors.append(f"skills/{entry.name}: missing SKILL.md")
                continue

            text = skill_md.read_text(encoding="utf-8")
            lines = text.splitlines()
            if len(lines) > MAX_SKILL_LINES:
                errors.append(
                    f"skills/{entry.name}/SKILL.md: {len(lines)} lines exceeds budget of {MAX_SKILL_LINES}"
                )

            meta, fm_err = _parse_frontmatter(text)
            if fm_err:
                errors.append(f"skills/{entry.name}/SKILL.md: {fm_err}")
            else:
                assert meta is not None
                name = meta.get("name", "")
                desc = meta.get("description", "")
                if not name:
                    errors.append(f"skills/{entry.name}/SKILL.md: frontmatter missing 'name'")
                elif name != entry.name:
                    errors.append(
                        f"skills/{entry.name}/SKILL.md: frontmatter name '{name}' does not match folder name '{entry.name}'"
                    )
                if not desc:
                    errors.append(f"skills/{entry.name}/SKILL.md: frontmatter missing 'description'")

            errors.extend(_check_links(skill_md, repo_root))
            errors.extend(_check_forbidden_terms(skill_md, repo_root, extra_forbidden))

            # Check reference markdown files too
            refs_dir = entry / "references"
            if refs_dir.exists():
                for ref_md in sorted(refs_dir.rglob("*.md")):
                    errors.extend(_check_links(ref_md, repo_root))
                    errors.extend(_check_forbidden_terms(ref_md, repo_root, extra_forbidden))

            if entry.name not in readme_skill_links:
                errors.append(
                    f"README.md: missing link '(skills/{entry.name}/SKILL.md)' for skill '{entry.name}'"
                )

    # 2. In strict mode, every skills/<name>/SKILL.md link in README.md must exist
    if strict_readme:
        for linked_name in sorted(readme_skill_links - actual_skills):
            errors.append(
                f"README.md: links to 'skills/{linked_name}/SKILL.md' which does not exist"
            )

    # 3. Lint principles/ and playbooks/ markdown files
    for folder in ("principles", "playbooks"):
        folder_path = repo_root / folder
        if not folder_path.exists():
            continue
        for md_file in sorted(folder_path.glob("*.md")):
            if md_file.name == "README.md":
                continue
            errors.extend(_check_links(md_file, repo_root))
            errors.extend(_check_forbidden_terms(md_file, repo_root, extra_forbidden))

    return errors


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Lint the agent-harness repository.")
    parser.add_argument(
        "--root",
        type=Path,
        default=Path(__file__).resolve().parent.parent,
        help="Repository root directory.",
    )
    parser.add_argument(
        "--strict-readme",
        action="store_true",
        help="Fail if README.md links to any skill folder that does not yet exist.",
    )
    parser.add_argument(
        "--extra-forbidden-file",
        type=Path,
        default=None,
        help="Optional newline-delimited file of additional forbidden terms.",
    )
    args = parser.parse_args(argv)
    extra_terms = _load_extra_terms(args.extra_forbidden_file)
    errors = lint_repo(args.root, strict_readme=args.strict_readme, extra_forbidden=extra_terms)
    if errors:
        for err in errors:
            print(f"ERROR: {err}", file=sys.stderr)
        print(f"\nFound {len(errors)} lint error(s).", file=sys.stderr)
        return 1
    print("OK: agent-harness lint passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
