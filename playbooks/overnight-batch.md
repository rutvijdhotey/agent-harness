# Playbook: Overnight Batch

Use this recipe for scheduled or autonomous runs that turn queued, self-contained tasks into reviewable draft PRs while the human is away.

## Steps

1. **Gate and isolate (`overnight-build`):**
   - Load [small-reversible-slices](../principles/small-reversible-slices.md).
   - Confirm budget/time limits and work inside an isolated workspace (worktree, branch, or separate clone). Never touch protected branches or unapproved server, security, or config files.
2. **Process review fixes first:**
   - Address any existing draft PRs labeled `changes-requested` before starting new queued items.
3. **Build queued tasks test-first (`tdd` + `verify`):**
   - Implement each eligible task within its line/scope cap, logging every delegated implementation call. Park any scope/cost/security question as `BLOCKED`.
4. **Fresh-context review (`code-review`):**
   - Run Stage 1 (spec review), Stage 2 (adversarial failure-mode review), and security review if triggered. Fix confirmed findings test-first.
5. **Open draft PRs and hand off (`unslop` + `handoff`):**
   - Run `unslop` on draft PR descriptions and the morning summary.
   - Push only feature/overnight branches, open draft PRs (never merge or mark ready), write the run report, and prepare a morning handoff summary.
