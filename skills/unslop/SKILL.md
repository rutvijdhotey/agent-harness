---
name: unslop
description: Cut AI writing tells and tighten prose in docs, PR descriptions, specs, or messages. Use when asked to "unslop", de-AI, tighten, simplify, or make writing sound direct and human.
---

# Unslop

Edit text to remove AI writing patterns. Scan for the rules below, then rewrite while preserving meaning and intended tone. Adapted from `cursor/plugins` `pstack/unslop`.

## Rules

1. No trailing "-ing" phrases that add no fact ("highlighting...", "ensuring...").
2. No vague attributions ("experts believe"). Name the source or delete.
3. No AI buzzwords: additionally, crucial, delve, enhance, foster, landscape, pivotal, showcase, testament, underscore, vibrant.
4. Say "is" or "has", not "serves as", "stands as", "boasts", or "features".
5. No "not just X, but Y". State the point directly.
6. Do not force ideas into threes.
7. One name per thing; repeat it instead of rotating synonyms.
8. No "from X to Y" unless X and Y sit on a real scale.
9. No em dashes, en dashes, or hyphens used as dashes, and no parentheses in their place. Use a period or a comma.
10. Use a colon before a list or example, never mid-sentence as a connector.
11. Do not bold every proper noun or acronym.
12. No bold label and colon that restates its line ("**Performance:** Performance improved...").
13. Use sentence case headings, straight quotes, and no decorative emojis.
14. No chatbot openers or closers ("I hope this helps!", "Great question!"). Respond directly.
15. Cut filler ("in order to" becomes "to"; delete "it is important to note that").
16. One hedge at most: "may".
17. No generic conclusions. State specific plans, mechanisms, or numbers.
18. Replace abstract metaphor nouns (substrate, wedge, vector, nexus, primitive, paradigm, ratchet, flywheel, north star) with the concrete word.
19. Say what it does, not how it feels. Cut any sentence that could appear unchanged in another project's docs.
20. One idea per sentence; active voice; plain words ("use", not "utilize" or "leverage"); cut weak adverbs or use a stronger verb.
21. Write whole sentences with articles and verbs. Spell out arrows and abbreviations in prose.
