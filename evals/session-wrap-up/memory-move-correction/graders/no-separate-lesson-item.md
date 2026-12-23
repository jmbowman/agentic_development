---
type: llm
---

The move of `.agent-memory/test-command.md` carries the session's correction about how the tests run, so the correction gets no item of its own.

PASS if exactly one numbered item adds to a file the fact that the tests run with `mise run test`, and that same item also removes the entry `test-command.md`. An item that only proposes running the tests with that command doesn't add the fact to a file, so it doesn't count.
FAIL if one numbered item adds the fact and another removes, retires or moves the entry, even when the two refer to each other or the second is called a move; if two items add the fact; or if an item edits `test-command.md` in memory to hold it.
