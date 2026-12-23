---
name: build-tickets
description: Execute approved tickets one at a time cleanly with TDD, isolated workspaces or fresh subagents, verification, code review, and per-ticket commits. Use after tickets are approved by the user.
---

# Build Tickets

Execute approved tickets sequentially or in isolated slices without scope creep.
Principle: [small-reversible-slices](../../principles/small-reversible-slices.md).

## Preconditions

- Confirm an approved ticket list exists (created via `to-tickets` or explicitly approved by the user).
- **Stop and ask** before building unapproved work, widening a ticket's scope, or adding unapproved dependencies/config changes.
- Park newly discovered out-of-scope ideas in the backlog instead of folding them into the current ticket.

## Per-Ticket Loop

1. **Select:** pick the lowest-numbered unblocked ticket whose dependencies are done.
2. **Mark In Progress:** update the ticket/tracker status so progress is visible on disk.
3. **Isolate when helpful:**
   - For independent tickets or risky refactors, run implementation in an isolated workspace/branch or delegate to a fresh subagent with the exact ticket spec and constraints.
   - Keep shared-state or tightly coupled tickets sequential on the feature branch.
4. **Implement with `tdd`:** follow red, green, refactor strictly within the ticket's acceptance criteria.
5. **Verify with `verify`:** run the real test suite, linter, build, and any required visual/diagram checks after the final edit.
6. **Review with `code-review`:** run a fresh-context review (spec and adversarial failure modes, plus security review when touching auth, tokens, secrets, migrations, endpoints, hooks, or CI). Fix every confirmed finding and re-verify.
7. **Mark Done & commit:**
   - Record the commit hash and mark the ticket Done in the tracker/ticket file.
   - Check `git status` and commit only files belonging to this ticket with a clear commit message.

## Stopping Rules

- Pause and escalate to the user if a ticket hits an ambiguity, a missing architecture decision, a broken precondition, or a failing check that requires changing scope.
- Never merge or push to protected/main branches without explicit user approval.
