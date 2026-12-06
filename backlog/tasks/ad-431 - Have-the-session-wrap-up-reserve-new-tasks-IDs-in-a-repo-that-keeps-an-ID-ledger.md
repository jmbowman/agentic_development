---
id: AD-431
title: >-
  Have the session wrap-up reserve new tasks' IDs in a repo that keeps an ID
  ledger
status: To Do
assignee: []
created_date: '2026-12-06T00:40:06Z'
labels: []
milestone: m-4
dependencies:
  - AD-421
priority: low
type: feature
ordinal: 87000
performer: agent
agent_tier: moderate
effort: S
priority_set_by: agent
sessions:
  - agent: claude-code
    id: f08d104a-880d-4bae-a43f-629c98f2b352
    role: created
    date: '2026-12-06'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
In a repo whose focus file sets id_ledger: true, each new top-level task must get its ID from ids reserve (task-tracker LLD, docs/intent/task-tracker/task-tracker-design.md, Task IDs; TASK-SKILL-047). The session wrap-up creates tasks through its own steps (skills/session-wrap-up/references/tasks.md, "To apply" step 1: backlog task create, then a --dep pairing with the developer's task), never runs ids reserve, and says its rules win over the task-tracker skill's; so in an opted-in repo every wrap-up leaves IDs the CI guard reports, and the immediate --dep citation makes reserve leave the task unrenamed (TASK-ID-025). Run ids reserve after each create and before the --dep pairing, carry the step into the issue body of WRAP-GATE-049, and reopen WRAP-TASK-017 and WRAP-TASK-018 as the change needs. Found in the AD-327 design review (wave 7).
<!-- SECTION:DESCRIPTION:END -->
