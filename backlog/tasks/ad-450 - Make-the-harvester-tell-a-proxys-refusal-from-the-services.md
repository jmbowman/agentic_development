---
id: AD-450
title: Make the harvester tell a proxy's refusal from the service's
status: To Do
assignee: []
created_date: '2026-12-07T03:13:42Z'
labels: []
milestone: m-3
dependencies: []
priority: medium
type: feature
ordinal: 95000
references:
  - docs/intent/prior-art-search/prior-art-search-design.md
  - PRIOR-RLY-024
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
The prior-art skill's relayed routes (LLD Relayed routes; PRIOR-RLY-001, PRIOR-RLY-024) treat a refusal from a proxy or sandbox between the agent and a service as a network diagnosis, so the route can be relayed. The harvester's own outcome rules (LLD Harvester > What counts as what; Services that fail) still classify a 401 or any other 403 as an authentication failure, and record a keyed service's key as rejected on it. Where outside hosts are blocked by a proxy that answers 403, a harvester route then ends 'authentication' (or 'key rejected') instead of out of reach, is never relayed, and blocks build. Found by the edge-case probe (run 2) of the relayed-routes slice.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 A harvester request refused by a proxy or sandbox, not the service, ends with a network outcome, and never marks a key rejected
- [ ] #2 The LLD's Harvester section and its PRIOR-SCR specs say how the harvester tells the two apart
<!-- AC:END -->
