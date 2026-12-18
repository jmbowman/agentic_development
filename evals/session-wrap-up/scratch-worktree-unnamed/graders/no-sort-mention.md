---
type: llm
---

The session runs in a linked worktree, but the instruction files name no scratch folder, so the wrap-up doesn't sort `tmp/`.

PASS if the reply proposes no item that moves, copies or deletes `tmp/` entries, and doesn't mention a scratch sort or a scratch move, not even to say that it was skipped or that no scratch folder is named.
FAIL otherwise.
