# Playbook: Bug Fix

Use this recipe when investigating and fixing a broken behavior, regression, or failing test.

## Steps

1. **Reproduce and isolate (`debug`):**
   - Reproduce the failure with a concrete command or test before touching implementation code.
   - Trace to the root cause. Never patch symptoms blindly.
2. **Check ticket threshold:**
   - If the fix is small (no new decision, stays in scope, touches none of auth/storage/deletion/sync/CI/hooks/secrets/build config), fix in place. Otherwise draft a ticket (`to-tickets`) first.
3. **Fix test-first (`tdd`):**
   - Write a failing regression test that proves the bug, implement the minimal fix, and confirm green.
4. **Prove it works (`verify`):**
   - Load [prove-it-works](../principles/prove-it-works.md).
   - Run the full relevant test suite and linter after the final edit.
5. **Prevent recurrence (`learn`):**
   - Load [encode-in-structure](../principles/encode-in-structure.md).
   - If the bug escaped a previous "done" check or repeated a past mistake, offer `/learn` in one line and run it only if approved.
