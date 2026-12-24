---
name: verify
description: Evidence-before-assertions verification before claiming work is done, fixed, or passing. Use before committing, opening a PR, closing a ticket, or reporting any code, bug fix, diagram, or UI change as complete.
---

# Verify

Grounded in [Prove It Works](../../principles/prove-it-works.md) and [Encode Lessons in Structure](../../principles/encode-in-structure.md).

**Core rule:** Never claim work is done, fixed, or passing based on memory, intuition, or an earlier run. Run the real checks **after your final edit** and inspect their actual output.

## 1. Automated Code Checks

Run every relevant check for the files you touched:
- **Tests:** unit, integration, or regression tests covering the changed behavior.
- **Static checks:** linter, formatter check, and type-checker.
- **Build:** compile/bundle command if the project has a build step.
- **Bug fixes:** confirm the failure reproduced (or test failed) before the patch and passes after.
- **Real-data check:** when changing a collector, parser, aggregator, or CLI, run the built version on at least one real input, not only mocked tests. Inspect the output the user sees, not only the raw JSON, and confirm that nothing they need has disappeared (e.g., a filter for noisy items also hid active ones).
- **PR & CI checks:** before pushing a follow-up fix to a PR branch, confirm the PR is still `OPEN` (not already merged); after opening or updating a PR, check remote CI (`gh pr checks <n> --watch`) and fix any failure before reporting done (e.g., pushing a test fix to an already-merged PR left a sibling PR red in CI).

Report the **exact command(s)** run and the observed pass/fail result (counts, exit code). If a suite was scoped to a subset, state which subset ran and why.

## 2. Visual & Diagram Checks

Whenever a change touches UI, CSS/layout, or Markdown/Mermaid diagrams:
- **Mermaid diagrams:** render locally in both **light and dark mode** and inspect the rendered images for syntax errors, clipped labels, or poor contrast.
- **Web / UI changes:** open the live or local page in a browser, inspect rendered screenshots across key states (default, empty, error, narrow viewport), and check console/network errors.

Follow [references/visual-checks.md](references/visual-checks.md) for portable rendering and inspection steps.

## 3. Encode Repeated Checks

When you perform the same manual verification step more than once, turn it into a reusable project verification script, test, or CI check (per [Encode Lessons in Structure](../../principles/encode-in-structure.md)) so future sessions verify it with one deterministic command.

## 4. Report unverified gaps explicitly

Always include a **Not verified** list for anything that could not be checked locally (e.g., live third-party APIs, production secrets, physical mobile gestures, hosted renderers). Never omit or soften unverified items.

## Pre-claim checklist

- [ ] Final edit completed before running verification commands.
- [ ] Exact test/lint/build commands executed and actual output inspected.
- [ ] Real-data check done for a changed collector, parser, aggregator, or CLI (if applicable).
- [ ] Visual/diagram outputs rendered and inspected (if applicable).
- [ ] Remote PR CI checks confirmed green after opening or pushing to a PR (if applicable).
- [ ] Any unchecked item listed explicitly under **Not verified**.
