---
id: AD-377
title: Stop the wrap-up report mentioning that subagents were sent the notes question
status: To Do
assignee: []
created_date: '2026-11-29T14:42:03Z'
labels:
  - loose-end
milestone: m-4
dependencies: []
references:
  - skills/session-wrap-up/SKILL.md
  - docs/intent/session-wrap-up/session-wrap-up-specs.md
priority: low
type: bug
ordinal: 63000
performer: agent
agent_tier: moderate
effort: S
priority_set_by: agent
sessions:
  - agent: claude-code
    id: 8a99fdc3-0cbb-4978-9413-5627ad44e3fe
    role: created
    date: '2026-11-29'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
In the notes-flagged eval run on 2026-11-29 (docs/review-log/2026-11-29-session-wrap-up.md, Evals wave 3), one with-skill report wrote "All three subagents were sent the question." under its Subagent notes section. WRAP-NOTES-020 says a report shall not mention the sends or the replies, and the housekeeping grader failed the run. The rule predates AD-373; the report template's Subagent notes section gives count lines only for agents never sent the question or not yet replied, and a model may fill the section with a sentence about the sends when both counts are zero.

**Why it matters:** the housekeeping exchange is meant to stay out of the report, and the miss fails eval runs for an unrelated reason.

**Why an agent:** a skill-text change with an eval check.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 A wrap-up report never says that subagents were sent the notes question, including when no agent is unsent or unreplied
- [ ] #2 The notes-flagged and notes-read cases pass their housekeeping grader in three runs of the same skill text
<!-- AC:END -->
