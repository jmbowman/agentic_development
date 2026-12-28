---
id: AD-556
title: >-
  Use the lidc spec queries in review briefs, and drop the copied citations they
  make unneeded
status: To Do
assignee: []
created_date: '2026-12-25T06:17:38Z'
labels: []
milestone: m-6
dependencies: []
references:
  - skills/delivery-loop/references/briefs.md
  - evals/README.md
  - docs/tool-feedback/lid-tooling.md
  - AD-169
  - AD-170
priority: high
type: chore
ordinal: 151000
performer: agent
agent_tier: moderate
effort: M
priority_set_by: agent
sessions:
  - agent: claude-code
    id: 619befc2-5358-407d-90e6-101eef663a4d
    role: created
    date: '2026-12-25'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Renovate keeps lidc current, but the way work is done here still dates from 0.3.0. (1) Agents grep for specs or read whole specs files. The 16 PRIOR-RPT specs are 7,995 characters from lidc specs --prefix PRIOR-RPT --json, against 167,683 for the specs file; the default listing cuts the text short, so a reader needs --json. lidc refs lists what cites a spec, and lidc impact lists the specs that changed files cite. The spec-ID bullet in the briefs reference of delivery-loop still says to grep; the skill ships to repos that may not have lidc, so grep stays as the fallback. (2) Since 0.4.0 lidc counts the citations in evals/**/case.yaml as tests. tests/test_prior_art_skill.py still copies every eval-checked spec into a 58-line comment block for lidc, and without it lidc finds no spec uncovered (tried on a scratch copy, 2026-12-25). The block in tests/test_session_wrap_up_skill.py also covers specs checked by the manual script, and removing it leaves 66 uncovered, so only its eval part can go. evals/README.md and the design of each skill describe the workaround.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 The briefs reference tells a reader to use the lidc queries where the repo has lidc, and grep otherwise
- [ ] #2 The working rules here name the queries, so that agents look up specs instead of reading a whole specs file
- [ ] #3 No eval citation is copied into a pytest file only for lidc, coverage still passes, and the docs no longer describe the workaround
<!-- AC:END -->
