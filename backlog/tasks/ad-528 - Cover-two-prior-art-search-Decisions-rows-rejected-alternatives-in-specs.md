---
id: AD-528
title: Cover two prior-art-search Decisions rows' rejected alternatives in specs
status: To Do
assignee: []
created_date: '2026-12-19T05:08:16Z'
labels:
  - loose-end
milestone: m-3
dependencies: []
references:
  - docs/intent/prior-art-search/prior-art-search-design.md
  - docs/intent/prior-art-search/prior-art-search-specs.md
priority: low
type: chore
ordinal: 134000
performer: agent
agent_tier: moderate
effort: S
priority_set_by: agent
sessions:
  - agent: claude-code
    id: 139287da-95d5-44f7-995d-1d29b28c6d8c
    role: created
    date: '2026-12-19'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Decision-coverage run 12 on the prior-art-search LLD (AD-99 slice, 2026-12-19; report in the AD-99 worktree's tmp/review-waves/prior-art-search/probes/decision-coverage-12.md) found two older rows uncovered. Row 'Search record': no spec says a route whose trigger doesn't match the need stays unselected, so skill text that searched every route every time (the rejected alternative) would pass every spec (PRIOR-SRCH-007 says 'every route whose trigger matches', not 'only those'). Row 'Gaps in the search': no spec says an adopt, build on or blend verdict stands while a triggered route is unavailable or the round cap was reached; PRIOR-RPT-002/003 constrain only build and PRIOR-RPT-006 applies only when the verdict isn't inconclusive, so 'any gap makes every verdict inconclusive' (rejected) passes. Both predate AD-99 and bear on no spec it changed.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Each of the two rows' rejected alternatives fails some spec, or the row says why it needs none
- [ ] #2 mise run check passes
<!-- AC:END -->
