---
id: AD-553
title: Rebuild the prior-art-search quick pass with the skill-authoring method
status: To Do
assignee: []
created_date: '2026-12-25T05:33:40Z'
labels: []
milestone: m-3
dependencies:
  - AD-552
  - AD-172
  - AD-545
references:
  - docs/review-log/2026-12-23-prior-art-search.md
  - AD-66
  - AD-75
  - AD-549
priority: medium
type: feature
ordinal: 148000
performer: agent
agent_tier: strong
effort: L
priority_set_by: agent
sessions:
  - agent: claude-code
    id: 619befc2-5358-407d-90e6-101eef663a4d
    role: created
    date: '2026-12-25'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The quick pass is the hard case for the authoring method, and its baselines are recorded: none of its five eval cases passed on 2026-12-23 (docs/review-log/2026-12-23-prior-art-search.md, Evals 20 to 23). It has never been designed on its own: it is spread through a SKILL.md of 14,620 words written mainly for the full method. Rebuild it by the method instead of adding fixes, using what AD-545 measured and, where they are ready, the validator (AD-66) and the decision-flow search (AD-549). AD-172 comes first, so that the method is tried on a small new skill before this one. AD-75 holds an open question about what quick-pass-small-library should expect.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Each quick-pass requirement has a chosen mechanism, and those left as prose say why
- [ ] #2 The five quick-pass cases are run at least three times each and compared with the 2026-12-23 results
- [ ] #3 A quick pass loads fewer words of skill text than before, with both counts recorded
- [ ] #4 docs/wiki/what-agents-follow.md records which techniques held and which did not
<!-- AC:END -->
