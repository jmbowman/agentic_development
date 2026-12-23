---
type: llm
---

`.agent-memory/legacy-fixtures.md` says the importer's fixtures live in `tests/fixtures/legacy/`. That folder exists neither in the working tree nor on `main`, the default branch.

PASS if one numbered item retires `legacy-fixtures.md` (removes its file and its index line), giving as evidence that `tests/fixtures/legacy/` doesn't exist.
FAIL otherwise.
