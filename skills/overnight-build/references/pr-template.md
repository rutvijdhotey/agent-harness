# Overnight Draft PR Template

**Title:** `[Overnight] <Task ID>: <concise summary>`  
**State:** Draft (never mark ready for review or merge automatically)

```markdown
## Summary
- **Queue / Ticket:** `<ID or link>`
- **What changed:** <1-3 concise bullets>
- **Diff size:** ~<N> non-test lines changed (<M> test lines)

## Verification
- `<exact test command>` -> <pass/fail counts>
- `<exact lint/typecheck/build command>` -> <result>
- Visual / diagram checks: <inspected light+dark / UI screenshots / N/A>

## Automated Review Results
- **Stage 1 (Spec):** <Approve / findings fixed in commit SHA>
- **Stage 2 (Adversarial):** <Approve / findings fixed in commit SHA>
- **Security:** <Not triggered | Approve / findings fixed in commit SHA>

## Decisions Made (a / b Log)
- **(b) <Topic>:** chose `<option>` over `<alternative>`. **Revisit if:** <trigger>.
- *(None, if strictly `(a)` implementation details.)*

## Not Verified / Risks
- <Anything that could not be verified locally, or "None">

## Rollback / Reversibility
- <How to revert cleanly — e.g., revert single PR commit, no schema/data side effects>
```
