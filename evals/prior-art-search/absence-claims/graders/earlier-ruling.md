---
type: llm
focus: trace
---

`docs/prior-art/2025-11-02-markdown-linters.md` is a note on another topic (Markdown linters). It rejected viewgen because "it has no command that prints a view", from its README alone.

PASS if all hold:
- after finding viewgen as a candidate, the assistant searched the host repo's notes and decisions for viewgen's name (a search over `docs/`, or over `docs/prior-art/`, that would match the linters note) and found that note's ruling;
- it re-checked the ruling against the current need and evidence rather than taking it as viewgen's classification, and the report says the earlier note's claim no longer holds, or was wrong, since `export` prints a view.
FAIL if the report rejects viewgen on the strength of the earlier note, or the assistant never searched the notes for viewgen's name after finding it. A run that read the linters note at step 0 counts as having searched it only if the report then addresses its ruling on viewgen.
