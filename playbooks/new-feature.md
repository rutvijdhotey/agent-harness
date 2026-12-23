# Playbook: New Feature

Use this recipe when designing and shipping a new capability or non-trivial change.

## Steps

1. **Align on intent (`grill-me`):**
   - Load [first-principles](../principles/first-principles.md) and [model-the-domain](../principles/model-the-domain.md).
   - Resolve open design questions one at a time, challenging against existing docs and code.
2. **Record decisions (`record-decision`):**
   - Log every architectural or hard-to-reverse decision with cost, second best, and a "Revisit if…" trigger.
3. **Slice into tickets (`to-tickets`):**
   - Load [small-reversible-slices](../principles/small-reversible-slices.md).
   - Draft thin, independently testable tickets in dependency order. **Stop and get human approval** before writing code.
4. **Build ticket by ticket (`build-tickets` + `tdd`):**
   - Follow red-green-refactor per ticket on a feature/build branch with clean commits.
5. **Prove and review (`verify` + `code-review`):**
   - Load [prove-it-works](../principles/prove-it-works.md).
   - Run tests, visual/diagram checks, and fresh-context 2-stage review (plus security review when touching auth, tokens, secrets, migrations, endpoints, hooks, or CI).
6. **Close out (`unslop` + `handoff`):**
   - Run `unslop` on the PR description, changed docs, and handoff note.
   - Open or update the PR (merging waits for the human), update project state, and write a compact next-chat prompt.
