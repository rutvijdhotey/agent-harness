# Playbook: Unattended Docs & Research

Use this recipe when handed a multi-part batch of non-risky work (docs, diagrams, audits, research, refactors) while the human is away.

## Steps

1. **Plan tiers & exclusions (`unattended-run`):**
   - Load [guard-context](../principles/guard-context.md).
   - Read required context once, sort work into priority tiers (Tier 1 = fully specified), and write an explicit **"not in any tier"** list up front.
2. **Execute per tier:**
   - Delegate independent file sets to parallel subagents; keep shared state files in the main coordinator.
   - Make only reversible, delegated calls; park scope/cost/legal/security questions for the morning.
3. **Verify each tier (`verify` + `code-review`):**
   - Render and inspect any diagrams/UI (`verify`) and run a read-only consistency/spec check before committing each tier.
4. **Commit, open PR & report (`handoff`):**
   - Commit per tier, push the work branch, open/update a PR, deliver the 6-part mobile-friendly report (Done, Skipped, Decided, Questions, Not verified, PR status), and finish with `handoff`.
