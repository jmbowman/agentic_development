---
id: AD-468
title: >-
  Make session wrap-up read shipped rule files and route lessons about them to
  their skill
status: To Do
assignee: []
created_date: '2026-12-09T00:49:20Z'
updated_date: '2026-12-10T13:12:45Z'
labels: []
milestone: m-4
dependencies:
  - AD-372
  - AD-486
parent_task_id: AD-517
priority: medium
type: feature
ordinal: 99000
performer: agent
agent_tier: strong
effort: M
priority_set_by: agent
sessions:
  - agent: claude-code
    id: dfb581c3-1843-4db2-b6c7-5dd23ea12588
    role: created
    date: '2026-12-09'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
If AD-372 rules as docs/decisions/process-component.md recommends, the process core reaches each repo as rule files under .claude/rules/, linked from the process skill. Session wrap-up reads only the repo's AGENTS.md or CLAUDE.md, nested ones and a user-level file (skills/session-wrap-up/SKILL.md step 0), maps project instructions to AGENTS.md (references/routing.md), and compares a lesson only with rules in the file it is bound for. So a lesson that tightens or reverses a shipped rule would become a new AGENTS.md line beside it, a second and conflicting copy. Found in the AD-372 decision doc's review (wave 2, S7, deferred).
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Wrap-up reads the rule files under .claude/rules/ alongside the instruction files it reads today
- [ ] #2 A lesson about a shipped rule or step is routed to the skill that owns it: in the skills package repo its step reference, in a consumer an outbox draft to the skills package
- [ ] #3 A lesson that reverses a shipped rule for one repo is proposed as that repo's override (an exclusion in its settings plus its own form of the rule), not as a contradicting instruction-file line
<!-- AC:END -->
