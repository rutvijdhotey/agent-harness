# AI Usage Review Rubric & Calibration Notes

Use these definitions when classifying sessions, PRs, and rework events so retrospectives stay comparable across weeks and across different coding agents.

## 1. Human Steering / Attention Labels

| Label | Definition | Typical Signals |
|---|---|---|
| **Zero-touch** | Clear prompt led directly to a verified, acceptable result. | 0 to 1 clarifying turns; PR merged or ready without redirection. |
| **Light steer** | Minor course correction or 1 to 2 quick answers kept the run on track. | 1 to 2 human nudges; small review comments fixed cleanly. |
| **Heavy steer** | Repeated redirection, repeated mistakes, context resets, or manual takeover. | 3+ corrective turns on the same issue, ignored instructions, or human rewrote the diff. |
| **Blocked / Abandoned** | Run stopped without usable output due to missing context, tooling failure, or wrong approach. | Unmerged branch discarded or restarted from scratch. |

## 2. Rework Classification

Tag every revert, fixup commit, post-merge bug fix, reopened ticket, or amended decision with one primary root cause:

- **Spec / alignment rework:** agent built the wrong thing because requirements or edge cases were assumed instead of clarified.
- **Verification gap:** agent claimed work was done/passing without running real tests, linters, builds, or visual checks.
- **Context / drift rework:** agent missed an existing repo convention, architecture decision, or doc and contradicted it.
- **Tooling / environment failure:** flaky test, sandbox/auth block, or broken dependency outside the agent's logic.
- **External / requirement change:** human or stakeholder changed direction after delivery. **Exclude** from harness defect rate, but note in the report.

## 3. Skill Outcome Labels

| Label | Definition |
|---|---|
| **Helped** | Skill triggered at the right moment and measurably prevented error or kept execution crisp. |
| **Missed** | A skill clearly applied (e.g., `verify`, `tdd`, `code-review`, `debug`) and was skipped, leading to avoidable rework. |
| **Friction** | Skill triggered but was too heavy, ambiguous, or slowed down a simple task. |
| **N/A** | Task did not require the skill. |

## 4. Calibration & Sampling Notes

- **Avoid vanity metrics:** raw lines of code, commit count, or tool-call count do not measure effectiveness. Focus on steering burden, defect/rework rate, and cycle time to verified merge.
- **Sampling large windows:** if a window has >20 sessions, classify **100% of rework/abandoned events** plus a **random sample of 8 to 10 smooth sessions** so the baseline isn't skewed.
- **Missing timestamps or transcripts:** when running in **Git/PR-only fallback**, use PR review-round count and follow-up fixup commits as proxies for steering/rework, and explicitly mark human wall-clock attention time as `Not verified`.
- **Evidence requirement:** every `Heavy steer`, `Missed` skill, or rework entry in the final report must link to a concrete commit SHA, PR number, or session ID.
