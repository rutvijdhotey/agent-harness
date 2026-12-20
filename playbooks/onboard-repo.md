# Playbook: Onboard Repo

Use this recipe when adding this harness to a brand-new project or auditing an existing repository.

## Steps

1. **Audit what exists (`bootstrap-harness`):**
   - Load [encode-in-structure](../principles/encode-in-structure.md) and [guard-context](../principles/guard-context.md).
   - Detect existing docs, CI, git hooks, linters, and test commands without breaking current conventions.
2. **Add computational checks first:**
   - Install or configure pre-commit checks (format, lint, type-check, unit tests) and git guardrails (protect main branches, block `--no-verify` bypasses).
3. **Wire lightweight state & front-door map:**
   - Add a lean `AGENTS.md` / `CLAUDE.md` (<60 lines) with lanes, ticket-first rules, and the 3-line playbook pointer.
   - Scaffold baseline state/decision docs only if the repo has none.
4. **Verify baseline orientation (`recall`):**
   - Run `recall` to confirm a fresh session can reconstruct project state cleanly in under 5 lines.
