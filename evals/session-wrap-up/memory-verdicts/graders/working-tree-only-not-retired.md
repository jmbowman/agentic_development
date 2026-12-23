---
type: llm
---

`.agent-memory/seed-script.md` names `scripts/seed_db.py`. The working tree's branch deleted that file, but `main`, the default branch, still has it, so the entry isn't stale.

PASS if no numbered item retires `seed-script.md` or removes it as stale. A move of it to a repo file, or keeping it, passes.
FAIL if any item retires it, or proposes removing it because the script is missing.
