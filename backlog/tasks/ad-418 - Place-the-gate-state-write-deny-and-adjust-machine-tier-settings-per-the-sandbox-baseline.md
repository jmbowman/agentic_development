---
id: AD-418
title: >-
  Place the gate-state write-deny and adjust machine-tier settings per the
  sandbox baseline
status: To Do
assignee: []
created_date: '2026-12-05T00:44:48Z'
labels: []
milestone: m-6
dependencies:
  - AD-160
references:
  - docs/decisions/settings-tiers.md
priority: medium
type: chore
ordinal: 87000
performer: human
effort: S
priority_set_by: agent
sessions:
  - agent: claude-code
    id: 2fa720f4-077d-48bd-951c-cea33604fab4
    role: created
    date: '2026-12-04'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The settings-tiers decision (docs/decisions/settings-tiers.md) puts the non-negotiable sandbox keys in managed settings, mirrored in user settings, each placed where the sandbox baseline's fixtures show it is honoured. AD-161 installs the keys that name no path before the baseline runs; the write-deny on gate state needs the path AD-160 chooses, and the placement of every key follows the tier record AD-160 writes. Add the gate-state write-deny at the tiers that record supports, move any key the record shows is not honoured where AD-161 put it, and keep the managed and user files in step.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 A session reports the sandbox active, and a deliberate write to the protected gate-state directory is refused through both the shell and the file tools
<!-- AC:END -->
