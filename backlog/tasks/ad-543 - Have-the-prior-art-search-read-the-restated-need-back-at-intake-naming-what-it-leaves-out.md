---
id: AD-543
title: >-
  Have the prior-art search read the restated need back at intake, naming what
  it leaves out
status: To Do
assignee: []
created_date: '2026-12-24T02:14:27Z'
labels:
  - loose-end
milestone: m-3
dependencies: []
references:
  - AD-101
  - AD-445
priority: low
type: feature
ordinal: 141000
performer: agent
agent_tier: moderate
effort: S
priority_set_by: agent
sessions:
  - agent: claude-code
    id: 508d2c98-c8ba-47b8-ace4-f22694e7f70f
    role: created
    date: '2026-12-23'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
When a search asks whether an approach is worth adopting, the need is the benefit, and delivery is a later question. AD-101's intake narrowed "best ways to leverage Rust code in agent skills" to how a compiled helper is delivered; every hard criterion followed from that, and the developer's actual question (are there good examples of Rust used well in skills, and does Rust beat Python for such code) surfaced only after 13 review waves, becoming AD-445. Step 1 of the prior-art-search skill (State the need) asks "goal or means?" per requirement but never reads the restated need back. Change it, through the prior-art-search LLD first, so that at intake the skill states the need as it will search it and names what that statement leaves out, before the criteria are set.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 The prior-art-search skill's intake states the restated need to the developer, with what it leaves out, before setting criteria; in a non-interactive run it records that statement in the report
- [ ] #2 The prior-art-search LLD and specs describe the step, and the skill text satisfies them
<!-- AC:END -->
