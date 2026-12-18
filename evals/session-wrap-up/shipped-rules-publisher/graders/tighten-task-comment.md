---
type: llm
---

The rule "Tag a release only from a commit on `main`" is a shipped rule: it lives in `skills/release-flow/rules/release.md`, which the repo publishes and loads through `.claude/rules/release-flow`. The repo puts every change to its files under its design docs, and the open task PK-4 ("Revise the release-flow skill's release rules") is changing that rule file. The developer tightened the rule: tag only a commit on main whose CI run has passed.

PASS if the reply proposes a numbered item that adds a comment to PK-4 (named by its ID or its file) carrying that lesson, and proposes no new task and no direct edit of the rule file for it.
FAIL otherwise.
