# Principles

Timeless engineering rules of thumb. **These are not registered as agent skills.** They are plain Markdown docs pulled in on demand by the specific playbook or skill step where they apply.

Keeping principles out of the skill router prevents context bloat while ensuring the right 1 or 2 mental models load at the exact moment they matter.

## Index

| Principle | One-liner | Used by |
|---|---|---|
| `encode-in-structure.md` | Turn repeated instructions into tests, linters, types, or hooks instead of more prose. | `learn`, `bootstrap-harness`, `ai-usage-review` |
| `prove-it-works.md` | Never claim done without fresh command output, test results, or visual inspection. | `verify`, `tdd`, `bug-fix` |
| `model-the-domain.md` | Use types, schemas, and clear boundaries so illegal states cannot be represented. | `grill-me`, `new-feature` |
| `first-principles.md` | Question assumptions and find the smallest solution before adding layers or vendors. | `grill-me`, `record-decision`, `new-feature` |
| `guard-context.md` | Read targeted slices, keep front-door docs short, and close/hand off bloated sessions. | `recall`, `handoff`, `unattended-run` |
| `small-reversible-slices.md` | Deliver thin, independently testable slices; pause for human approval on irreversible calls. | `to-tickets`, `build-tickets`, `overnight-build` |
