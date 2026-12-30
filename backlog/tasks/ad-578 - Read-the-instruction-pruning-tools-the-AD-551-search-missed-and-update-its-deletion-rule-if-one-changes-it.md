---
id: AD-578
title: >-
  Read the instruction-pruning tools the AD-551 search missed, and update its
  deletion rule if one changes it
status: To Do
assignee: []
created_date: '2026-12-30T00:22:23Z'
labels:
  - loose-end
milestone: m-5
dependencies: []
references:
  - AD-551
  - AD-552
  - docs/prior-art/2026-12-25-skill-authoring-methods.md
priority: medium
type: search
ordinal: 157000
performer: agent
agent_tier: moderate
effort: S
priority_set_by: agent
sessions:
  - agent: claude-code
    id: 45004644-dea7-446b-aef6-ab7f3231680d
    role: created
    date: '2026-12-29'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Round 5 of the AD-551 search (docs/prior-art/2026-12-25-skill-authoring-methods.md, Snowball rounds) sent its GitHub queries as exact phrases by mistake, so it missed six tools that a correct query listed on 2026-12-29: Jacks-stack976/SprigAgent, shouvikkkk/prompt-prune, manuelpaulo/skill-chunk-audit, georgianastasov/prunely, RusticStack/skills and RainYutian-5/agent-rules-maintenance. Only their one-line descriptions have been read. Two bear directly on part 7 of the parts table, when a rule can go: SprigAgent says it proves each cut safe against tests before it is approved, and skill-chunk-audit rates each chunk of a skill as harmful, neutral or worth keeping. AD-552 builds on that table. It can start without this task, but its deletion rule should not be settled before it.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Each of the six tools has a row in the candidates table and the matrix of the note, with its license read from its file, or a line saying why it does not belong
- [ ] #2 Part 7 of the parts table says whether any of them changes the deletion rule, and the snowball section no longer lists them as unread
<!-- AC:END -->
