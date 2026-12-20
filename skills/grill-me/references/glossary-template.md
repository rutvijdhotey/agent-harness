# Domain Glossary Template

Use this lightweight template (e.g., in `CONTEXT.md`, `docs/GLOSSARY.md`, or a domain section of `docs/ARCHITECTURE.md`) when a project's terms need one canonical definition across code, docs, and prompts.

## Canonical Terms

| Term | Canonical Definition | Code Identifier / Type | Not To Be Confused With |
|---|---|---|---|
| `<Term>` | `<One-sentence definition of what it is and its invariants>` | `<TypeName / module>` | `<Retired or adjacent term>` |

## Core Invariants & State Transitions

- **`<Entity>` states:** `<StateA> -> <StateB> -> <StateC>` (list forbidden transitions explicitly).
- **Boundary rule:** `<Where untrusted input is parsed and validated into typed domain objects>`.

## Retired / Deprecated Names

| Old Name | Replaced By | Notes |
|---|---|---|
| `<LegacyName>` | `<CanonicalName>` | `<Where legacy occurrences still exist, if any>` |
