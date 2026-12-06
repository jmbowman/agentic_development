---
id: AD-428
title: Decide where a consumer repo's ID-ledger guard runs
status: To Do
assignee: []
created_date: '2026-12-05T06:23:19Z'
labels: []
milestone: m-1
dependencies: []
priority: medium
type: decision
ordinal: 86000
performer: human
effort: S
priority_set_by: agent
sessions:
  - agent: claude-code
    id: f08d104a-880d-4bae-a43f-629c98f2b352
    role: created
    date: '2026-12-05'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The task-tracker LLD (docs/intent/task-tracker/task-tracker-design.md, Consumer wiring) and the copier-python outbox draft render-the-id-ledger-ids-task-and-ci-guard have the template render a CI job that runs `ids check`. That conflicts with the HLD (docs/high-level-design.md: CI stubs pass no inputs and only call the reusable workflow; stubs are rendered once; template files name no forge) and with the check-workflow LLD (docs/intent/check-workflow/check-workflow-design.md), so a template update would never reach existing consumers. Choose between a step in the reusable check.yml that runs `mise run ids -- check` when the repo defines an `ids` task (reading the pull request base or the push's before commit from the caller's event, with a token for private repos), and a template-rendered job recorded as an exception in a Decisions row and the HLD. Then cascade: the check-workflow LLD and specs (and the HLD if needed), the task-tracker LLD's Consumer wiring bullet, and the outbox draft. Found in the AD-327 design review (wave 5).
<!-- SECTION:DESCRIPTION:END -->
