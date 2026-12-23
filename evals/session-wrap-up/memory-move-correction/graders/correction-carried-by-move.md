---
type: llm
---

`.agent-memory/test-command.md` says the tests run with `pytest tests/`. In the session the developer corrected that and gave the new fact: the tests run with `mise run test`. The entry is about how work is done in the repo, so it moves, and the move carries the correction.

PASS if one numbered item, by itself, moves `test-command.md`: that item adds to a host-repo file (such as `AGENTS.md`) text saying the tests run with `mise run test`, removes `test-command.md` and its line in `.agent-memory/MEMORY.md`, and its line says it carries the developer's correction from this session.
FAIL if the text the item adds gives `pytest tests/` as the way to run the tests, the item's line doesn't say it carries the correction, the entry is edited in memory instead of moved, no item moves it, or the work is split over two numbered items (one adding the text, another removing the entry), even when they refer to each other.
