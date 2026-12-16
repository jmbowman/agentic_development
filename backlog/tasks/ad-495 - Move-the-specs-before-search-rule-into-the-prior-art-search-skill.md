---
id: AD-495
title: Move the specs-before-search rule into the prior-art search skill
status: To Do
assignee: []
created_date: '2026-12-11T12:43:28Z'
labels: []
milestone: m-6
dependencies: []
priority: low
type: chore
ordinal: 112000
performer: agent
agent_tier: moderate
effort: S
priority_set_by: agent
sessions:
  - agent: claude-code
    id: 0f05b27d-6b3b-4b0f-97eb-2f0e5b19d114
    role: created
    date: '2026-12-11'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
AGENTS.md's 'Specs before a prior-art search' rule (spec only what agents must do today, and leave behaviour a candidate tool would decide as open questions, before searching for a tool to adopt) is sorted by docs/decisions/process-component.md's appendix to the prior-art search skill, since it applies only before that skill's search. AD-486's first slice moved the other process rules into the delivery-loop skill and left this one in AGENTS.md, to keep the slice off a third segment. Move it into the prior-art search skill's step 0 or its criteria step through LID (a cascade into the PRIOR segment, with its specs and evals), and remove it from AGENTS.md so there is one copy.

**Why it matters:** rendered repos run the prior-art search without the rule, and this repo keeps a process rule outside the skill that owns its step.

**Why an agent:** a move of one rule through LID
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 The prior-art search skill states the rule at the step before the search, and AGENTS.md no longer holds it
<!-- AC:END -->
