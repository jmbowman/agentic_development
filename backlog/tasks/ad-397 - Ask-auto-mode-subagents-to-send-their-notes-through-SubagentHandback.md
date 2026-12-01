---
id: AD-397
title: Ask auto-mode subagents to send their notes through SubagentHandback
status: To Do
assignee: []
created_date: '2026-12-01T04:31:46Z'
labels:
  - loose-end
milestone: m-4
dependencies: []
references:
  - AD-389
  - AD-358
priority: low
type: feature
ordinal: 72000
performer: agent
agent_tier: moderate
effort: S
priority_set_by: agent
sessions:
  - agent: claude-code
    id: 4893bfe0-4058-40e5-8565-5a2bc470255e
    role: created
    date: '2026-11-30'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
In auto mode, a resumed subagent that answers the notes question in plain text gets Claude Code's hand-back reminder, which asks for "<your full report>"; in one session 55 of 59 answered in plain text and got it, and 3 of those resent their report. The 4 that answered through SubagentHandback got no reminder (docs/tool-feedback/claude-code.md entry 6, AD-389). The fixed question could ask a subagent that has the SubagentHandback tool to send its notes through it, so the reminder never fires, without waiting for an upstream fix. This changes the subagent-notes design (the question text, NOTES specs), so it walks the arrow from the LLD.

**Why it matters:** each resend costs a turn of output and puts the report in front of the notes reader again; the notes block keeps the file clean but not the cost.

**Why an agent:** a spec and question-text change with tests, then a live check.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 A resumed subagent in auto mode that answers the notes question gets no hand-back reminder, shown by a live run
<!-- AC:END -->
