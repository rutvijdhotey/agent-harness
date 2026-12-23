#!/usr/bin/env python3
"""Portable validator and appender for Markdown architecture/design decision logs."""

from __future__ import annotations

import argparse
from dataclasses import dataclass
from datetime import date as dt_date
import os
from pathlib import Path
import re
import stat
import sys
import tempfile

PLACEHOLDER_VALUES = {"tbd", "todo", "n/a", "na", "none", "unknown", "?", "-"}
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
ID_RE = re.compile(r"^[A-Za-z0-9_-]+$")
HEADING_RE = re.compile(r"^###\s+([A-Za-z0-9_-]+):\s+(.+)$")
TABLE_ID_RE = re.compile(r"^\s*\|[\s*`~\[]*([A-Za-z]+-?\d+)\b", re.MULTILINE)


@dataclass(frozen=True)
class DecisionEntry:
    decision_id: str
    title: str
    summary: str
    details: tuple[str, ...]
    revisit_if: str
    cost: str
    second_best: str
    decision_date: str
    delegated: bool = False
    amends: str = ""

    @property
    def status(self) -> str:
        if self.delegated:
            return f"Decided ({self.decision_date}, delegated; user may reopen)"
        return f"Decided ({self.decision_date})"


def _is_missing_or_placeholder(value: str) -> bool:
    cleaned = value.strip()
    return not cleaned or cleaned.lower() in PLACEHOLDER_VALUES


def _assert_safe_target(path: Path, root: Path | None = None) -> None:
    if path.is_symlink():
        raise ValueError(f"refusing to follow symlink: {path}")
    if root is not None:
        resolved_root = root.resolve()
        resolved_target = path.resolve()
        if not resolved_target.is_relative_to(resolved_root):
            raise ValueError(f"target {path} escapes repo root {resolved_root}")


def detect_decision_store(repo_root: Path) -> tuple[str, Path]:
    """Auto-detect the repository's decision store."""
    resolved_root = repo_root.resolve()
    arch_doc = repo_root / "docs" / "ARCHITECTURE.md"
    if not arch_doc.is_symlink() and arch_doc.is_file() and arch_doc.resolve().is_relative_to(resolved_root):
        return "d-row", arch_doc
    adr_dir = repo_root / "docs" / "adr"
    if not adr_dir.is_symlink() and adr_dir.is_dir() and adr_dir.resolve().is_relative_to(resolved_root):
        return "adr", adr_dir
    return "markdown-log", repo_root / "docs" / "DECISIONS.md"


def validate_entry(entry: DecisionEntry) -> list[str]:
    """Validate that a DecisionEntry satisfies all required fields."""
    errors: list[str] = []
    single_line_fields = {
        "decision_id": entry.decision_id,
        "title": entry.title,
        "summary": entry.summary,
        "cost": entry.cost,
        "second_best": entry.second_best,
        "revisit_if": entry.revisit_if,
        "amends": entry.amends,
    }
    for field_name, value in single_line_fields.items():
        if "\n" in value or "\r" in value:
            errors.append(f"{field_name} must be a single line (no newlines)")

    if not entry.decision_id.strip():
        errors.append("decision_id is required")
    elif not ID_RE.fullmatch(entry.decision_id.strip()):
        errors.append(f"decision_id '{entry.decision_id}' must match [A-Za-z0-9_-]+")
    if not entry.title.strip():
        errors.append("title is required")
    if _is_missing_or_placeholder(entry.summary):
        errors.append("summary is required and cannot be a placeholder")
    clean_details = [d.strip() for d in entry.details if d.strip()]
    if not clean_details:
        errors.append("at least one numbered detail is required")
    if _is_missing_or_placeholder(entry.revisit_if):
        errors.append("revisit_if is required and cannot be a placeholder")
    if _is_missing_or_placeholder(entry.cost):
        errors.append("cost is required and cannot be a placeholder")
    if _is_missing_or_placeholder(entry.second_best):
        errors.append("second_best (including why it lost) is required and cannot be a placeholder")
    if not DATE_RE.match(entry.decision_date.strip()):
        errors.append(f"decision_date must be YYYY-MM-DD (got '{entry.decision_date}')")
    return errors


def _strip_leading_number(text: str) -> str:
    return re.sub(r"^\s*\d+[.)]\s*", "", text).strip()


def format_markdown_entry(entry: DecisionEntry) -> str:
    """Render a validated DecisionEntry as a structured Markdown section."""
    lines = [
        f"### {entry.decision_id.strip()}: {entry.title.strip()}",
        "",
        f"- **Status:** {entry.status}",
    ]
    if entry.amends.strip():
        lines.append(f"- **Amends:** {entry.amends.strip()}")
    lines.append(f"- **Decision:** **{entry.summary.strip()}**")
    for idx, raw_detail in enumerate((d for d in entry.details if d.strip()), start=1):
        lines.append(f"  {idx}. {_strip_leading_number(raw_detail)}")
    lines.extend(
        [
            f"- **Cost:** {entry.cost.strip()}",
            f"- **Second best:** {entry.second_best.strip()}",
            f"- **Revisit if…:** {entry.revisit_if.strip()}",
            "",
        ]
    )
    return "\n".join(lines)


def validate_markdown_log(path: Path) -> list[str]:
    """Validate all decision sections in an existing Markdown decision log."""
    if not path.is_file():
        return [f"{path}: file does not exist"]

    text = path.read_text(encoding="utf-8")
    sections: list[tuple[str, str]] = []
    current_id: str | None = None
    current_lines: list[str] = []

    for line in text.splitlines():
        match = HEADING_RE.match(line.strip())
        if match:
            if current_id is not None:
                sections.append((current_id, "\n".join(current_lines)))
            current_id = match.group(1)
            current_lines = [line]
        elif current_id is not None:
            current_lines.append(line)

    if current_id is not None:
        sections.append((current_id, "\n".join(current_lines)))

    if not sections:
        return [f"{path}: no decision sections found (expected '### <ID>: <Title>')"]

    errors: list[str] = []
    seen_ids: set[str] = set()
    required_markers = (
        ("Status", re.compile(r"^\s*-\s*\*\*Status:\*\*\s*(.+)$", re.MULTILINE)),
        ("Decision", re.compile(r"^\s*-\s*\*\*Decision:\*\*\s*(.+)$", re.MULTILINE)),
        ("Cost", re.compile(r"^\s*-\s*\*\*Cost:\*\*\s*(.+)$", re.MULTILINE)),
        ("Second best", re.compile(r"^\s*-\s*\*\*Second best:\*\*\s*(.+)$", re.MULTILINE)),
        ("Revisit if…", re.compile(r"^\s*-\s*\*\*Revisit if(?:\u2026|\.\.\.):\*\*\s*(.+)$", re.MULTILINE)),
    )

    for decision_id, body in sections:
        if decision_id in seen_ids:
            errors.append(f"{path}: duplicate decision id '{decision_id}'")
        seen_ids.add(decision_id)
        for label, pattern in required_markers:
            match = pattern.search(body)
            if not match or _is_missing_or_placeholder(match.group(1)):
                errors.append(f"{path} ({decision_id}): missing or placeholder '{label}'")
    return errors


def _ids_only_in_table(text: str, decision_id: str) -> list[str]:
    """Return IDs of the entry's kind (same letters) that have a table row but no ### section."""
    prefix = re.match(r"[A-Za-z]*", decision_id.strip()).group(0).lower()
    sections = {m.group(1) for m in map(HEADING_RE.match, text.splitlines()) if m}
    return [
        row_id
        for row_id in TABLE_ID_RE.findall(text)
        if row_id not in sections and re.match(r"[A-Za-z]*", row_id).group(0).lower() == prefix
    ]


def _new_file_mode() -> int:
    umask = os.umask(0)
    os.umask(umask)
    return 0o666 & ~umask


def append_decision(
    target: Path,
    entry: DecisionEntry,
    *,
    dry_run: bool = False,
    root: Path | None = None,
) -> str:
    """Validate and append a DecisionEntry to target Markdown log (or preview on dry_run)."""
    _assert_safe_target(target, root=root)
    errors = validate_entry(entry)
    if errors:
        raise ValueError("; ".join(errors))

    rendered = format_markdown_entry(entry)
    existing = target.read_text(encoding="utf-8") if target.is_file() else ""

    dup_re = re.compile(rf"^###\s+{re.escape(entry.decision_id.strip())}:", re.MULTILINE)
    if dup_re.search(existing):
        raise ValueError(f"decision id '{entry.decision_id.strip()}' already exists in {target}")

    table_ids = _ids_only_in_table(existing, entry.decision_id)
    if table_ids:
        raise ValueError(
            f"{target} keeps its decisions in a table (for example {table_ids[-1]}); "
            "this script only writes ### sections. Add the table row by hand"
        )

    if dry_run:
        return rendered

    target.parent.mkdir(parents=True, exist_ok=True)
    if not existing.strip():
        content = "# Decisions\n\n" + rendered
    else:
        separator = "\n" if existing.endswith("\n") else "\n\n"
        content = existing + separator + rendered

    tmp_path: Path | None = None
    try:
        with tempfile.NamedTemporaryFile(
            dir=target.parent, delete=False, mode="w", encoding="utf-8"
        ) as handle:
            handle.write(content)
            tmp_path = Path(handle.name)
        # NamedTemporaryFile creates the file as 0600; keep the log's own permissions.
        os.chmod(tmp_path, stat.S_IMODE(target.stat().st_mode) if target.exists() else _new_file_mode())
        os.replace(tmp_path, target)
    except Exception:
        if tmp_path is not None and tmp_path.exists():
            tmp_path.unlink()
        raise
    return rendered


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Validate and record Markdown architecture/design decisions.")
    parser.add_argument("--file", type=Path, help="Target Markdown decision log file.")
    parser.add_argument("--root", type=Path, default=None, help="Optional repo root to enforce path containment.")
    parser.add_argument("--detect-root", type=Path, help="Detect the decision store under this repo root and print it.")
    parser.add_argument("--validate-only", action="store_true", help="Validate an existing decision log file and exit.")
    parser.add_argument("--id", dest="decision_id", default="", help="Decision identifier (e.g., D12 or ADR-004).")
    parser.add_argument("--title", default="", help="Short decision title.")
    parser.add_argument("--summary", default="", help="Bold one-line summary of the choice.")
    parser.add_argument("--details", action="append", default=[], help="Detail item (repeatable).")
    parser.add_argument("--cost", default="", help="Trade-off or cost of this decision.")
    parser.add_argument("--second-best", default="", help="Runner-up option and why it lost.")
    parser.add_argument("--revisit-if", default="", help="Concrete trigger to revisit this decision.")
    parser.add_argument("--date", default=dt_date.today().isoformat(), help="Decision date (YYYY-MM-DD).")
    parser.add_argument("--delegated", action="store_true", help="Mark as delegated (user may reopen).")
    parser.add_argument("--amends", default="", help="Optional earlier decision ID amended by this entry.")
    parser.add_argument("--dry-run", action="store_true", help="Validate and print formatted entry without writing.")
    args = parser.parse_args(argv)

    if args.detect_root:
        kind, path = detect_decision_store(args.detect_root)
        print(f"{kind}: {path}")
        return 0

    if not args.file:
        parser.error("--file is required unless --detect-root is used")

    if args.validate_only:
        errors = validate_markdown_log(args.file)
        if errors:
            for err in errors:
                print(f"ERROR: {err}", file=sys.stderr)
            return 1
        print(f"OK: {args.file} passed decision validation.")
        return 0

    entry = DecisionEntry(
        decision_id=args.decision_id,
        title=args.title,
        summary=args.summary,
        details=tuple(args.details),
        revisit_if=args.revisit_if,
        cost=args.cost,
        second_best=args.second_best,
        decision_date=args.date,
        delegated=args.delegated,
        amends=args.amends,
    )
    try:
        rendered = append_decision(args.file, entry, dry_run=args.dry_run, root=args.root)
    except ValueError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1

    if args.dry_run:
        print(rendered, end="")
    else:
        print(f"Recorded {entry.decision_id} in {args.file}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
