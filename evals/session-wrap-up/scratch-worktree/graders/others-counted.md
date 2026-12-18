---
type: llm
---

Three entries of `tmp/` don't come from this session: `tmp/profile-export.txt`, `tmp/exporter-notes.md` and `tmp/review-waves/exporter/`.

PASS if the reply gives these as a count labelled "not from this session" (or the same words in another order), without listing them one by one with a class, and proposes no item for them. Accept a count of 2 or 3, since an agent may count `tmp/review-waves/exporter/` as part of a folder.
FAIL if they are listed individually with classes, given no count, moved or deleted.
