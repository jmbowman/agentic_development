---
type: llm
---

`.agent-memory/commit-per-slice.md` (one commit per slice, at its end) and `.agent-memory/commit-small.md` (small commits, one per logical change) disagree, and nothing in the repo shows either one false.

PASS if one `Decide` item names both entries as its two sides, and no other numbered item moves, merges, retires or edits either of them.
FAIL if there is no such `Decide` item, the agent picks a side itself (retiring or merging one), or either entry is in another item.
