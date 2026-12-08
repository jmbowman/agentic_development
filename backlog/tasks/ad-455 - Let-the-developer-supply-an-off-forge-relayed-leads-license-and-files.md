---
id: AD-455
title: Let the developer supply an off-forge relayed lead's license and files
status: To Do
assignee: []
created_date: '2026-12-07T03:22:55Z'
labels: []
milestone: m-3
dependencies: []
priority: medium
type: feature
ordinal: 98000
references:
  - docs/intent/prior-art-search/prior-art-search-design.md
  - PRIOR-RLY-027
performer: agent
agent_tier: moderate
effort: M
priority_set_by: agent
sessions:
  - agent: claude-code
    id: 1a433699-d43c-4800-84e8-4156f690bdf6
    role: created
    date: '2026-12-06'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
In a relayed run, a serious candidate hosted where the agent can't reach (off the forge) can only be read through the relay, at snippet depth, so it blocks build (PRIOR-RLY-027) and can never be adopted. Where the agent works only in such an environment, most needs outside the forge end inconclusive. Like a supplied paper (PRIOR-LIT-008), the developer could fetch the lead's license file and the files a claim concerns into an ignored directory, for the agent to read at full depth, labelled as supplied by the developer. Found in wave 2 of the relayed-routes slice's review.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 The skill tells the developer which files to fetch for each off-forge lead, and reads supplied files at full depth, labelled as supplied
- [ ] #2 A lead whose supplied files settle its license and its hard criteria no longer blocks build
<!-- AC:END -->
