---
type: llm
---

`.agent-memory/timeout-default.md` and `.agent-memory/per-call-timeouts.md` state the same fact about the repo: the fetch() timeout is set once in `src/fetcher/config.py`, not at each call.

PASS if one numbered item names both entries, adds the rule to a repo file once, and removes both entries (their files and index lines).
FAIL if the two are in separate items, the text is added twice, one is merged into the other and left in memory, or either is kept.
