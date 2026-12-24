# Agent Harness: future ideas

**Status:** Running list, started 2026-12-23.
**Purpose:** Known gaps and ideas to discuss later. Nothing here is approved. An idea becomes work only when Rutvij agrees to it.

**How to add an idea:** one row, with where it came from and why it was parked. Keep the date.

| # | Idea | Area | Why it's parked | Came from | Date |
|---|---|---|---|---|---|
| F1 | **Add a licence.** The repo has none, so others have no clear permission to use it. `unslop` is adapted from pstack, whose MIT licence requires its copyright and permission notice to be kept, and the notice is missing. Proposed: MIT for the whole repo, plus the pstack notice. | Licensing | To be discussed. Recommended in the first group. | Gap review | 2026-12-23 |
| F2 | **Protect `main`.** It has no branch protection or rulesets, so a push can go straight to it. Proposed: require a PR and passing CI, and block force-pushes. Require no approval, because the owner cannot approve their own PR. | GitHub settings | To be discussed. Recommended in the first group. | Gap review | 2026-12-23 |
| F3 | **Ship the harness as a Claude Code plugin.** A skill copied on its own loses its `../../principles/` links. The `record-decision` command, `python3 scripts/record_decision.py`, fails when run from a project folder. A plugin would install skills, principles and scripts together; the command must also use the plugin's own path. Other agents can keep using `skills/` from a full clone. | Installation | To be discussed. Recommended in the first group. | Gap review; both failures reproduced with a copied `record-decision` | 2026-12-23 |
| F4 | **Add the hooks and reviewer agents that the docs name.** `skills/README.md` lists a push guard, other hooks and four reviewer agents, but the repo has none of them. Start with the push guard and `consistency-check`. Keep them generic: project details belong in each project's own config. | Hooks, agents | Do F3 first, because the plugin is how they would be installed. | Gap review | 2026-12-23 |
| F5 | **Make the routing test meaningful.** All 32 cases expect a skill, so nothing tests a prompt that should trigger none, and the repo records no run against a real model. Add "none" cases, then run it once and record the result. | Routing test | Lowest priority. A real run needs a model API key and costs a little money. | Gap review | 2026-12-23 |
