---
id: AD-511
title: Add the gh language-qualifier tactic to the prior-art sources reference
status: To Do
assignee: []
created_date: '2026-12-17T03:37:52Z'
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
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
During AD-251's quick-pass prior-art search, two subagents found that in gh search repos an inline language: qualifier beside topic: has no effect: the output matched the unfiltered run exactly. The --language flag does filter. The GitHub repository search and GitHub topics rows of skills/prior-art-search/references/sources.md don't say so, so a search that means to narrow by language silently doesn't. Adding the tactic changes the prior-art-search segment's skill text, so walk its LID arrow (check the PRIOR specs that cover the routes table).
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 The GitHub routes' tactics in skills/prior-art-search/references/sources.md say to filter by language with --language, not an inline language: qualifier
- [ ] #2 mise run check passes
<!-- AC:END -->
