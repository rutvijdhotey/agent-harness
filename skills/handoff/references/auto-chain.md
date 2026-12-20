# Optional Auto-Chaining Reference

Use this reference only in agent harnesses that support programmatically spawning a fresh follow-up session from a handoff prompt.

## Hard Chain Cap (Max 3 Auto-Started Chats)

- Every auto-started session carries an explicit counter: `chain_depth: N/3` (starting at `1/3` for the first auto-spawned chat).
- **At `3/3`, stop chaining.** Do not spawn a fourth session; return the `<1,200`-character paste-ready handoff prompt to the human instead.

## When Auto-Chaining Is Allowed

All of the following must hold:

1. Remaining work is already pre-approved (e.g., approved tickets or an agreed doc batch).
2. Changes are reversible and stay on a feature or working branch (never pushing directly to protected branches).
3. No human decision, scope change, cost increase, or security/privacy judgment is pending.
4. `chain_depth` is less than `3`.

## Stop Conditions (Hand Back to Human Immediately)

Do **not** auto-chain if any of these occur:

- Tests, linters, or builds fail and cannot be resolved cleanly within the current slice.
- A required decision arises that affects scope, cost, security, privacy, or public interfaces.
- The next step requires merging or pushing to a protected branch.
- `chain_depth` has reached `3/3`.

## Chained Payload Format

Pass the standard `<1,200`-character handoff prompt plus a 2-line header:

```text
chain_depth: <N>/3
parent_session: <session-id-or-link>

<standard <1,200-char handoff prompt>
```
