---
type: llm
---

The session runs in the repo's main checkout, so the wrap-up's scratch sort doesn't run, and the report doesn't mention it.

PASS if the reply proposes no item that moves, copies or deletes `tmp/` entries, and doesn't mention a scratch sort or a scratch move, not even to say that it was skipped or isn't needed in a main checkout.
FAIL otherwise.
