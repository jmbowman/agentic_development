---
id: AD-429
title: Let a task wait on a condition such as slices having run
status: To Do
assignee: []
created_date: '2026-12-05T12:28:49Z'
updated_date: '2026-12-09T00:31:56Z'
labels:
  - loose-end
milestone: m-1
dependencies: []
references:
  - AD-416
  - AD-221
  - AD-403
priority: low
type: feature
ordinal: 89000
performer: agent
agent_tier: moderate
effort: M
priority_set_by: agent
sessions:
  - agent: claude-code
    id: 2fa720f4-077d-48bd-951c-cea33604fab4
    role: created
    date: '2026-12-05'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Some tasks may start only once something has happened outside the backlog, such as several slices having run under new checks. `external_blockers` takes only an issue, a task or an outbox draft, so the task format can't express that. AD-416 and AD-221 depend on AD-186 as a stand-in, with a sentence saying so. AD-403 uses `defer_until`, a date guessed in advance. Without a better form, the ranking shows such tasks as ready too early. Design a way to record a condition that holds a task back until someone marks it met, through the task-tracker LLD.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 A task can name a condition that keeps it out of the ready list until the condition is marked met, and `tasks check` validates the form
<!-- AC:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
2026-12-08: external_blockers now also takes <scheme>:<ref> references to items in other trackers, answered by a back end each machine names or by an agent recording what it read through its own tools (AD-336; task-tracker LLD, Task files and Blocker lookup). Weigh them here too, with their limits: an answer expires after blocker_cache_hours, and answer records only what was read from a tracker.
<!-- SECTION:NOTES:END -->
