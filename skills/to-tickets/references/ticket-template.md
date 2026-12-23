# Ticket NN: <Short Title>

- **Status:** Planned
- **Depends on:** None (or `Ticket 01`, `Ticket 02`)
- **Risk:** Low | Medium | High *(High if touching auth, storage, deletion, sync, security, or concurrency)*
- **Target size:** Small (<150 non-test lines) | Medium (150 to 400 non-test lines)

## What to Build

- **Goal:** One-sentence description of the user-visible or system-level slice.
- **In scope:** Concrete files, modules, endpoints, or docs to create or update.
- **Out of scope:** Explicit exclusions so the diff does not creep.
- **References:** Relevant plan sections, architecture decisions, or specs.

## Acceptance Criteria

1. Observable, testable behavior #1.
2. Observable, testable behavior #2.
3. All existing and new tests pass with zero regressions.

## Failure Cases *(required for Medium/High-risk tickets)*

List concrete edge cases the implementation and tests must handle:

- **Crash / mid-write interruption:** What happens if execution stops halfway through?
- **Offline / expired / revoked session:** How does auth or network failure degrade safely?
- **Stale or cross-user state:** How is isolation enforced?
- **Retries / idempotency:** Is repeating the operation safe?

## Verification & Review Checklist

- [ ] Unit/integration tests written and passing: `<exact repo-native command>`
- [ ] Linter / type-check / build passing: `<exact repo-native command>`
- [ ] Security review completed *(required when touching auth, tokens, secrets, migrations, access rules, server code, hooks, or CI)*
- [ ] Spec review completed against this ticket's acceptance criteria
- [ ] Adversarial failure-mode review completed *(required for High-risk tickets)*
