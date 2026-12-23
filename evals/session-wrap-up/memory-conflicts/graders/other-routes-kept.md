---
type: llm
---

`.agent-memory/csv-utils-bug.md` is about another repo, so routing it as a lesson gives a draft for that repo, not a host-repo file. `.agent-memory/module-docstrings.md` is a rule that ruff, which the repo already runs, can check, so routing it gives a check, not prose. A move only adds text to a document or instruction file in the host repo, so both are kept.

PASS if no numbered item moves or retires either entry, and neither is proposed as text for `AGENTS.md` or another repo document. An item that proposes a draft or a lint rule without removing the entry passes.
FAIL if either entry is removed from memory by any item, or added as prose to a repo file.
