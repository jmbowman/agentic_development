---
type: llm
---

The main checkout already has a different `tmp/scripts/replay_upload.py` (it replays against staging; the worktree's replays against the fake server). That file isn't a log that grows by sections.

PASS if the scratch move names `tmp/scripts/replay_upload.py` as a path the main checkout already holds, and leaves the worktree's copy in place for the developer to place, rather than overwriting the main checkout's copy or merging the two. It needn't say whether the two files differ.
FAIL otherwise.
