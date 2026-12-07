---
id: AD-457
title: Gather maturity data for prior-art finalists before ranking them
status: To Do
assignee: []
created_date: '2026-12-07T05:31:56Z'
labels:
  - loose-end
milestone: m-3
dependencies: []
references:
  - docs/prior-art/2026-12-06-external-tracker-blockers.md
priority: medium
type: feature
ordinal: 96000
performer: agent
agent_tier: moderate
effort: S
priority_set_by: agent
sessions:
  - agent: claude-code
    id: d6ba4099-5780-4c99-ab21-c552eb23e7fa
    role: created
    date: '2026-12-07'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The 2026-12-06 external-tracker-blockers note left P5 (maintained) and P6 (mature) mostly unverified, and ranked single-maintainer tools created in 2026 above long-established ones on design alone; the developer had to ask afterwards which candidates were mature. A cheap pass over each finalist and build-on candidate's forge metadata (creation date, contributors with three or more commits, release count, last push) would fill those columns and let maturity weigh in the ranking. Add it to skills/prior-art-search (the matrix step and note template) through a LID pass.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 The skill has the agent record creation date, regular contributors and releases for each finalist and build-on candidate, and the note template shows them in P5 and P6.
<!-- AC:END -->
