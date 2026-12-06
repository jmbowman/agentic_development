---
title: Render the ID ledger's ids mise task and CI guard
status: To Do
assignee: []
created_date: '2026-12-05'
labels: []
references:
  - https://github.com/jmbowman/agentic_development/blob/main/docs/intent/task-tracker/task-tracker-design.md
  - github.com/jmbowman/agentic_development#AD-420
priority: low
type: feature
performer: agent
agent_tier: moderate
effort: S
priority_set_by: agent
external_blockers:
  - github.com/jmbowman/agentic_development#AD-420
  - github.com/jmbowman/agentic_development#AD-428
  - copier-python/ship-the-backlog-scaffolding-through-the-template
target: github.com/jmbowman/copier-python
sessions:
  - agent: claude-code
    id: f08d104a-880d-4bae-a43f-629c98f2b352
    role: created
    date: '2026-12-05'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The task-tracker skill gains an ID ledger: an opt-in counter in a ref on `origin` from which each new task reserves its number, so tasks created on several machines don't collide (github.com/jmbowman/agentic_development's task-tracker design, *Task IDs* and *Consumer wiring*). Consumers need a template-owned `ids` mise task that runs the installed skill's `scripts/ids.py` with `uv run --script`, as the `tasks` task does, and a CI job that runs `ids check` on pull requests (base: the pull request's base commit) and on pushes to the default branch (base: the commit before the push), with enough history fetched to read the base. The guard fetches the ledger ref from `origin`, so in a private repo its step needs read credentials (the job's token, given to that step only), since the checkout keeps none. The job reports nothing until a repo sets `id_ledger: true` in its focus file. The rendered CI stub currently triggers only on `push`, so the pull-request half may wait on the draft `copier-python/add-a-pull-request-ci-trigger-answer-for-repos-taking-fork-p`; the `ids` task follows the `tasks` task that `copier-python/ship-the-backlog-scaffolding-through-the-template` renders.

**Why an agent:** a template change with a clear spec shape once the skill's script exists.
<!-- SECTION:DESCRIPTION:END -->
