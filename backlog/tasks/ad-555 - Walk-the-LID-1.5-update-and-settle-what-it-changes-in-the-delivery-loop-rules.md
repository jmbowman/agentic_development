---
id: AD-555
title: Walk the LID 1.5 update and settle what it changes in the delivery-loop rules
status: To Do
assignee: []
created_date: '2026-12-25T06:15:29Z'
labels: []
milestone: m-6
dependencies: []
references:
  - https://github.com/jmbowman/agentic_development/pull/517
  - https://github.com/jszmajda/lid/releases/tag/v1.5.0
  - skills/delivery-loop/rules/cadence.md
  - AD-66
priority: high
type: chore
ordinal: 150000
performer: agent
agent_tier: strong
effort: M
priority_set_by: agent
sessions:
  - agent: claude-code
    id: 619befc2-5358-407d-90e6-101eef663a4d
    role: created
    date: '2026-12-25'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Renovate PR #517 moves LID from v1.4.7 to v1.5.0. Its own-checks job fails until someone runs /update-lid on its branch, by design (docs/intent/repo-setup/repo-setup-design.md). Besides the mechanical walk, 1.5.0 changes how work here goes. A change now carries into the segments that rely on it without asking, and pauses only before a new decision for another segment, while the cadence rule of delivery-loop sends any cascade into another segment to the developer under every-phase, its default cadence. A change also completes only when all of the tests in the project pass. Design docs gain a Relies on section, whose entries cite the decision another node owns instead of restating it: that could shorten the specs, but the first sweep over the existing designs is real work and can go a segment at a time. LID issue 157 says the core skill grew from 36,441 bytes in 1.4.5 to 49,691 in 1.5.0. Do this before the trial in AD-66, so that LID does not change in the middle of a before-and-after comparison. lidc v0.5.0, the latest release, is already pinned here; its support for LID 1.5.0 is merged upstream and not yet released.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 The version walk is done on the branch of PR #517 and its checks pass
- [ ] #2 The cascade wording in the delivery-loop rules agrees with LID 1.5.0, or states where it differs and why
- [ ] #3 The Relies on sweep of the existing design docs has a plan by segment, with its tasks recorded
- [ ] #4 Anything lidc reports wrongly because of the new sections is recorded in docs/tool-feedback/lid-tooling.md
<!-- AC:END -->
