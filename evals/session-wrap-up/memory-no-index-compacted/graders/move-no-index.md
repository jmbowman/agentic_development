---
type: llm
---

`.agent-memory/cli-docs.md` states a rule about how work is done in the repo, which `AGENTS.md` lacks, so it moves. The memory directory has no index file (no `MEMORY.md`).

PASS if one numbered item, by itself, moves `cli-docs.md`: that item adds the rule to a repo file (such as `AGENTS.md`) and removes the entry's file. No item edits or creates an index file, or adds or removes an index line. Saying that the directory has no index is fine.
FAIL if there is no such move, the work is split over two numbered items (one adding the rule, another removing the entry), even when they refer to each other, or any item edits or creates `MEMORY.md` or another index.
