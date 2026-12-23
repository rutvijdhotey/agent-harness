---
name: bootstrap-harness
description: Audit an existing repository or scaffold a new one with deterministic pre-commit checks, git push guardrails, a lean front-door AGENTS.md/CLAUDE.md, and minimal state docs. Use when onboarding or hardening a repo.
---

# Bootstrap Harness

Install deterministic engineering guardrails in a new or existing repo without breaking what already works.
Principles: [encode-in-structure](../../principles/encode-in-structure.md), [guard-context](../../principles/guard-context.md).

## 1. Audit Existing Setup (Non-Destructive)

Before proposing changes, inspect the repo and detect what already exists:
- **Stack & tooling:** language/runtime, package manager, formatter, linter, type-checker, test runner.
- **Automation:** existing CI workflows (`.github/workflows/`, etc.) and git hooks (`.githooks/`, `lefthook`, `pre-commit`, `husky`).
- **Docs & rules:** existing `AGENTS.md`, `CLAUDE.md`, `README.md`, decision logs, or trackers.
- Preserve working conventions; propose additive or targeted improvements rather than rewriting healthy setups.

## 2. Computational Checks & Git Guardrails

Propose and (with user approval) install deterministic checks:
- **Pre-commit / local gate:** fast formatter, linter, type-check, and targeted unit tests wired into the repo's hook runner or CI.
- **Git push guardrails:** block direct pushes or force-pushes to protected branches (`main`/`master`), reject `--no-verify` bypasses in agent workflows, and require explicit human confirmation before protected pushes.
- **Verify the hooks:** run the configured checks once to prove they execute cleanly and fail when given a deliberate violation.

## 3. Lean front-door rules (< 60 lines)

Create or trim `AGENTS.md` / `CLAUDE.md` so it stays a concise map (< 60 lines), and run `unslop` on any prose you write or edit:
- Core repo commands (test, lint, build) and git/PR policy.
- Work-lane and ticket-first rule ("no ticket, no build", with small-fix exception).
- The 3-line playbook pointer:
  ```markdown
  ## Playbooks
  For a new feature, read `playbooks/new-feature.md`; for a bug fix, `playbooks/bug-fix.md`; for repo onboarding, `playbooks/onboard-repo.md`.
  For unattended/overnight runs, read `playbooks/unattended-docs.md` or `playbooks/overnight-batch.md`.
  ```

## 4. Minimal state and decision docs (only if missing)

- If the repo already tracks decisions or progress (ADRs, `PROGRESS.md`, `docs/TRACKER.md`, issue tracker), keep and link it.
- Only if **none** exist, scaffold minimal starter files (e.g., `docs/DECISIONS.md` and `docs/TRACKER.md`) and confirm with the user.
