---
id: AD-503
title: Put type and description in the prior-art note template
status: To Do
assignee: []
created_date: '2026-12-15T04:44:22Z'
updated_date: '2026-12-15T07:05:59Z'
labels:
  - loose-end
milestone: m-8
dependencies:
  - AD-251
references:
  - docs/intent/knowledge-base/pages/pages-specs.md
priority: medium
type: chore
ordinal: 114000
performer: agent
agent_tier: moderate
effort: M
priority_set_by: agent
sessions:
  - agent: claude-code
    id: e0dd7666-ec60-4d8b-8f57-a1be7081cb09
    role: created
    date: '2026-12-14'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
KB-PAGE-011: each skill in the skills package that writes docs/ pages from a template carries a type set to the kind it writes and a description placeholder. The prior-art-search skill's note template is the one such template today; its notes are kind prior-art (docs/intent/knowledge-base/pages/pages-design.md). Check the other skills for page templates too.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 The prior-art-search skill's note template opens with frontmatter holding type: prior-art and a description placeholder
- [ ] #2 No other skill in skills/ writes docs/ pages from a template without both keys
- [ ] #3 A test in tests/ (test_prior_art_skill.py or a new one), run by mise run check, cites KB-PAGE-011 beside the new PRIOR spec and checks AC #2's condition over skills/
<!-- AC:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
This is a change to the prior-art-search segment, so walk its LID arrow: the note template is defined by docs/intent/prior-art-search/prior-art-search-design.md (the note section, around line 640) and constrained by PRIOR-PKG and PRIOR-SAVE specs that name references/note-template.md, and tests/test_prior_art_skill.py parses it. Update that LLD (the note's frontmatter, and what a host whose docs folder isn't an Open Knowledge Format bundle sees, since the skill is portable), add a PRIOR spec for the two keys, and update the template tests.
<!-- SECTION:NOTES:END -->
