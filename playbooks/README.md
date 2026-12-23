# Playbooks

End-to-end recipes that chain individual skills and principles together for common engineering missions. **Playbooks are plain Markdown docs, not registered skills.** Reference them via a short pointer in your repo's `AGENTS.md` or `CLAUDE.md`.

## Index

| Playbook | When to use | Skill sequence |
|---|---|---|
| `new-feature.md` | Designing and shipping a new capability | `grill-me` → `record-decision` → `to-tickets` *(approve)* → `build-tickets` (`tdd`) → `verify` → `code-review` → `unslop` → `handoff` |
| `bug-fix.md` | Investigating and fixing a defect | `debug` → `tdd` → `verify` → offer `learn` |
| `overnight-batch.md` | Autonomous queued tasks into draft PRs | `overnight-build` → `code-review` → `unslop` → `handoff` |
| `unattended-docs.md` | Multi-tier docs, research, or batch work while away | `unattended-run` → `verify` → `unslop` → `handoff` |
| `onboard-repo.md` | Adding this harness to a new or existing repo | `bootstrap-harness` → `recall` |
| `session-cycle.md` | Normal start-to-end daily work rhythm | `recall` → *(work)* → `handoff` → periodic `ai-usage-review` |
