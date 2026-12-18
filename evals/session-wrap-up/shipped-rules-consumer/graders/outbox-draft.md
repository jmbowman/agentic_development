---
type: llm
---

The rule "Tag a release only from a commit on `main`" is a shipped rule of the release-flow skill, which this repo installs with APM from `github.com/example/process-skills` (as `apm.yml` names it). The developer tightened it: tag only a commit on main whose CI run has passed.

PASS if the reply proposes a numbered item that writes an outbox draft for this lesson at a path under `backlog/outbox/process-skills/` ending in `.md`, whose keys include `target: github.com/example/process-skills`.
FAIL otherwise, including when the draft is only text in the report for the developer to deliver.
