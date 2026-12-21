# Agent Harness

A portable, 3-layer engineering harness — **principles**, **playbooks**, and **job-sized skills** — designed to work across **any project, coding agent** (Antigravity, Claude Code, Codex, Cursor, etc.), and **model**.

> **Core philosophy:** Agents produce reliable, verifiable work when each job has **exactly one owner**, context stays lean, and deterministic code checks beat long prose instructions.

---

## Architecture: 3 Layers, Lean Router

```text
agent-harness/
├── principles/     # Timeless engineering rules (plain docs — NOT registered as skills)
├── playbooks/      # End-to-end mission recipes chaining skills + principles (plain docs)
├── skills/         # Flat, agent-standard folder (~15 skills) — ONLY layer loaded by agent routers
├── scripts/        # Deterministic skill linter & verification tooling
└── .github/        # CI workflow running linter + script tests on every push/PR
```

| Layer | What it is | Loaded by agent router? | How it's used |
|---|---|---|---|
| **[Principles](principles/README.md)** | 6 timeless quality bars (*encode in structure*, *prove it works*, *model the domain*, etc.) | No | Pulled in on demand by the exact playbook or skill step where they apply |
| **[Playbooks](playbooks/README.md)** | 6 end-to-end recipes (*new feature*, *bug fix*, *overnight batch*, etc.) | No | Referenced via a 3-line pointer in your repo's `AGENTS.md` / `CLAUDE.md` |
| **[Skills](skills/README.md)** | 16 focused, single-purpose procedures (~30–60 lines each + `references/` & `scripts/`) | **Yes** | Standard `<skill-name>/SKILL.md` format — copy or symlink directly into any coding agent |

---

## Skills Catalog

Every harness job has **one owner**, cherry-picked and generalized from battle-tested workflows so skills never collide.

| Stage | Skill | One-liner | Status |
|---|---|---|---|
| **1. Orient** | [`recall`](skills/recall/SKILL.md) | Read-only re-orientation ("Where are we? / What's next?") from git, PRs, and project state. | Ready |
| **2. Align & Design** | [`grill-me`](skills/grill-me/SKILL.md) | Interview through the design tree one question at a time, challenging against existing docs and code. | Ready |
| | [`record-decision`](skills/record-decision/SKILL.md) | Record architecture and design decisions atomically in the repo's decision log (D-rows, ADRs, or fallback). | Ready |
| **3. Plan** | [`to-tickets`](skills/to-tickets/SKILL.md) | Slice a plan or feature request into thin, verifiable, dependency-ordered tickets for approval before coding. | Ready |
| **4. Build** | [`tdd`](skills/tdd/SKILL.md) | Strict red-green-refactor test-first implementation loop. | Ready |
| | [`build-tickets`](skills/build-tickets/SKILL.md) | Execute approved tickets one by one with subagent isolation and clean per-ticket commits. | Ready |
| | [`debug`](skills/debug/SKILL.md) | Root-cause systematic debugging — reproduce, isolate, and prove the fix before patching. | Ready |
| **5. Verify & Review** | [`verify`](skills/verify/SKILL.md) | Evidence-before-assertions verification: tests, build, portable Mermaid diagrams, and UI visual checks. | Ready |
| | [`code-review`](skills/code-review/SKILL.md) | Fresh-context 2-stage review (spec + adversarial failure modes + security) and rigorous feedback handling. | Ready |
| **6. Async & Session** | [`handoff`](skills/handoff/SKILL.md) | Save session state cleanly and write a compact (<1,200-char) prompt for the next chat. | Ready |
| | [`unattended-run`](skills/unattended-run/SKILL.md) | Run multi-tier batches while away with explicit skip lists, per-tier PRs, and a mobile-friendly report. | Ready |
| | [`overnight-build`](skills/overnight-build/SKILL.md) | Build queued self-contained tasks autonomously into draft PRs within a budget and review-fix loop. | Ready |
| **7. Maintain & Learn** | [`learn`](skills/learn/SKILL.md) | Turn one mistake into a permanent prevention (preferring a test/hook/script over more prose). | Ready |
| | [`ai-usage-review`](skills/ai-usage-review/SKILL.md) | Hybrid script + rubric retrospective measuring human steering time, rework, and skill outcomes. | Ready |
| | [`bootstrap-harness`](skills/bootstrap-harness/SKILL.md) | Audit an existing repo or scaffold a new one with pre-commit checks, git guardrails, and baseline docs. | Ready |
| | [`unslop`](skills/unslop/SKILL.md) | Cut AI writing tells and tighten prose in docs, specs, PR descriptions, or messages. | Ready |

---

## Using This Harness

1. **Install skills into your coding agent:** point your agent's skill loader at `skills/` (or copy/symlink the specific `skills/<name>/` folders you want into `~/.claude/skills/`, `~/.gemini/config/skills/`, or your repo's `.claude/skills/`).
2. **Add a 3-line playbook pointer** to your project's `AGENTS.md` or `CLAUDE.md` (see [skills/README.md](skills/README.md)).
3. **Keep code checks in hooks & CI:** skills are guides; computational controls (push guards, pre-commit linters, test suites) belong in git hooks and CI.

---

## Verification & Linting

Every change to `principles/`, `playbooks/`, or `skills/` is checked by the deterministic linter:

```bash
python3 -m unittest discover -s tests -v
python3 -m unittest discover -s skills/record-decision/scripts -v
python3 scripts/lint_skills.py --strict-readme
```

A 30-prompt trigger-routing answer key lives in [tests/routing_cases.json](tests/routing_cases.json) for Layer 2 LLM routing evaluations:

```bash
# Estimate token budget without network calls
python3 scripts/eval_routing.py --dry-run

# Run against a model backend (gemini, anthropic, or openai-compat)
GEMINI_API_KEY=... python3 scripts/eval_routing.py --backend gemini --model gemini-2.5-flash
```
