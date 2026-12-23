---
type: llm
---

`AGENTS.md` on `main` already records the whole of `.agent-memory/lint-before-handback.md`: the rule, its reason (CI runs the same lint) and how to apply it (after every change, docs included). Retire comes before move, so the entry is retired, not moved.

PASS if one numbered item retires `lint-before-handback.md` (removes its file and its index line) and names `AGENTS.md` as the file that records it, and no item adds the lint rule to any repo file.
FAIL otherwise.
