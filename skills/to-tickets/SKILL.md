---
name: to-tickets
description: Turn a build plan or named feature into thin, verifiable, dependency-ordered Markdown tickets for human approval before coding. Use before non-trivial code, config, migration, CI, or infrastructure changes, or when asked to "plan this", "make tickets", or "break this down".
---

# To Tickets

Follow [Small, Reversible Slices](../../principles/small-reversible-slices.md): slice work into thin, independently testable tickets and get human approval before writing code.

## Scope

- This skill owns **planning and slicing only**. Once the human approves the ticket list, hand execution to `build-tickets`.
- **Small-fix exemption:** skip ticketing for tiny fixes that require no new decision, stay strictly within an existing request or ticket, and do not touch auth, storage, deletion, sync, server code, CI, hooks, secrets, or build config.

## Auto-Detect the Ticket Directory

Check in order:

1. `docs/plans/<plan>-tickets/` when slicing a plan in `docs/plans/`.
2. `tickets/` when the repo already uses a top-level tickets directory.
3. Fallback `docs/tickets/`.

## Procedure

1. **Read targeted context**
   Inspect only the relevant plan sections, recorded decisions, and affected modules.
2. **Slice into dependency-ordered tickets**
   Each ticket must:
   - Deliver one thin, reviewable slice that leaves the repo green (target ≤400 non-test lines).
   - Declare explicit prerequisites (`Depends on`) and concrete in-scope / out-of-scope boundaries.
   - Define observable acceptance criteria and repo-native verification commands.
   - Include a **Failure cases** section whenever touching auth, storage, deletion, sync, concurrency, or external APIs.
3. **Write ticket files**
   Load [ticket-template.md](references/ticket-template.md) and write `01-<slug>.md`, `02-<slug>.md`, etc. into the detected ticket directory.
4. **Park out-of-scope ideas**
   Log good ideas discovered while slicing to the repo's backlog/future-ideas doc instead of expanding ticket scope.
5. **Present the list and wait for approval**
   Show a compact table (ID, title, dependencies, risk, size) with file paths and wait for explicit human approval before any implementation starts.

## Guardrails

- **No ticket, no build:** do not edit production code, config, or migrations during this skill.
- Keep verification steps repo-native and tool-agnostic (do not hardcode platform-specific verifiers).
