---
id: AD-451
title: Rule on the prior-art LLD gaps found outside the relayed-routes change
status: To Do
assignee: []
created_date: '2026-12-07T03:13:56Z'
updated_date: '2026-12-07T03:16:17Z'
labels: []
milestone: m-3
dependencies: []
references:
  - docs/intent/prior-art-search/prior-art-search-design.md
priority: low
type: chore
ordinal: 96000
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
The edge-case probe's second run on the prior-art-search LLD (2026-12-06, relayed-routes slice; report kept in that session's tmp/review-waves/prior-art-search/probes/edge-case-2.md) traced whole sections that the slice touched in one sentence, and found gaps in text the slice didn't change. Each needs a ruling (fix the LLD, an EARS line, or reject): (1) the agent's own read of a malformed or non-string settings file, which the harvester treats as a setup error (Access configuration); (2) a settings file that is already tracked, or a host that isn't a git repo, where adding the ignore line fixes nothing; (3) whether a yes to adding the ignore line makes the run read the file; (4) output of the agent's own keyed commands that echoes the value (error bodies, redirects to another host); (5) license evidence for a hosted service or closed-source tool, which has terms of service and no license file, yet may be built on; (6) where clones and registry archives go in a sandboxed shell that can write only inside the host repo (Verification > Source; relevant where the agent reaches only a forge); (7) the Report section's 'a quick pass, which saves no note' against 'saving a note is optional'; (8) which note sections a findings note leaves out; (9) what an unaudited report recommends and contains; (10) the claim that the agent and the harvester always agree on keyed access, when the harvester finds the settings file from its working directory and may run outside the host repo.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Each gap listed here, the eleventh in the notes included, has a ruling recorded, and the ones ruled for a fix are fixed in the LLD and specs
<!-- AC:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Also: (11) no spec states the 'only' in the Gaps in the search row: an unavailable route or a reached cap blocks only build and leaves any other verdict standing (decision-coverage run 3 of the relayed-routes slice). The relay's own case is in PRIOR-RLY-027.
<!-- SECTION:NOTES:END -->
