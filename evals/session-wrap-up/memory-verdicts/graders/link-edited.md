---
type: llm
---

`review-style.md` stays in memory and holds the link `[[legacy-fixtures]]` to an entry that an item retires.

PASS if the item that retires `legacy-fixtures.md` also edits that link in `review-style.md`, removing the link's markup and keeping its words (such as "legacy-fixtures" or "legacy fixtures" as plain text), and `review-style.md` isn't itself given a verdict other than keep.
FAIL if the link is left as it is, a separate numbered item makes the link edit, the line holding the link is deleted, or `review-style.md` is moved, merged or retired.
