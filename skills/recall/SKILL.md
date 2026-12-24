---
name: recall
description: Read-only re-orientation when returning cold ("Where are we?", "What's next?", "Catch me up", "What's waiting on me?"). Summarizes repo state, commits, open PRs, and blockers without modifying any files.
---

# Recall

Re-orient the user quickly from real repository state without loading entire docs or changing anything.
Principle: [guard-context](../../principles/guard-context.md).

## Hard Rule: Strictly Read-Only

- Do **not** edit files, create commits, switch branches, pull, or mutate remote state. `git fetch` is allowed: it updates only the remote-tracking refs.
- Read targeted slices (recent commits, status sections, latest handoff) instead of dumping full histories or huge docs.

## Inspection Steps

1. **Fetch first:** run `git fetch <remote>` before you say anything about status. The checkout is only a copy and may be days old.
   - If the fetch fails, say `STATUS UNKNOWN: <reason>` and stop. Do not answer from the checkout or from memory.
   - If the repo has no remote, continue and say that the brief covers this checkout only.
2. **Git state:** check how far the checkout is behind or ahead of the remote default branch (`git rev-list --left-right --count HEAD...<remote>/<default>`), then the current branch, working-tree status (`git status --short`), and recent commits on the remote default branch (`git log --oneline -n 10 <remote>/<default>`).
3. **PRs:** check open PRs, draft or ready state, and pending review or merge status (`gh pr list` or equivalent). If no CLI is configured or the call fails, say that PR status is unknown.
4. **Auto-detect project state docs:** look for the first available sources, and read them from the remote default branch (`git show <remote>/<default>:<path>`), not from the checkout:
   - Latest handoff note (`docs/handoffs/*.md` sorted by date/name)
   - Project tracker or progress file (`docs/TRACKER.md`, `PROGRESS.md`, `STATUS.md`)
   - Active plan or open ticket tables (`docs/plans/*.md`, `TODO.md`)
   - Read only the current-status, active-tickets, and recent-changelog slices.

## Output format (5-part brief)

Open with the commit and date of the remote default branch the brief was read from. Then present one concise, scannable brief:

1. **Goal:** current objective or active milestone in 1 to 2 sentences.
2. **Done:** recently completed items with short commit hashes (e.g., `a1b2c3d`).
3. **Left:** remaining open tickets, tasks, or uncommitted local changes.
4. **Waiting on you:** open PRs needing merge/review, unanswered design decisions, or explicit approvals required.
5. **Recommended next step:** one concrete action with exact file paths, branch names, or PR links.

## Stop Condition

- End the turn after delivering the 5-part brief.
- Do **not** start implementing, fixing, or running mutations unless the user explicitly asks to proceed.
