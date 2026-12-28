---
id: AD-554
title: >-
  Search for how people coordinate complex work, and which of those practices
  could help agents
status: To Do
assignee: []
created_date: '2026-12-25T05:33:42Z'
labels: []
milestone: m-5
dependencies: []
references:
  - docs/prior-art/2026-12-19-human-review-across-the-process.md
  - docs/prior-art/2026-12-23-following-loaded-instructions.md
  - docs/wiki/what-agents-follow.md
priority: medium
type: search
ordinal: 149000
performer: agent
agent_tier: strong
effort: L
priority_set_by: agent
sessions:
  - agent: claude-code
    id: 619befc2-5358-407d-90e6-101eef663a4d
    role: created
    date: '2026-12-25'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
People have tried many ways to let groups achieve what no one person could, and the developer expects some to help agents, which work differently but similarly enough. The notes here cover how people review agents work (docs/prior-art/2026-12-19-human-review-across-the-process.md) and what makes agents follow text (AD-400), not how people organise their own work. Run the prior-art-search skill, mainly its literature routes, organised by the failures seen here and not by discipline: a condition noticed but not acted on, information lost in a handoff, weak or non-independent checking, not stopping or escalating, dividing work badly, losing the shared picture, and lessons that do not carry over. Seed fields: aviation and surgical checklists, clinical handoff protocols, high-reliability organisations, mistake-proofing and stop-the-line in manufacturing, military intent and after-action review, and software team research. For each practice, ask what makes it work for people and whether that holds for agents: copies of one model share blind spots, a session starts fresh, and fatigue and status do not apply. Each is an idea to test here, not a proven fix.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 A prior-art note lists the practices by the failure they address, each with its evidence among people, failed replications included, tagged by what was read
- [ ] #2 For each practice it says what it depends on, whether that holds for agents, and any direct evidence with agents
- [ ] #3 It names the few worth testing first, each with a test this repo could run
- [ ] #4 docs/wiki/what-agents-follow.md links the result
<!-- AC:END -->
