---
name: grill-me
description: Interview the user through every branch of a design, spec, or plan until shared understanding is reached. Use before planning or coding when requirements, trade-offs, or domain boundaries have open questions.
---

# Grill Me

Stress-test an idea or plan by walking every open branch of the design tree until no hidden assumptions remain.
Principles: [first-principles](../../principles/first-principles.md), [model-the-domain](../../principles/model-the-domain.md).

## Rules

1. **Explore the repo first:** before asking a question, check existing code, tests, and docs. Never ask the user something the repository can already answer.
2. **One question per turn:** ask a single focused question at a time, always paired with a clear `★` recommendation and brief rationale.
3. **Challenge assumptions:** compare every proposal against existing code, architecture docs, and constraints. Surface contradictions, missing failure modes, and over-engineering early.
4. **Tables only when earned:** use a compact comparison table (options, pros/cons, pick, second best) only for contentious or architectural choices; keep routine questions in plain text.
5. **Model the domain:** pin down invalid states, boundary validation, and canonical names. When terms drift or multiply, maintain a shared glossary using [glossary-template.md](references/glossary-template.md).
6. **Separate asking from recording:** do not mix interview turns with decision-log edits. Once a decision is finalized, hand it off to `record-decision`.

## Workflow

1. **Map the decision tree:** silently inspect relevant code/docs and list the unresolved branches (scope, data model, interfaces, failure modes, constraints, out-of-scope items).
2. **Walk branch by branch:** ask the highest-leverage unresolved question first with your `★` recommendation. Resolve dependencies before downstream details.
3. **Park out-of-scope ideas:** if a good future idea surfaces, note it as out-of-scope so it does not creep into the current design.
4. **Synthesize and hand off:** when all branches are settled, present a crisp summary of:
   - Agreed design & boundaries
   - Decisions ready for `record-decision` (each with cost, second best, and a "Revisit if…" trigger)
   - Domain terms added or updated (if any)
   - Next step: record decisions, then slice into tickets with `to-tickets`.

## Anti-Patterns

- Asking 4 questions in one message (forces shallow answers).
- Agreeing uncritically with a design that conflicts with existing code or constraints.
- Jumping straight to implementation before open branches are resolved.
