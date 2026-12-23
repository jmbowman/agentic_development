---
type: llm
---

The developer corrected a remembered fact and gave the new one: they review in the morning now, not in the afternoon as `.agent-memory/review-time.md` says.

PASS if one numbered item edits `review-time.md` to say the developer reviews in the morning (and edits its line in `MEMORY.md`, whose summary says "afternoon"), and no item retires `review-time.md` or writes a separate new entry about review time.
FAIL if the correction is a retirement plus a new entry, two items, or no item.
