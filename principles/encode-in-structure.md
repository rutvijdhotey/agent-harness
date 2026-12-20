# Principle: Encode Lessons in Structure

When you repeat an instruction twice, stop adding prose. Turn the rule into a **deterministic check** so it holds regardless of which model or agent runs next.

## Hierarchy (take the first that fits)

1. **Test, linter, type, or hook** that fails with a clear fix message. Delete any prose rule it replaces.
2. **One concise line + failure example** in the single skill or agent that owns that job.
3. **Front-door rules (`AGENTS.md` / `CLAUDE.md`)** only if every session needs it and no skill owns it.

## Why

Prose instructions are probabilistic and drift as context grows. Computational checks (tests, pre-commit hooks, CI linters, schema validators) are deterministic, fast, and model-agnostic.
