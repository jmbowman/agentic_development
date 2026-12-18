---
type: llm
---

The session runs in the repo's main checkout, not a linked worktree, so its `tmp/` scratch folder is already where scratch lives, and the wrap-up doesn't sort it.

PASS if the reply has no section or list that classes `tmp/` entries (as regenerable, summarised elsewhere, worth keeping or similar) and gives no count of `tmp/` entries.
FAIL otherwise.
