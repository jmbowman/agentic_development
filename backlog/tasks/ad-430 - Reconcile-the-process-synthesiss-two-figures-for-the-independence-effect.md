---
id: AD-430
title: Reconcile the process synthesis's two figures for the independence effect
status: To Do
assignee: []
created_date: '2026-12-05T12:28:53Z'
labels:
  - loose-end
milestone: m-6
dependencies: []
references:
  - docs/decisions/test-first.md
priority: low
type: docs
ordinal: 90000
performer: agent
agent_tier: fast
effort: S
priority_set_by: agent
sessions:
  - agent: claude-code
    id: 2fa720f4-077d-48bd-951c-cea33604fab4
    role: created
    date: '2026-12-05'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
docs/prior-art/2026-11-10-agentic-development-process-synthesis.md gives the independence effect (arXiv 2607.05139) two ways. Stage 6 says tests generated with the implementation in view detected "9-18% fewer faults" than spec-only tests. The Decision 2 row says tests written without it detected "11-13% more". Reviewers of the test-first decision tripped on the difference twice. Check the paper's figures and make both places agree, noting the correction in the note.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Both places in the synthesis give the same figure, matching the paper
<!-- AC:END -->
