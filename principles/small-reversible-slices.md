# Principle: Small, Reversible Slices

Deliver work in thin, end-to-end, independently testable slices. Move fast on reversible steps; pause for explicit human approval on irreversible or high-risk calls.

## Rules

- **One ticket, one slice:** every ticket should fit in a single focused session and leave the repo green and reviewable.
- **Refactor in safe steps:** for wide renames or migrations, separate (1) add new form, (2) migrate callers, (3) remove old form.
- **Human-in-the-loop boundaries:** never silently widen scope, add paid vendors, weaken security/auth, or merge/push to protected branches without explicit human approval.
- **Park out-of-scope ideas:** log good ideas discovered mid-build to a backlog/future-ideas list immediately instead of letting them creep into the current diff.
