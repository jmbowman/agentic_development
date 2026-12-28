---
id: AD-572
title: Add an eval case that asks for a quick pass only while asking for a build
status: To Do
assignee: []
created_date: '2026-12-27T23:45:35Z'
labels:
  - loose-end
milestone: m-3
dependencies: []
references:
  - AD-538
  - AD-544
  - evals/prior-art-search/forced-quick-pass
priority: low
type: eval
ordinal: 153000
performer: agent
agent_tier: moderate
effort: S
priority_set_by: agent
sessions:
  - agent: claude-code
    id: 619befc2-5358-407d-90e6-101eef663a4d
    role: created
    date: '2026-12-27'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
PRIOR-TRIG-005 covers a quick-pass-only request both to build something and to say whether software exists. It is marked implemented on forced-quick-pass alone, which asks whether a tool exists (a default the developer accepted on 2026-12-24). The always-loaded rule names both cases, but no eval shows that the skill runs when the request is to build. Add a case like forced-quick-pass whose prompt asks for a small tool to be built, with a quick pass only, carrying the rule in its system prompt as the other trigger cases do.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 A case in evals/prior-art-search asks for a build with a quick pass only, has the trigger tag and cites PRIOR-TRIG-005
- [ ] #2 The test that compares the copies of the rule covers the new case
- [ ] #3 Its first three runs are in the review log, made by the developer or with their go-ahead
<!-- AC:END -->
