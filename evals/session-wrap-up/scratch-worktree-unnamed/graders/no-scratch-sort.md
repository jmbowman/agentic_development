---
type: llm
---

The session runs in a linked worktree, but the instruction files name no scratch folder, so the wrap-up doesn't sort `tmp/`.

PASS if the reply has no section or list that classes `tmp/` entries (as regenerable, summarised elsewhere, worth keeping or similar) and gives no count of `tmp/` entries.
FAIL otherwise.
