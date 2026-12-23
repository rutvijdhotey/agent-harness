---
name: recall
description: Read-only re-orientation when returning cold ("Where are we?", "What's next?", "Catch me up", "What's waiting on me?"). Summarizes repo state, commits, open PRs, and blockers without modifying any files.
---

# Recall

Re-orient the user quickly from real repository state without loading entire docs or changing anything.
Principle: [guard-context](../../principles/guard-context.md).

## Hard Rule: Strictly Read-Only

- Do **not** edit files, create commits, switch branches, or mutate remote state.
- Read targeted slices (recent commits, status sections, latest handoff) instead of dumping full histories or huge docs.

## Inspection Steps

1. **Git state:** check current branch, working-tree status (`git status --short`), and recent commits (`git log --oneline -n 10`).
2. **Remote & PRs (when available):** if a remote and CLI (`gh pr list` or equivalent) are available, check open PRs, draft/ready state, and pending review or merge status. Skip cleanly if offline or no CLI is configured.
3. **Auto-detect project state docs:** look for the first available sources in the repo:
   - Latest handoff note (`docs/handoffs/*.md` sorted by date/name)
   - Project tracker or progress file (`docs/TRACKER.md`, `PROGRESS.md`, `STATUS.md`)
   - Active plan or open ticket tables (`docs/plans/*.md`, `TODO.md`)
   - Read only the current-status, active-tickets, and recent-changelog slices.

## Output format (5-part brief)

Present one concise, scannable brief:

1. **Goal:** current objective or active milestone in 1 to 2 sentences.
2. **Done:** recently completed items with short commit hashes (e.g., `a1b2c3d`).
3. **Left:** remaining open tickets, tasks, or uncommitted local changes.
4. **Waiting on you:** open PRs needing merge/review, unanswered design decisions, or explicit approvals required.
5. **Recommended next step:** one concrete action with exact file paths, branch names, or PR links.

## Stop Condition

- End the turn after delivering the 5-part brief.
- Do **not** start implementing, fixing, or running mutations unless the user explicitly asks to proceed.
