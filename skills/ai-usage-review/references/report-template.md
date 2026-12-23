# AI Usage Review Report Template

```markdown
# AI Usage Review: <YYYY-MM-DD> to <YYYY-MM-DD>

- **Repository / Scope:** <repo name or workspace>
- **Data sources:** <Git + PR history | Transcript adapter(s): Claude Code / Antigravity / Codex | Git/PR-only fallback>
- **Sample analyzed:** <N> PRs / <M> sessions (<K> rework events + <J> sampled smooth sessions)

## Executive summary
- <3 to 5 crisp bullets summarizing steering trend, rework rate, top win, and #1 bottleneck>

## Metrics snapshot

| Metric | Value | Notes / Proxy Used |
|---|---|---|
| Zero-touch / Light steer | <X%> (<a/n>) | <transcripts or PR-round proxy> |
| Heavy steer / Abandoned | <Y%> (<b/n>) | <link top examples below> |
| Harness rework rate | <Z%> (<c/n>) | Excludes <d> external requirement changes |
| Top rework cause | <Verification gap / Spec / Context drift> | <count> occurrences |
| Most helpful skill | `<skill-name>` | <count> `Helped` |
| Most missed skill | `<skill-name>` | <count> `Missed` |

## Rework and friction deep dives
1. **<Short title>** | *Cause:* <rubric label> | *Evidence:* `<commit SHA / PR # / session ID>`
   - **What happened:** <1 to 2 sentences>
   - **Why it happened:** <root cause in harness, test, hook, or skill>
2. ...

## Skill outcomes summary
- **Working well:** `<skill>`: <brief evidence>
- **Missed opportunities:** `<skill>`: <where it should have fired>
- **Friction to trim:** `<skill>`: <what felt heavy or unclear>

## Top 1 to 3 structural upgrades (ranked by leverage)
1. **[Test / Linter / Hook]** <Concrete deterministic check to add>. *Prevents:* <deep dive #>
2. **[Skill / Agent edit]** <Single concise rule and example in `skills/<name>/SKILL.md`>. *Prevents:* <deep dive #>
3. **[Follow-up ticket / `learn`]** <Action item and owner>

## Data Gaps / Not Verified
- <E.g., "Wall-clock human attention time not verified (Codex transcripts unavailable; used PR review rounds as proxy).">
```
