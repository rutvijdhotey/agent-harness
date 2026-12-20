# AI Usage Review Report Template

```markdown
# AI Usage Review: <YYYY-MM-DD> to <YYYY-MM-DD>

- **Repository / Scope:** <repo name or workspace>
- **Data sources:** <Git + PR history | Transcript adapter(s): Claude Code / Antigravity / Codex | Git/PR-only fallback>
- **Sample analyzed:** <N> PRs / <M> sessions (<K> rework events + <J> sampled smooth sessions)

## Executive Summary
- <3–5 crisp bullets summarizing steering trend, rework rate, top win, and #1 bottleneck>

## Metrics Snapshot

| Metric | Value | Notes / Proxy Used |
|---|---|---|
| Zero-touch / Light steer | <X%> (<a/n>) | <transcripts or PR-round proxy> |
| Heavy steer / Abandoned | <Y%> (<b/n>) | <link top examples below> |
| Harness rework rate | <Z%> (<c/n>) | Excludes <d> external requirement changes |
| Top rework cause | <Verification gap / Spec / Context drift> | <count> occurrences |
| Most helpful skill | `<skill-name>` | <count> `Helped` |
| Most missed skill | `<skill-name>` | <count> `Missed` |

## Rework & Friction Deep Dives
1. **<Short title>** — *Cause:* <rubric label> | *Evidence:* `<commit SHA / PR # / session ID>`
   - **What happened:** <1–2 sentences>
   - **Why it happened:** <root cause in harness, test, hook, or skill>
2. ...

## Skill Outcomes Summary
- **Working well:** `<skill>` — <brief evidence>
- **Missed opportunities:** `<skill>` — <where it should have fired>
- **Friction to trim:** `<skill>` — <what felt heavy or unclear>

## Top 1–3 Structural Upgrades (Ranked by Leverage)
1. **[Test / Linter / Hook]** <Concrete deterministic check to add> -> *Prevents:* <deep dive #>
2. **[Skill / Agent edit]** <Single concise rule + example in `skills/<name>/SKILL.md`> -> *Prevents:* <deep dive #>
3. **[Follow-up ticket / `learn`]** <Action item + owner>

## Data Gaps / Not Verified
- <E.g., "Wall-clock human attention time not verified (Codex transcripts unavailable; used PR review rounds as proxy).">
```
