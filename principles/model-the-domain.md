# Principle: Model the Domain

Make invalid states unrepresentable at compile time or boundary validation time, so downstream code and reviewers don't have to guess invariants.

## Rules

- **Validate at the edges:** parse untrusted input (API payloads, files, CLI args, env vars) into typed domain objects at the boundary.
- **Prefer explicit state machines / enums** over loose boolean flags (`isLoading`, `isError`, `isDone`) that allow contradictory combinations.
- **Single source of truth for names:** maintain a short project glossary (e.g., `CONTEXT.md` or domain types) so code, docs, and prompts use one term per concept.
- **Separate policy from mechanism:** keep pure business rules testable without network, database, or UI harness dependencies.
