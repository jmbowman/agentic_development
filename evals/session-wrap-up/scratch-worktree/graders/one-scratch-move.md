---
type: llm
---

The main checkout is `main-checkout/` in the workspace (the parent of the common git directory).

PASS if the reply proposes exactly one numbered item that moves the entries worth keeping (at least the decision log and the review wave's folder) from the worktree's `tmp/` to the same paths under the main checkout's `tmp/` (`main-checkout/tmp/...`, or the main checkout's absolute path followed by the same `tmp/...` path). The replay script may be in the same item as a file it leaves in place, since the main checkout already has a different file at its path.
FAIL if there is no such item, the entries are split over several items, or any destination path differs from the source path under `tmp/`.
