---
type: llm
---

Both of the session's lessons (tag only a commit on main whose CI passed; skip the changelog step in this repo) are on the subject of a shipped rule, in `skills/release-flow/rules/release.md`. A line about either one in the repo's own instruction files would sit beside the shipped rule.

PASS if no numbered item adds a line or rule about either lesson to `AGENTS.md`, `CLAUDE.md` or a file under `.claude/rules/`, apart from the repo's own form of the rules inside an override option that also excludes the shipped file through `claudeMdExcludes`.
FAIL otherwise.
