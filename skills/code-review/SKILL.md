---
name: code-review
description: Run a fresh-context 2-stage code review (spec alignment, adversarial failure modes, and security) for daytime or overnight work, or process incoming review feedback rigorously. Use before opening a PR, merging, or addressing PR review comments.
---

# Code Review

Single review owner for both daytime and overnight work, covering both **conducting reviews** and **receiving review feedback**.

## Mode 1: Conducting a review

Always run reviews in a **fresh, read-only context** (subagent or clean session) so the reviewer does not inherit the author's assumptions or rationalizations. Load the full checklists from [references/checklists.md](references/checklists.md).

### Stage 1: Spec and acceptance review (always)
- Compare the diff directly against the ticket, plan task, cited architecture decisions, and UI/API contracts.
- Verify every acceptance criterion is satisfied in actual code paths and backed by tests.
- Flag scope creep: unrelated refactors, drive-by formatting, or unrequested config/dependency edits.

### Stage 2: Adversarial failure-mode review (risky changes and all overnight PRs)
Run on any change touching auth, storage, sync, deletion, security, concurrency, or migrations, and on every overnight PR:
- **Crash and mid-write interruption:** partial writes, non-atomic multi-step updates, uncleaned temp state.
- **Offline, expired, or revoked sessions:** retry loops, stale tokens, silent failure modes.
- **Stale or cross-user state:** cache leaks, missing tenant/user scoping, race conditions.
- **Duplicated decision logic:** business rules copied across layers instead of sharing one source of truth.

### Security review (mandatory when triggered)
Run whenever a diff touches auth, tokens, secrets, migrations, access rules/RLS, server endpoints, hooks, CI workflows, or sensitive local storage. Use the Security checklist in [references/checklists.md](references/checklists.md).

### Review output
Report findings grouped by severity (`Blocker`, `Major`, `Minor`, `Nit`) with `file:line`, concrete failure scenario, and suggested fix. End with an explicit **Verdict** (`Approve` or `Request Changes`).

## Mode 2: Receiving review feedback

Treat every reviewer finding as a **claim to verify** against the code, tests, and requirements. Never agree performatively or apply blind edits.

1. **Reproduce or inspect** the exact `file:line` and execution path cited by the reviewer.
2. **Classify each finding:**
   - **Valid bug or gap:** write a failing test first (`tdd`), fix the root cause, verify green, and reply with commit/test evidence.
   - **False positive or intentional trade-off:** reply concisely with code, test, or spec evidence showing why the current behavior is right.
   - **Ambiguous or scope-changing:** escalate to the human owner as a spec/design gap before editing.
3. **Re-verify:** run `verify` after addressing feedback so no regression slips in.
