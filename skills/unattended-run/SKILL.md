---
name: unattended-run
description: Execute a long batch of non-risky work (docs, diagrams, audits, research, refactors) while the user is away using priority tiers, an explicit skip list, per-tier PRs, and a mobile-friendly final report. Use when handed an async batch ("while I'm away", "don't ask me anything", "overnight docs").
---

# Unattended Run

Grounded in [Guard the Context Window](../../principles/guard-context.md).

Run a multi-item batch autonomously while the human is away. Suitable for **docs, diagrams, research, audits, and agreed non-risky refactors**. Never silently take on unapproved auth, security, billing, migration, or scope-changing work.

## 1. Before starting (read once and plan)

1. **Read required context once:** load only the targeted docs/files the batch needs. Do not re-read large docs on every tier.
2. **Define concrete priority tiers:**
   - **Tier 1:** fully specified, highest-value items with zero ambiguity.
   - **Tier 2 / 3:** lower-priority or stretch items if time and context permit.
3. **Write an explicit "Not in any tier" list:** capture every out-of-scope, ambiguous, or risky item upfront so it is intentionally skipped rather than forgotten or crept in.
4. **Parallelism and file ownership:** when delegating to parallel subagents, assign **disjoint files** to each worker. The main session exclusively owns shared state files (trackers, indexes, changelogs, `README.md`).

## 2. Per-tier execution loop

For each tier in priority order:
1. **Execute** the tier's items cleanly on a dedicated feature/work branch.
2. **Verify** with `verify` (tests, linters, light/dark diagram renders, or UI checks) and run a fresh read-only review (`code-review` or doc consistency check). Run `unslop` on any generated docs or reports.
3. **Commit** cleanly per tier with a clear message (never stage unrelated untracked files).
4. **Push and open/update PR** into the base branch. **Never** push directly to protected branches (`main`/`master`) or merge. Apply `unslop` to the PR description.
5. **Update resume state:** record completed tiers and the exact next tier so an interrupted run resumes cleanly without repeating work.

If an item hits an unexpected ambiguity or risk boundary, stop that item, move it to **Skipped and why**, and continue to the next safe item.

## 3. Final mobile-friendly report and handoff

End every run with a scannable, `unslop`-checked 6-part report using exact `file:line`, branch, and PR links:

1. **Done:** completed tiers and key artifacts/files produced.
2. **Skipped and why:** items from "Not in any tier" plus any item stopped mid-run.
3. **Decided for you:** reversible local choices made, with brief rationale.
4. **Questions for you:** blockers or decisions awaiting human input.
5. **Not verified:** anything that could not be checked locally.
6. **PR status:** links to all PRs opened or updated, and what awaits human review/merge.

Finish by running `handoff` to leave a compact resume prompt for the next session.
