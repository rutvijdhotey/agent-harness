---
name: ai-usage-review
description: Run a hybrid script + rubric retrospective over a date range to measure human steering time, rework, and skill outcomes, then turn findings into structural improvements. Use when reviewing agent effectiveness, running weekly/sprint AI retrospectives, or auditing rework.
---

# AI Usage Review

Grounded in [Encode Lessons in Structure](../../principles/encode-in-structure.md).

Run an evidence-backed retrospective over a chosen date range (default: last 7 or 14 days) to measure how well the human + agent harness performed and where structural fixes will pay off most.

## What This Measures

1. **Human steering & attention time:** how often and how heavily the human had to intervene, redirect, clarify, or take over.
2. **Rework:** reverts, fixup commits, post-merge bug fixes, reopened tickets, and amended decisions.
3. **Skill outcomes:** which skills fired cleanly and helped, which were missed when they should have fired, and which added friction.

## 1. Hybrid Data Collection (Agent-Agnostic)

Always run a **deterministic script pass first**, then a **rubric classification pass**:

- **Git & PR pass (always available):** extract commits, reverts, fixup/follow-up commits, diff sizes, PR review rounds, and reopened issues/tickets in the date range.
- **Pluggable transcript adapters (when local logs exist):**
  - **Claude Code:** `~/.claude/projects/<project>/*.jsonl`
  - **Antigravity:** `~/.gemini/antigravity/brain/<id>/.system_generated/logs/transcript.jsonl`
  - **Codex / other CLI harnesses:** local JSONL or session export logs
  - **Git/PR-only fallback:** if transcripts are unavailable or disabled, compute rework and PR-round metrics from git/PR history alone and mark steering-time fields as `Not verified (no transcripts)`.

## 2. Rubric Classification

Classify all rework events and a representative sample of sessions using [references/rubric.md](references/rubric.md).
- Never invent or extrapolate metrics not backed by git history, PR threads, or transcripts.
- Separate **harness/agent defects** from **external requirement changes** so rework rates stay honest.

## 3. Report and structural upgrades

1. Write the retrospective using [references/report-template.md](references/report-template.md), citing exact commit SHAs, PR numbers, or session IDs, then run `unslop` on the report.
2. Rank the top **1 to 3 highest-leverage structural upgrades** following the hierarchy in [Encode Lessons in Structure](../../principles/encode-in-structure.md):
   - First: deterministic test, linter, type check, or git hook
   - Second: one concise line + failure example in the owning skill
   - Third: front-door rule only if cross-cutting
3. Hand approved upgrades to `learn` or create concrete follow-up tickets. Never end a retrospective with vague advice like "be more careful."
