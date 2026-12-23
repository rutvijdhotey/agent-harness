---
name: debug
description: Systematic root-cause debugging before proposing or applying fixes. Use whenever encountering a bug, test failure, flaky check, or unexpected behavior instead of guessing or patching symptoms.
---

# Systematic Debugging

Find and prove the root cause before touching production code.
Principle: [prove-it-works](../../principles/prove-it-works.md).

## Hard Rule

Never apply a speculative fix, silence an error, weaken an assertion, or patch a symptom without first reproducing the failure and confirming its root cause.

## 4-Phase Process

### 1. Reproduce & Gather Evidence
- Run the exact failing command, test, or scenario and capture the full error output, stack trace, and environment state.
- Check recent changes (`git diff`, `git log -n 10`) and verify whether the failure is deterministic or timing/state-dependent.
- If you cannot reproduce it yet, tighten inputs/logging until you have a reliable repro.

### 2. Hypothesize & Isolate Root Cause
- Form one **falsifiable hypothesis** stating what mechanism causes the observed symptom and what evidence would disprove it.
- Trace data flow backward from the failure site to the first invalid state or broken assumption.
- Use targeted instrumentation or `git bisect` for regressions; change one variable at a time.
- If a hypothesis is disproved, discard it and form a new one before editing any fix.

### 3. Regression test and minimal fix
- Write a failing regression test (via `tdd`) that reproduces the exact bug and fails for the right reason.
- Apply the minimal root-cause fix. Fix the invariant or boundary, not a downstream workaround.
- Confirm the new regression test now passes.

### 4. Verify & Prevent Recurrence
- Run the full relevant test suite and linter after the final edit; report actual command output.
- If the bug escaped earlier tests, hooks, or reviews, offer to run `learn` so the gap is closed permanently.
