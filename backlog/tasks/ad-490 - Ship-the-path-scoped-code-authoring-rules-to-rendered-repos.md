---
id: AD-490
title: Ship the path-scoped code-authoring rules to rendered repos
status: To Do
assignee: []
created_date: '2026-12-10T13:12:00Z'
labels: []
milestone: m-6
dependencies:
  - AD-173
  - AD-486
priority: low
type: feature
ordinal: 111000
references:
  - docs/decisions/process-component.md
performer: agent
agent_tier: moderate
effort: M
priority_set_by: agent
sessions:
  - agent: claude-code
    id: 55762320-b9ff-4b7d-9688-1e4c795eda1a
    role: created
    date: '2026-12-10'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
AD-173 writes path-scoped rule files for code authoring in this repo. HLD tenet 9 now names rule files that a template ships at a pinned version, and that AGENTS.md points to, as a home for committed instructions (docs/decisions/process-component.md, Question 4). Each template-shipped rule set chooses its own packaging. Choose how AD-173's rule files reach rendered repos; where that builds on the `delivery-loop` skill's route (rule files inside the owning skill, reached through a directory link under .claude/rules/), follow what the first slice establishes, and draft the template change as a copier-python outbox draft.

**Why it matters:** split out of AD-173 so the in-repo rule files need not wait on the process skill.

**Why an agent:** packaging and a template draft once the route exists
<!-- SECTION:DESCRIPTION:END -->
