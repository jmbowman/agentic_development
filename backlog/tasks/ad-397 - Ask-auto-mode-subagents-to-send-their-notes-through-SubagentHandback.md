---
id: AD-397
title: Ask auto-mode subagents to send their notes through SubagentHandback
status: To Do
assignee: []
created_date: '2026-12-01T04:31:46Z'
updated_date: '2026-12-02T11:20:58Z'
labels:
  - loose-end
milestone: m-4
dependencies:
  - AD-134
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
  - agent: claude-code
    id: a7d8c46c-9695-4332-8283-e8c02bc9c13b
    role: worked
    date: '2026-12-01'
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

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Fixed question now ends: "If you have a `SubagentHandback` tool, send this reply through it rather than as plain text." Specs NOTES-PKG-007 (done, pytest) and NOTES-LIVE-004 (manual, open until the live auto-mode run in evals/session-wrap-up/manual.md). Reminder-count jq checked against session 8a99fdc3: 55 with one reminder, 4 with none, matching AD-389.

Developer deferred the acceptance run (2026-12-02) until the manual evals are automated: NOTES-LIVE-004 is to run as an interactive scenario through AD-134. This session's 3 auto-mode subagents asked the new question all handed back with no reminder (weak evidence: one asked the old question also did).
<!-- SECTION:NOTES:END -->
