---
id: AD-472
title: >-
  Have tasks cite the spec IDs they carry in full so check can find uncited open
  specs
status: To Do
assignee: []
created_date: '2026-12-09T13:04:32Z'
updated_date: '2026-12-16T03:38:53Z'
labels:
  - loose-end
milestone: m-1
dependencies: []
references:
  - docs/tool-feedback/lid-tooling.md
priority: medium
type: feature
ordinal: 100000
performer: agent
agent_tier: strong
effort: L
priority_set_by: agent
sessions:
  - agent: claude-code
    id: 28c5b8f7-3f76-44ae-a330-56f12f652b5e
    role: created
    date: '2026-12-09'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Tasks cite specs as prose ranges ("PRIOR-SRC-017 to PRIOR-SRC-021"), slash forms (TASK-CMD-022/023) and section names, so the rule that an open or deferred spec needs a task citing its ID (AGENTS.md, Tasks) is checked only by reviewers reading task bodies, and review briefs must tell them to. A rough count on 2026-12-09 (dig 4 of the lid-tooling feedback work): of 483 open or deferred specs, 229 are cited by exact ID in a task that is not Done, 126 only through a range, and 128 by neither (an overcount: the script missed slash forms and section names). If each task listed the spec IDs it marks or carries out in full in one structured place, `mise run tasks -- check` could report uncited open specs and the brief rule could go. The check itself is AD-13; this task supplies the structured citations it would read, and AD-13's range parsing is the alternative if this format change isn't taken. This changes the task-tracker format, so it goes through that segment's LLD and specs; the open-spec list could come from lidc if enhancement (i) in docs/tool-feedback/lid-tooling.md lands, or from the task tool's own parse.

**Why it matters:** Turns a rule reviewers enforce by reading into one `check` enforces, and shortens every spec review brief.

**Why an agent:** a format change and a re-listing, walked through LID
<!-- SECTION:DESCRIPTION:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
AD-486 moved the rule that an open or deferred spec needs a task citing its ID from AGENTS.md's Tasks rule into the delivery-loop skill's core, skills/delivery-loop/rules/backlog.md.
<!-- SECTION:NOTES:END -->
