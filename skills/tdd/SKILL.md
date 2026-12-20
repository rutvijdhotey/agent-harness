---
name: tdd
description: Strict test-driven development (red-green-refactor) for implementing features or bug fixes. Use whenever writing production behavior or regression tests so every behavior is proven by a failing test first.
---

# Test-Driven Development (TDD)

Single lean owner for strict red → green → refactor implementation.
Principle: [prove-it-works](../../principles/prove-it-works.md).

## The Iron Law

No production behavior without a failing test that demands it first. If you wrote production code before a failing test, stop, add or rewrite the test to prove it actually fails without the change, and verify the failure reason.

## Loop: Red → Green → Refactor

1. **Red — write one failing test:**
   - Express one clear behavior or edge case through the public interface.
   - Run the test and **watch it fail for the right reason** (assertion or missing behavior, not a syntax error or unrelated setup crash).
2. **Green — write the minimal code to pass:**
   - Implement only what is needed to make the failing test pass — no speculative features or premature abstractions.
   - Run the test suite and confirm the new test and all existing tests pass.
3. **Refactor — clean up while green:**
   - Remove duplication, clarify names, and tighten types/boundaries only after tests are green.
   - Re-run tests after each refactor step; never change behavior and structure in the same unverified jump.

## What to Test

- **Behavior over internals:** assert observable outputs, state transitions, and contracts rather than private helper calls or mock choreography.
- **Boundaries and failure paths:** cover empty/null inputs, invalid states, error returns, and concurrency or ordering edge cases relevant to the slice.
- **Keep tests fast and deterministic:** avoid sleeps, live network calls, and shared mutable global state.

## Done Check

- Every new or changed behavior has a corresponding test that failed before the change and passes after it.
- Full relevant test suite runs green after the final edit.
