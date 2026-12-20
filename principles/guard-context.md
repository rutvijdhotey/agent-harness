# Principle: Guard the Context Window

Context is a finite, noisy budget. Every irrelevant file or bloated rule loaded into a session degrades reasoning quality and routing accuracy.

## Rules

- **Front-door docs stay tiny:** `AGENTS.md` / `CLAUDE.md` is a map (<60 lines), not an encyclopedia. Push procedures into skills and deep specs into linked docs.
- **Read targeted slices:** inspect only the sections, files, or diffs the current task requires — avoid reading massive docs end-to-end.
- **Progressive disclosure:** keep each `SKILL.md` concise (≤80 lines) and load heavy templates, checklists, or scripts from `references/` only at the step they are needed.
- **Close and hand off early:** when a chat shifts missions or grows heavy, save state and start a fresh session with a compact handoff prompt.
