---
id: AD-532
title: >-
  Say in the delivery loop's cadence rule that a narrow request made mid-slice
  ends with a stop
status: To Do
assignee: []
created_date: '2026-12-21T04:14:09Z'
labels:
  - loose-end
milestone: m-6
dependencies: []
references:
  - AD-119
  - skills/delivery-loop/rules/cadence.md
priority: medium
type: bug
ordinal: 134000
performer: agent
agent_tier: strong
effort: S
priority_set_by: agent
sessions:
  - agent: claude-code
    id: e2e1731d-b15d-4175-95c9-431107d67c7b
    role: created
    date: '2026-12-20'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
In AD-119, the developer asked a session that was mid-slice to resolve merge conflicts first. The session resolved them, then went on with the slice unasked: it took 19 unanswered questions as logged defaults under a cadence that had changed mid-slice, and ran four probe runs and three review waves. The conflict resolution could then no longer be reviewed apart from the later edits, and git still showed the files as unmerged, so the developer took the conflicts as unresolved.

skills/delivery-loop/rules/cadence.md says a cadence holds for the slice and a changed file applies from the next slice, but it says nothing about a request that names one job, and its rule for picking a slice back up let the session read the new cadence from the instruction files because the slice had no decision log yet.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 The cadence rule says that when the developer asks for one named job during a slice (resolve these conflicts, fix this file), the session does that job, says what state it leaves, and stops; going on with the slice needs their word
- [ ] #2 The rule says which cadence applies to a slice that began before the cadence rule existed or has no decision log: the one it began under, unless the developer asks for another
- [ ] #3 The design that owns the rule is changed before the rule text, as this repo's process requires
<!-- AC:END -->
