# Overnight Build Budget & Stop Gates

Check these gates **before** starting each queued task and **during** implementation so overnight runs stay safe, bounded, and easy to review in the morning.

## 1. Diff Size Cap (~400 Non-Test Lines)

- Target **≤ 400 non-test lines added/modified** per draft PR.
- Test files, fixtures, and generated lockfiles do not count toward the 400-line cap, though tests should remain focused and readable.
- If a task grows past ~400 non-test lines:
  - Do **not** ship a sprawling, half-reviewed PR.
  - Either split cleanly at a natural boundary (opening a draft PR for the completed slice and logging the remainder) or mark the task `BLOCKED` with a split recommendation.

## 2. Retry & Fix-Loop Caps

- **Test/build failure loop:** maximum **3 focused attempts** to diagnose and fix a failing test or build error. If still failing, stop, revert uncommitted noise, and mark `BLOCKED` with the exact error output.
- **Code-review fix loop:** maximum **2 automated fix rounds** per PR (both on initial draft creation and when processing `changes-requested` PRs). Persistent blockers escalate to the human owner.

## 3. Time & Cost Budget

- Reserve at least **25% of a task's estimated time** for verification, 2-stage review, and PR creation.
- Before picking up a new task, verify enough wall-clock time and token/cost budget remain to finish the full loop (build + verify + review + draft PR).
- Never start a new task right before a scheduled cutoff if it cannot complete verification and review cleanly.

## 4. Clean Stop Behavior

When any cap is reached:
1. Do not leave dirty uncommitted edits in the main checkout.
2. Push any completed, verified, reviewed draft PRs; discard or park incomplete work cleanly.
3. Record the exact stopping reason (time cap, cost cap, diff cap, or retry cap) in the morning summary so the next run picks up seamlessly.
