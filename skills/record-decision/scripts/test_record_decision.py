#!/usr/bin/env python3
"""Unit tests for record_decision.py."""

from __future__ import annotations

from pathlib import Path
import sys
import tempfile
import unittest

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

import record_decision as rd  # noqa: E402


def _sample_entry(**overrides: object) -> rd.DecisionEntry:
    base = dict(
        decision_id="D1",
        title="Use SQLite for local cache",
        summary="Store offline state in a single embedded SQLite file.",
        details=("1. Zero external daemon required.", "2. Atomic transactions on crash."),
        revisit_if="Concurrent multi-host write throughput exceeds single-node SQLite limits.",
        cost="No built-in network replication across machines.",
        second_best="JSON flat files (lost due to partial-write corruption risk on crash).",
        decision_date="2026-04-01",
        delegated=False,
        amends="",
    )
    base.update(overrides)
    return rd.DecisionEntry(**base)  # type: ignore[arg-type]


class RecordDecisionTests(unittest.TestCase):
    def test_validate_entry_passes_on_complete_entry(self) -> None:
        self.assertEqual(rd.validate_entry(_sample_entry()), [])

    def test_validate_entry_rejects_missing_or_placeholder_fields(self) -> None:
        bad = _sample_entry(second_best="TBD", revisit_if="", cost="N/A", decision_date="04/01/2026")
        errors = rd.validate_entry(bad)
        self.assertEqual(len(errors), 4)
        joined = " ".join(errors)
        self.assertIn("second_best", joined)
        self.assertIn("revisit_if", joined)
        self.assertIn("cost", joined)
        self.assertIn("YYYY-MM-DD", joined)

    def test_format_delegated_and_amends(self) -> None:
        entry = _sample_entry(delegated=True, amends="D0")
        rendered = rd.format_markdown_entry(entry)
        self.assertIn("Decided (2026-04-01, delegated; user may reopen)", rendered)
        self.assertIn("- **Amends:** D0", rendered)
        self.assertIn("  1. Zero external daemon required.", rendered)
        self.assertIn("  2. Atomic transactions on crash.", rendered)

    def test_dry_run_does_not_create_file(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp) / "docs" / "DECISIONS.md"
            rendered = rd.append_decision(target, _sample_entry(), dry_run=True)
            self.assertIn("### D1: Use SQLite for local cache", rendered)
            self.assertFalse(target.exists())

    def test_append_writes_valid_log_and_rejects_duplicates(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp) / "docs" / "DECISIONS.md"
            rd.append_decision(target, _sample_entry(decision_id="D1"))
            rd.append_decision(target, _sample_entry(decision_id="D2", title="Second choice"))
            self.assertEqual(rd.validate_markdown_log(target), [])

            with self.assertRaises(ValueError):
                rd.append_decision(target, _sample_entry(decision_id="D1"))

    def test_validate_markdown_log_catches_missing_second_best(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp) / "DECISIONS.md"
            target.write_text(
                "# Decisions\n\n"
                "### D1: Incomplete\n\n"
                "- **Status:** Decided (2026-04-01)\n"
                "- **Decision:** **Do the thing.**\n"
                "- **Cost:** Low.\n"
                "- **Revisit if…:** Never.\n",
                encoding="utf-8",
            )
            errors = rd.validate_markdown_log(target)
            self.assertEqual(len(errors), 1)
            self.assertIn("Second best", errors[0])

    def test_detect_decision_store_priority(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            kind, path = rd.detect_decision_store(root)
            self.assertEqual(kind, "markdown-log")
            self.assertEqual(path, root / "docs" / "DECISIONS.md")

            (root / "docs" / "adr").mkdir(parents=True)
            kind, path = rd.detect_decision_store(root)
            self.assertEqual(kind, "adr")
            self.assertEqual(path, root / "docs" / "adr")

            (root / "docs" / "ARCHITECTURE.md").write_text("# Arch\n", encoding="utf-8")
            kind, path = rd.detect_decision_store(root)
            self.assertEqual(kind, "d-row")
            self.assertEqual(path, root / "docs" / "ARCHITECTURE.md")


if __name__ == "__main__":
    unittest.main()
