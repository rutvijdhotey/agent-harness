"""Unit tests for scripts/lint_skills.py (Layer 1 deterministic skill linter)."""

from collections import Counter
import json
from pathlib import Path
import tempfile
import unittest

import sys

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "scripts"))

import lint_skills  # noqa: E402


def _write(root: Path, rel: str, text: str) -> Path:
    path = root / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    return path


class LintSkillsTest(unittest.TestCase):
    def _make_valid_repo(self, root: Path) -> None:
        _write(
            root,
            "README.md",
            "# Harness\n\n| [`demo`](skills/demo/SKILL.md) | Demo skill | Ready |\n",
        )
        _write(root, "principles/README.md", "# Principles\n")
        _write(root, "principles/prove.md", "# Prove it\n")
        _write(root, "playbooks/README.md", "# Playbooks\n")
        _write(
            root,
            "skills/demo/SKILL.md",
            (
                "---\n"
                "name: demo\n"
                "description: A short portable demo skill.\n"
                "---\n\n"
                "# Demo\n\n"
                "See [guide](references/guide.md) and [principle](../../principles/prove.md).\n"
            ),
        )
        _write(root, "skills/demo/references/guide.md", "# Guide\n")

    def test_valid_repo_passes(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self._make_valid_repo(root)
            errors = lint_skills.lint_repo(root)
            self.assertEqual(errors, [])

    def test_missing_frontmatter_fails(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self._make_valid_repo(root)
            _write(root, "skills/demo/SKILL.md", "# No frontmatter\n")
            errors = lint_skills.lint_repo(root)
            self.assertTrue(any("frontmatter" in e.lower() for e in errors), errors)

    def test_name_mismatch_fails(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self._make_valid_repo(root)
            _write(
                root,
                "skills/demo/SKILL.md",
                "---\nname: other\ndescription: Wrong name.\n---\n# Other\n",
            )
            errors = lint_skills.lint_repo(root)
            self.assertTrue(any("folder name" in e.lower() for e in errors), errors)

    def test_line_budget_exceeded_fails(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self._make_valid_repo(root)
            body = "\n".join(f"Line {i}" for i in range(90))
            _write(
                root,
                "skills/demo/SKILL.md",
                f"---\nname: demo\ndescription: Too long.\n---\n{body}\n",
            )
            errors = lint_skills.lint_repo(root)
            self.assertTrue(any("lines" in e.lower() for e in errors), errors)

    def test_broken_relative_link_fails(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self._make_valid_repo(root)
            _write(
                root,
                "skills/demo/SKILL.md",
                "---\nname: demo\ndescription: Broken link.\n---\nSee [missing](references/nope.md).\n",
            )
            errors = lint_skills.lint_repo(root)
            self.assertTrue(any("broken link" in e.lower() for e in errors), errors)

    def test_leaked_project_or_model_term_fails(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self._make_valid_repo(root)
            _write(
                root,
                "skills/demo/SKILL.md",
                "---\nname: demo\ndescription: Leaked term.\n---\nUse Opus with docs.py.\n",
            )
            errors = lint_skills.lint_repo(root)
            self.assertTrue(any("docs.py" in e.lower() for e in errors), errors)
            self.assertTrue(any("opus" in e.lower() for e in errors), errors)

    def test_link_escaping_repo_root_fails(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "repo"
            root.mkdir()
            self._make_valid_repo(root)
            _write(
                root,
                "skills/demo/SKILL.md",
                "---\nname: demo\ndescription: Escaping link.\n---\nSee [etc](/etc/hosts).\n",
            )
            errors = lint_skills.lint_repo(root)
            self.assertTrue(any("escapes repo root" in e.lower() for e in errors), errors)

    def test_skill_missing_from_readme_fails(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self._make_valid_repo(root)
            _write(root, "README.md", "# Harness\n\nNo skills listed here.\n")
            errors = lint_skills.lint_repo(root)
            self.assertTrue(any("readme.md" in e.lower() for e in errors), errors)

    def test_strict_mode_checks_planned_readme_links(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self._make_valid_repo(root)
            _write(
                root,
                "README.md",
                (
                    "# Harness\n\n"
                    "| [`demo`](skills/demo/SKILL.md) | Demo | Ready |\n"
                    "| [`ghost`](skills/ghost/SKILL.md) | Missing | Planned |\n"
                ),
            )
            self.assertEqual(lint_skills.lint_repo(root, strict_readme=False), [])
            strict_errors = lint_skills.lint_repo(root, strict_readme=True)
            self.assertTrue(any("ghost" in e.lower() for e in strict_errors), strict_errors)

    def test_live_repo_passes_strict_lint_and_routing_coverage(self) -> None:
        errors = lint_skills.lint_repo(REPO_ROOT, strict_readme=True)
        self.assertEqual(errors, [])

        routing_path = REPO_ROOT / "tests" / "routing_cases.json"
        data = json.loads(routing_path.read_text(encoding="utf-8"))
        actual_skills = {
            p.name
            for p in (REPO_ROOT / "skills").iterdir()
            if p.is_dir() and not p.name.startswith(".")
        }
        counts = Counter(case["expected_skill"] for case in data["cases"])
        self.assertEqual(set(counts.keys()), actual_skills)
        for skill, count in counts.items():
            self.assertGreaterEqual(count, 2, f"Expected >=2 routing cases for {skill}")


if __name__ == "__main__":
    unittest.main()
