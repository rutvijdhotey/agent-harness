# Principle: First Principles

Before adding a library, service, abstraction, or layer, strip the problem back to its core constraints and find the smallest solution that genuinely works.

## Rules

- **Reuse before adding:** check what already exists in the codebase and standard library before introducing a new dependency or vendor.
- **Name the trade-off:** every non-trivial design choice should state its **cost**, **second-best alternative** (and why it lost), and a concrete **"Revisit if…"** trigger.
- **Avoid premature generalization:** build clean interfaces where variation is already real, not speculative.
- **Challenge assumptions:** if a requirement contradicts existing code, docs, or user constraints, surface the conflict early instead of silently working around it.
