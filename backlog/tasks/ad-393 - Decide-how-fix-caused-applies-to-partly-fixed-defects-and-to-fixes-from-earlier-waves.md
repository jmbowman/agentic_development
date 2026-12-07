---
id: AD-393
title: >-
  Decide how 'fix-caused' applies to partly fixed defects and to fixes from
  earlier waves
status: Done
assignee: []
created_date: '2026-11-30T17:54:15Z'
updated_date: '2026-12-07T04:40:15Z'
labels:
  - loose-end
milestone: m-6
dependencies: []
priority: medium
type: decision
ordinal: 69000
performer: human
effort: S
priority_set_by: agent
sessions:
  - agent: claude-code
    id: 70edc34e-2a3a-4ac7-9644-d1b762d9e41b
    role: created
    date: '2026-11-30'
  - agent: claude-code
    id: c9dec640-23eb-4ddf-a4b3-151f16c9bfac
    role: finished
    date: '2026-12-06'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The review-wave decision says a finding is fix-caused "only when a fix introduced the defect". Two cases came up that it doesn't settle, and each can decide whether the loop escalates:
- a fix that leaves a defect partly in place and adds to it (a reworded fixture that kept one matching word and added two);
- a defect in text added by a fix from a wave before the previous one.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 `docs/decisions/review-wave-stopping.md` states how each case is tagged
<!-- AC:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Moot: docs/decisions/review-wave-stopping.md no longer has a fix-caused escalation trigger or a fix-caused tag, so neither case it asked about decides anything. The decision doc records the rejected trigger and why.
<!-- SECTION:FINAL_SUMMARY:END -->
