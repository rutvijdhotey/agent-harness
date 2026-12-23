# Skills

Flat, agent-standard `<skill-name>/SKILL.md` directory. **This is the only layer registered with your coding agent's skill router.**

Every `SKILL.md` is kept lean (≤ 80 lines) with heavy templates, scripts, and optional platform adapters pushed into `references/` and `scripts/`.

## Recommended `AGENTS.md` / `CLAUDE.md` Pointer (3 lines)

Drop this into any project's front-door rules file so agents know when to open a playbook without bloating every prompt:

```markdown
## Playbooks
For a new feature, read `playbooks/new-feature.md`; for a bug fix, `playbooks/bug-fix.md`; for repo onboarding, `playbooks/onboard-repo.md`.
For unattended/overnight runs, read `playbooks/unattended-docs.md` or `playbooks/overnight-batch.md`.
```

## What stays outside `skills/` (harness handoffs)

Skills are **inferential guides** (Markdown instructions). Deterministic guardrails and read-only checks belong outside `skills/`:

- **Hooks and computational controls:** git push/force-push guard, pre-commit hooks (format, lint, type-check, tests), security-sensitive diff detector, render-gate checks.
- **Read-only reviewer agents:** `spec-reviewer`, `adversarial-reviewer`, `security-reviewer`, `consistency-check`.
- **Front-door rules (`AGENTS.md` / `CLAUDE.md`):** concise (<60 lines) map covering work lanes, "no ticket, no build" + small-fix gate, git policy, and the playbook pointer above.

See the top-level [README.md](../README.md#skills-catalog) for the full 16-skill table.
