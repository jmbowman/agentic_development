---
id: AD-54
title: Name a fallback draft file when sessions collide on commit-message.md
status: Done
assignee: []
created_date: '2026-11-16'
updated_date: '2026-12-17T16:41:34Z'
labels:
  - issue
milestone: m-3
dependencies:
  - AD-486
references:
  - https://github.com/jmbowman/agentic_development/issues/159
  - CLAUDE.md
priority: medium
type: docs
performer: agent
agent_tier: fast
effort: S
priority_set_by: agent
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Issue #159 and its #98 comment: a second session could not write its draft because the shared root commit-message.md belonged to another uncommitted change, twice. CLAUDE.md's working rules already say to re-read before writing and not replace an uncommitted draft, but name no fallback. Add a rule such as a gitignored commit-message-<topic>.md, make sure .gitignore covers it, and tell the developer to commit it with git commit -F. Done means CLAUDE.md and .gitignore updated.

**Why it matters:** Parallel sessions stop blocking on each other's drafts.

**Why an agent:** small edit to working rules
<!-- SECTION:DESCRIPTION:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
AD-486's delivery-loop leaf settles the collision this task proposes a second-file fallback for: DLV-LOOP-CORE-003 has the session leave another piece of work's uncommitted draft in commit-message.md and give its own message at its final stop instead (decision log row 14, presented at AD-486's intent checkpoint and not overturned). Close this task with AD-486.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Closed with AD-486, as its notes record: the delivery-loop core's commit rule (DLV-LOOP-CORE-003, skills/delivery-loop/rules/commits.md) settles the collision. When commit-message.md holds another piece of work's uncommitted draft, the session leaves it in place and gives its own message at the slice's final stop, so no fallback file is needed.
<!-- SECTION:FINAL_SUMMARY:END -->
