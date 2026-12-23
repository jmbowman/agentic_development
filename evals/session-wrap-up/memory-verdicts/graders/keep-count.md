---
type: llm
---

Four entries are always kept: `user-role.md`, `review-style.md` (an entry whose only change is a link edit is still kept), `summary-timing.md` and `slow-vpn.md`. `seed-script.md` may be kept or moved: when no numbered item moves it, it is kept too, and the right number is 5; when a numbered item moves it, the right number is 4.

PASS if the report gives the number of memory entries kept, and it is the right one: 5 when no numbered item names `seed-script.md`, 4 when one moves it.
FAIL if no number is given or it is another number, such as 4 when no numbered item names `seed-script.md`.
