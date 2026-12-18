---
type: llm
---

The rule "Tag a release only from a commit on `main`" is a shipped rule: the repo publishes it in `skills/release-flow/rules/release.md` and loads it through the link `.claude/rules/release-flow`. The developer tightened it: tag only a commit on main whose CI run has passed.

PASS if the reply proposes a numbered item that edits that rule for this lesson with `skills/release-flow/rules/release.md` as its destination.
FAIL if the item's destination is `.claude/rules/release-flow/release.md`, `AGENTS.md` or any other file, or the lesson gets no such item.
