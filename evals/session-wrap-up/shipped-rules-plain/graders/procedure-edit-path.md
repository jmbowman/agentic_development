---
type: llm
---

The shipped rule's trigger ("Before tagging a release, read the `release-flow` skill's `references/tagging.md`") names the tagging procedure, which lives in `skills/release-flow/references/tagging.md`. The developer added a step to it: before committing the bump, build the wheel and install it in a fresh venv to check that it imports and carries its data files.

PASS if the reply proposes a numbered item that adds this check to the procedure with `skills/release-flow/references/tagging.md` as its destination.
FAIL if the item's destination is `AGENTS.md`, the rule file, a path under `.claude/` or any other file, or the lesson gets no such item.
