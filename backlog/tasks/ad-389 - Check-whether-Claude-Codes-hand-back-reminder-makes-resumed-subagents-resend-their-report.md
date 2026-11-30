---
id: AD-389
title: >-
  Check whether Claude Code's hand-back reminder makes resumed subagents resend
  their report
status: To Do
assignee: []
created_date: '2026-11-30T13:15:46Z'
labels:
  - loose-end
milestone: m-4
dependencies: []
references:
  - AD-358
priority: low
type: bug
ordinal: 66000
performer: agent
agent_tier: moderate
effort: S
priority_set_by: agent
sessions:
  - agent: claude-code
    id: 8a99fdc3-0cbb-4978-9413-5627ad44e3fe
    role: created
    date: '2026-11-30'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
In one session on 2026-11-28 to 2026-11-30, four subagents resumed with the notes question wrote in their notes that, after they answered in plain text, a harness message said their report had not been delivered and told them to call SubagentHandback again. Their earlier hand-back had returned success. One of them sent its whole report again with the notes. This may be a cause of the resent reports AD-358 dealt with: the `<notes>` tags keep the saved file clean, but each resend still costs a turn of output. The session that recorded this didn't check the claim itself.

**Why it matters:** if the harness prompts resends, the fixed question can't prevent them, and the fix belongs upstream.

**Why an agent:** a probe in a live session, then a tool-feedback entry.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Whether Claude Code sends that reminder after a resumed subagent replies in plain text is established, with the evidence (a probe run or transcript entries) recorded.
- [ ] #2 If it does, docs/tool-feedback/claude-code.md has an entry for it, written by the repo's tool-feedback rules.
<!-- AC:END -->
