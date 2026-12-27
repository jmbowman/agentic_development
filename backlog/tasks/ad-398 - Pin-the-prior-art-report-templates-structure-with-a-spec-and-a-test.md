---
id: AD-398
title: Pin the prior-art report template's structure with a spec and a test
status: To Do
assignee: []
created_date: '2026-12-02T00:18:11Z'
updated_date: '2026-12-27T05:41:36Z'
labels: []
milestone: m-3
dependencies:
  - AD-66
references:
  - AD-78
  - PRIOR-PKG-006
  - skills/prior-art-search/references/report-template.md
  - tests/test_prior_art_skill.py
priority: low
type: chore
ordinal: 73000
performer: agent
agent_tier: fast
effort: S
priority_set_by: agent
sessions:
  - agent: claude-code
    id: e201c047-04e0-4296-a1c0-00c6cc32e127
    role: created
    date: '2026-12-01'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
skills/prior-art-search/references/report-template.md (added in the AD-78 session) carries the quick-pass report rules in literal tables. No PKG spec covers it, PRIOR-PKG-006 and its parametrized test (tests/test_prior_art_skill.py) list only sources.md, verification.md and note-template.md, and nothing checks that its papers table keeps the note template's papers columns with Approach added first, which SKILL.md requires. A column change to one template could silently diverge from the other, and would show only in costly, noisy eval runs. Found in the report-template review (wave 1) and deferred: it needs a spec change, which goes through the developer's EARS review.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 A spec names report-template.md's required sections and ties its papers columns to the note template's, with Approach first
- [ ] #2 PRIOR-PKG-006 and its test cover report-template.md
- [ ] #3 A structure test fails when the two templates' papers columns diverge
<!-- AC:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
2026-12-27 (AD-90): waits on AD-66, which removes references/report-template.md and renders the report from record types. Once it has, propose closing this task, or rewrite it for what is still worth pinning: note-template.md stays until AD-567.
<!-- SECTION:NOTES:END -->
