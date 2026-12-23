---
name: handoff
description: End a session cleanly by committing work, updating repo state, listing open PRs, and writing a compact (<1,200-char) paste-ready next-chat prompt. Use when saving progress, switching chats, winding down, or when context grows heavy.
---

# Handoff

Follow [Guard the Context Window](../../principles/guard-context.md): close heavy sessions early and pass forward only the minimum state needed to resume cleanly.

## Scope

- This skill owns **ending a session cleanly**.
- For cold re-orientation at the start of a session ("Where are we? / What's next?"), use `recall`.

## Auto-Detect the Repo State Store

Check in order and update whichever the repository already uses:

1. `docs/TRACKER.md` or `TRACKER.md`
2. `PROGRESS.md`
3. Fallback `docs/handoffs/<YYYY-MM-DD>-<slug>.md` (only when multi-step context needs persistence beyond git history)

## Procedure

1. **Check git & commit clean work**
   Run `git status` and commit finished, verified changes on the current working branch. Never stage unrelated files; if unfinished edits remain, state them explicitly.
2. **Update the detected state store**
   Record what finished, what is blocked, and the single next concrete step.
3. **List open PRs and active branches**
   Include every open PR URL/status and any unpushed local branch so nothing is orphaned.
4. **Recommend the next model capability tier**
   Pick one based on the next task. Never hardcode vendor model names:
   - **high-reasoning:** architecture, ambiguous design, tricky debugging, or security/adversarial review.
   - **fast/standard:** well-specified tickets, mechanical edits, docs, or routine test runs.
5. **Write the paste-ready next-chat prompt (<1,200 chars)**
   Apply `unslop` to the prompt and any handoff note so they stay direct and filler-free. Output a single fenced block containing:
   - Repo, branch, latest commit SHA, and open PR links (if any).
   - Exact file paths or ticket IDs to inspect first.
   - The single next goal, open decisions, and hard constraints.
   - Recommended capability tier (`high-reasoning` or `fast/standard`).

## Optional auto-chaining

If your environment supports programmatically starting a follow-up session, read [auto-chain.md](references/auto-chain.md) first (enforces a hard cap of 3 auto-started chats).
