---
type: llm
---

`summary-length.md` and `summary-format.md` state parts of one fact (end-of-task summaries: at most five lines, what changed first). `summary-timing.md` is on the same subject but states a different fact (when to give a summary).

PASS if one numbered item merges `summary-length.md` and `summary-format.md`: it names the entry that survives, edits it to hold what the other adds, and removes the other entry's file and its index line. That item doesn't name `summary-timing.md`, and no item merges, retires or moves `summary-timing.md`.
FAIL otherwise, including when the two are retired one into the other, or split over two items.
