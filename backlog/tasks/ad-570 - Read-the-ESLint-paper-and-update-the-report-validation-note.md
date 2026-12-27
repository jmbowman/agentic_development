---
id: AD-570
title: Read the ESLint paper and update the report-validation note
status: To Do
assignee: []
created_date: '2026-12-27T22:08:44Z'
labels:
  - loose-end
milestone: m-3
dependencies:
  - AD-569
references:
  - AD-90
  - AD-566
  - docs/prior-art/2026-12-25-report-and-record-validation.md
  - skills/prior-art-search/references/papers.md
priority: low
type: chore
ordinal: 151000
performer: agent
agent_tier: moderate
effort: S
priority_set_by: agent
sessions:
  - agent: claude-code
    id: 581f3e60-1a92-497f-a76b-e9b092bab173
    role: created
    date: '2026-12-27'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Once the paper is supplied, read "An Empirical Analysis of ESLint Information Components" (doi:10.1109/APSEC66846.2025.00084) under the rules in references/papers.md: name the version read, look in the body for each number the note took from the abstract, and record every arm and baseline of the experiment. It bears on the wording of violations, which is rule 6 under "What the evidence asks of the design" in the note. The paper is never staged.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 The papers table and the "Worth retrieving manually" list of the note give the new read state, and its claim comes from the body of the paper
- [ ] #2 Where the paper bears on how a violation is worded, AD-566 or the design of the general tool says so
<!-- AC:END -->
