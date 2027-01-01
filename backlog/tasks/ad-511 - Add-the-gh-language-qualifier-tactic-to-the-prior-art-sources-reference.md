---
id: AD-511
title: Add the gh language-qualifier tactic to the prior-art sources reference
status: Done
assignee: []
created_date: '2026-12-17T03:37:52Z'
updated_date: '2027-01-01T18:49:28Z'
labels:
  - loose-end
milestone: m-3
dependencies: []
priority: low
type: chore
ordinal: 119000
performer: agent
agent_tier: fast
effort: S
priority_set_by: agent
sessions:
  - agent: claude-code
    id: e0dd7666-ec60-4d8b-8f57-a1be7081cb09
    role: created
    date: '2026-12-16'
  - agent: claude-code
    id: ac64b383-1890-476b-ac16-8ce8f64bea31
    role: finished
    date: '2027-01-01'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
During AD-251's quick-pass prior-art search, two subagents found that in gh search repos an inline language: qualifier beside topic: has no effect: the output matched the unfiltered run exactly. The --language flag does filter. The GitHub repository search and GitHub topics rows of skills/prior-art-search/references/sources.md don't say so, so a search that means to narrow by language silently doesn't. Adding the tactic changes the prior-art-search segment's skill text, so walk its LID arrow (check the PRIOR specs that cover the routes table).
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 The GitHub search section of skills/prior-art-search/references/sources.md searches through gh api and says that an inline language: qualifier in q filters by language
- [x] #2 mise run check passes
<!-- AC:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
2027-01-01: the criterion asked for the --language flag of gh search. The GitHub routes now use gh api, where the inline qualifier works (topic:agent-skills language:rust gave 951 repositories against 76,006 for the topic alone).
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
The GitHub search section of sources.md searches through gh api, where an inline language: qualifier filters, and names it among the qualifiers.
<!-- SECTION:FINAL_SUMMARY:END -->
