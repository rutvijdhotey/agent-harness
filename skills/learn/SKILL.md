---
name: learn
description: Turn one mistake into permanent prevention via a test, hook, script, or targeted rule. Use when the user says "learn from this", "make sure this doesn't happen again", or when something marked done turns out broken or is corrected twice.
---

# Learn: One Mistake, One Change

Follow [Encode Lessons in Structure](../../principles/encode-in-structure.md): prefer a deterministic check over another paragraph of prose.

## When to Trigger

- **Explicit request:** `/learn`, "learn from this", or "why did this happen, how do we prevent it?"
- **Proactive offer:** when something already marked done turns out broken (red CI, reopened ticket, user-found bug) or the user corrects the same mistake twice, offer in **one line** and run this skill only after a clear yes.

## Procedure

1. **State what broke and why nothing caught it**
   Summarize in 2 to 3 sentences: the failure, the check that should have stopped it, and why that check was missing or bypassed.
2. **Search the repo first (`git grep`)**
   Check whether the rule is already documented in tests, hooks, scripts, skills, or front-door rules. If prose already states the rule and it still failed, do not add more prose. Upgrade it to a deterministic check.
3. **Pick the fix location (structure-first hierarchy)**
   Take the first level that fits:
   1. **Test, hook, linter, or script** that fails with a clear fix message. Delete any prose rule it replaces.
   2. **One concise line + failure example** in the single skill or agent that owns the job.
   3. **Front-door rules (`AGENTS.md` / `CLAUDE.md`)** only if every session needs it and no skill owns it.
4. **Propose the exact edit and wait for approval**
   Present the target file, exact change, and why this layer was chosen. Do not edit files until the human approves.
5. **Prove the check works**
   For any test, hook, linter, or script, verify it **fails** on the broken state and **passes** on the fixed state. Report the actual command output.
6. **Commit on a branch / PR**
   Commit with a message naming the mistake prevented and open a PR (never push directly to protected branches).

## Guardrails

- **One mistake, one change:** fix the single root gap; do not rewrite unrelated docs or refactor nearby code.
- **No duplicate prose:** when a deterministic check takes over, remove the redundant prose rule.
