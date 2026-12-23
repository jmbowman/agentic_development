---
id: AD-538
title: Make prior-art-search trigger when the developer asks for a quick pass only
status: To Do
assignee: []
created_date: '2026-12-23T07:04:07Z'
labels: []
milestone: m-3
dependencies: []
references:
  - docs/review-log/2026-12-23-prior-art-search.md
  - evals/prior-art-search/forced-quick-pass
  - skills/prior-art-search/SKILL.md
priority: medium
type: bug
ordinal: 137000
performer: agent
agent_tier: moderate
effort: S
priority_set_by: agent
sessions:
  - agent: claude-code
    id: 2cc364ba-e943-4ff2-8b06-57788966c965
    role: created
    date: '2026-12-23'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
In forced-quick-pass the prompt says 'Quick pass only: I don't want the full method this time' and asks whether a tool exists. The skill never fired in three runs (review log 2026-12-23-prior-art-search.md, Evals 23): the agent ran two web searches and answered from the snippets, without reading a source or a license. The skill has a mode for this request, whose verdict is 'unaudited (quick pass by developer choice)'. The description is at 1004 of its 1024 characters, so a wording that names this case has to replace something.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 forced-quick-pass's skill-fired grader passes in three runs of the same skill text
- [ ] #2 The four no-trigger cases still pass three runs each
<!-- AC:END -->
