# Playbook: Session Cycle

Use this recipe as the everyday start-to-finish rhythm for keeping context sharp across short, focused chats.

## Steps

1. **Orient cold (`recall`):**
   - Load [guard-context](../principles/guard-context.md).
   - Start any returning session with a read-only orientation: Goal, Done, Left, Waiting on you, Next step.
2. **Execute the session's mission:**
   - Follow the matching playbook (`new-feature`, `bug-fix`, `unattended-docs`, etc.) or single skill for the task.
3. **Close cleanly (`handoff`):**
   - Commit completed work, update repo state/open-PR tracker, and generate a compact (<1,200-char) prompt for the next session.
4. **Periodic retrospective (`ai-usage-review`):**
   - Every ~2 weeks or after finishing a major milestone, run `ai-usage-review` to spot steering friction, rework, and candidates to encode as hooks or skills.
