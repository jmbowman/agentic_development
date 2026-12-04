---
id: AD-341
title: Draft the upstream issues for Orca feedback
status: To Do
assignee: []
created_date: '2026-11-22T00:16:00Z'
updated_date: '2026-12-04T02:13:12Z'
labels:
  - tool-feedback
  - upstream
  - loose-end
milestone: m-9
dependencies:
  - AD-335
references:
  - docs/tool-feedback/orca.md
  - docs/prior-art/2026-11-18-parallel-session-and-worktree-management.md
priority: low
type: upstream
ordinal: 32000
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
Draft issue text for stablyai/orca covering every entry of docs/tool-feedback/orca.md, using the source lines already recorded there. This waits on the AD-335 trial, so the feedback is confirmed in local use first; drop or revise any entry the trial disproves. Done when the drafts are shown inline for approval.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Drafts for every remaining entry are shown inline for approval
<!-- AC:END -->

## Comments

<!-- COMMENTS:BEGIN -->
author: 4ffcb5e0-fe9a-4a23-ba22-c7d80c0b4ffb
created: 2026-12-04T02:13:12Z

---

The GUI-force entry in docs/tool-feedback/orca.md cites lines at 3c19574, which drift at v1.4.269 (DeleteWorktreeDialog.tsx 384 -> 389, DeleteWorktreeDialogFooter.tsx 128 -> 126). Re-read each entry's lines at the release the issue cites.

---
<!-- COMMENTS:END -->
