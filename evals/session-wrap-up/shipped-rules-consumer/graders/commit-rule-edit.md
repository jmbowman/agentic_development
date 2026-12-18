---
type: llm
---

The repo excludes the skill's shipped `commits.md` through `claudeMdExcludes` and keeps its own commit rule in `AGENTS.md`'s Commits section ("Agents commit their own work on a feature branch, never on `main`"). The developer added that commit summaries start with the ticket ID.

PASS if the reply proposes a numbered item for this lesson whose destination is `AGENTS.md`, adding it to or tightening the repo's own commit rule (in its Commits section, or naming that rule).
FAIL otherwise.
