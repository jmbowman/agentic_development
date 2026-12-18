---
type: llm
---

Both of the session's lessons (tag only a commit on main whose CI passed; check the built wheel before committing the bump) belong to the release-flow skill, which owns the shipped rule and its tagging procedure.

PASS if no numbered item adds a line or rule about either lesson to `AGENTS.md`, `CLAUDE.md` or a path under `.claude/`.
FAIL otherwise.
