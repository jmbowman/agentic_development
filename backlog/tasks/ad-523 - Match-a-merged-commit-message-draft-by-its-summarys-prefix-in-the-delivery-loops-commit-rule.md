---
id: AD-523
title: >-
  Count a squash-merged commit-message draft as committed in the
  delivery-loop's commit rule
status: To Do
assignee: []
created_date: '2026-12-17T18:10:50Z'
labels: []
milestone: m-6
dependencies: []
references:
  - AD-517
priority: low
type: feature
performer: agent
agent_tier: fast
effort: S
priority_set_by: agent
sessions:
  - agent: claude-code
    id: 5a6c76fb-67d9-4bbc-9d4c-356cb4b22148
    role: created
    date: '2026-12-17'
ordinal: 129000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
skills/delivery-loop/rules/commits.md treats a commit-message.md draft as another piece of work's when its summary line isn't in git log. Squash merges in this repo add a pull-request suffix such as (#489) to the subject, so a draft whose work was merged never matches exactly and is left in place as if uncommitted. The session wrap-up's equivalent rule (WRAP-COMMIT-003, session-wrap-up specs) counts a draft as committed when a commit subject is its summary line, alone or followed by a pull-request suffix such as (#123); a bare prefix match would let a short summary match an unrelated commit. Found in AD-517's edge audit (tmp/review-waves/session-wrap-up/edge-audit.md, E7; decision log row 11).

Change the delivery-loop leaf (docs/intent/delivery-process/delivery-loop/) and rules/commits.md the same way.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 rules/commits.md counts a draft as committed when a commit subject in the current branch's git log is its summary line, alone or followed by a pull-request suffix such as (#123)
- [ ] #2 The delivery-loop LLD and specs state it
<!-- AC:END -->
