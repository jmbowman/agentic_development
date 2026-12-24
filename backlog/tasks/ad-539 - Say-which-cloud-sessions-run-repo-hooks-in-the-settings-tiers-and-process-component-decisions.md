---
id: AD-539
title: >-
  Say which cloud sessions run repo hooks in the settings-tiers and
  process-component decisions
status: To Do
assignee: []
created_date: '2026-12-23T07:48:44Z'
labels: []
milestone: m-6
dependencies: []
references:
  - docs/decisions/settings-tiers.md
  - docs/decisions/process-component.md
  - docs/prior-art/2026-12-14-prose-rule-enforcement.md
  - docs/prior-art/2026-12-14-prose-rule-inventory.md
priority: medium
type: docs
ordinal: 113000
performer: agent
agent_tier: moderate
effort: S
priority_set_by: agent
sessions:
  - agent: claude-code
    id: 287f2bdb-5703-44ca-bdb4-b7676be64e10
    role: created
    date: '2026-12-23'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
docs/decisions/settings-tiers.md (Cloud sessions, line 17, and its last Decision Element, line 64: "none of these files reach them") and docs/decisions/process-component.md (line 28: "Session types that run no hooks are cloud sessions") read as if no hooks run in cloud sessions. The AD-412 prior-art work (docs/prior-art/2026-12-14-prose-rule-enforcement.md, docs/prior-art/2026-12-14-prose-rule-inventory.md) read them as covering only the machine-tier files: a cloud session started on a single repo runs that repo's own .claude/settings.json hooks and permission rules (.claude/hooks/session-start.sh:10 relies on it), while project cloud threads and multi-repo sessions run none. That reading was taken as a fork in the AD-412 slice (decision-log row 11, tmp/review-waves/prose-rule-enforcement/decisions.md). Without the clarification, AD-215 may design every hook as unavailable in the cloud.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 settings-tiers.md says which files reach cloud sessions: the repo's own settings in a single-repo cloud session, none of the machine-tier files in any
- [ ] #2 process-component.md names the session types that run no hooks: project cloud threads and multi-repo sessions, and environments that forbid a repo's own hooks
<!-- AC:END -->
