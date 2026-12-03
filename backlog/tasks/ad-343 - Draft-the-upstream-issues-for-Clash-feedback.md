---
id: AD-343
title: Draft the upstream issues for Clash feedback
status: To Do
assignee: []
created_date: '2026-11-22T00:16:00Z'
updated_date: '2026-12-03T04:52:41Z'
labels:
  - tool-feedback
  - upstream
  - loose-end
milestone: m-9
dependencies:
  - AD-335
references:
  - docs/tool-feedback/clash.md
  - docs/prior-art/2026-11-18-parallel-session-and-worktree-management.md
priority: low
type: upstream
ordinal: 34000
performer: agent
agent_tier: moderate
effort: S
priority_set_by: agent
sessions:
  - agent: claude-code
    id: d7b6ac42-ae0a-43d4-910b-471bd3b28ac7
    role: created
    date: '2026-11-21'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Draft issue text for clash-sh/clash covering every entry of docs/tool-feedback/clash.md, using the source lines already recorded there. This waits on the AD-335 trial, so the feedback is confirmed in local use first; drop or revise any entry the trial disproves. Done when the drafts are shown inline for approval.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Drafts for every remaining entry are shown inline for approval
<!-- AC:END -->

## Comments

<!-- COMMENTS:BEGIN -->
author: 06726228-3d74-4fa7-b088-b5dc2b60ff36
created: 2026-12-03T04:52:41Z

---

2026-12-02: this task waits on AD-335 so the feedback is confirmed in local use first, but Clash's hook was removed from the trial machine that day (docs/decisions/checkpoint-cadence.md), so no further local use accrues. The four entries in docs/tool-feedback/clash.md stand on what was seen up to then. Decide whether this task and AD-344 still wait on AD-335, wait on AD-401's verdict instead, or go ahead on the evidence already recorded.

---
<!-- COMMENTS:END -->
