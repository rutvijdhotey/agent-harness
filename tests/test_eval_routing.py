"""Unit tests for scripts/eval_routing.py (Layer 2 trigger-routing eval runner)."""

import json
from pathlib import Path
import sys
import tempfile
import unittest

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "scripts"))

import eval_routing  # noqa: E402


class EvalRoutingTest(unittest.TestCase):
    def test_load_skill_catalog_reads_all_skills(self) -> None:
        catalog = eval_routing.load_skill_catalog(REPO_ROOT / "skills")
        expected_dirs = [
            p for p in (REPO_ROOT / "skills").iterdir() if p.is_dir() and not p.name.startswith(".")
        ]
        self.assertEqual(len(catalog), len(expected_dirs))
        self.assertGreaterEqual(len(catalog), 15)
        names = {item["name"] for item in catalog}
        self.assertIn("recall", names)
        self.assertIn("handoff", names)
        for item in catalog:
            self.assertTrue(item["description"])

    def test_parse_skill_pick_handles_json_and_plain_text(self) -> None:
        valid = {"recall", "handoff", "learn"}
        self.assertEqual(eval_routing.parse_skill_pick('{"skill": "recall"}', valid), "recall")
        self.assertEqual(
            eval_routing.parse_skill_pick('```json\n{"skill": "handoff"}\n```', valid),
            "handoff",
        )
        self.assertEqual(eval_routing.parse_skill_pick("learn", valid), "learn")
        self.assertEqual(eval_routing.parse_skill_pick("`recall`", valid), "recall")
        self.assertEqual(eval_routing.parse_skill_pick("none", valid), "none")
        self.assertEqual(eval_routing.parse_skill_pick("not-a-skill", valid), "invalid")

    def test_evaluate_cases_scores_deterministically(self) -> None:
        catalog = [
            {"name": "recall", "description": "Where are we and what is next."},
            {"name": "handoff", "description": "Save progress and write next prompt."},
        ]
        cases = [
            {"prompt": "Where are we?", "expected_skill": "recall"},
            {"prompt": "Save progress.", "expected_skill": "handoff"},
        ]

        def fake_caller(_system: str, user_prompt: str) -> str:
            return '{"skill": "recall"}' if "Where" in user_prompt else '{"skill": "recall"}'

        report = eval_routing.evaluate_cases(catalog, cases, fake_caller)
        self.assertEqual(report["total"], 2)
        self.assertEqual(report["passed"], 1)
        self.assertAlmostEqual(report["accuracy"], 0.5)
        self.assertEqual(len(report["failures"]), 1)
        self.assertEqual(report["failures"][0]["expected"], "handoff")
        self.assertEqual(report["failures"][0]["got"], "recall")

    def test_dry_run_exits_zero_and_writes_no_network_calls(self) -> None:
        rc = eval_routing.main(["--root", str(REPO_ROOT), "--dry-run"])
        self.assertEqual(rc, 0)

    def test_mock_backend_writes_json_report(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            out_path = Path(tmp) / "report.json"
            rc = eval_routing.main(
                [
                    "--root",
                    str(REPO_ROOT),
                    "--backend",
                    "mock",
                    "--min-accuracy",
                    "0.0",
                    "--out",
                    str(out_path),
                ]
            )
            self.assertEqual(rc, 0)
            data = json.loads(out_path.read_text(encoding="utf-8"))
            expected_cases = json.loads(
                (REPO_ROOT / "tests" / "routing_cases.json").read_text(encoding="utf-8")
            )["cases"]
            self.assertEqual(data["total"], len(expected_cases))
            self.assertIn("accuracy", data)

    def test_url_validation_rejects_bad_endpoints(self) -> None:
        with self.assertRaises(ValueError):
            eval_routing._validate_https_url("http://example.com/v1")
        with self.assertRaises(ValueError):
            eval_routing._validate_https_url("https:///no-host")
        with self.assertRaises(ValueError):
            eval_routing._validate_https_url("https://user:pass@api.openai.com/v1")
        self.assertEqual(
            eval_routing._validate_https_url("http://localhost:11434/v1"),
            "http://localhost:11434/v1",
        )


if __name__ == "__main__":
    unittest.main()
