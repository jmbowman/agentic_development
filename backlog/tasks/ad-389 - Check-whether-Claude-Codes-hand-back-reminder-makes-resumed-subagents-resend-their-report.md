---
id: AD-389
title: >-
  Check whether Claude Code's hand-back reminder makes resumed subagents resend
  their report
status: Done
assignee: []
created_date: '2026-11-30T13:15:46Z'
updated_date: '2026-12-01T04:39:45Z'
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
  - agent: claude-code
    id: 4893bfe0-4058-40e5-8565-5a2bc470255e
    role: finished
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
- [x] #1 Whether Claude Code sends that reminder after a resumed subagent replies in plain text is established, with the evidence (a probe run or transcript entries) recorded.
- [x] #2 If it does, docs/tool-feedback/claude-code.md has an entry for it, written by the repo's tool-feedback rules.
<!-- AC:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Evidence from session 8a99fdc3 transcripts (2.1.332): 55 of 59 resumed subagents got "[handback-send-enforce] Your report has not been delivered…" (isMeta, rowSource harness) 3-11 ms after a plain-text reply; the 4 that answered via SubagentHandback got none; 3 of the 55 resent their report (1 whole). 2.1.333 binary: reminder fires when requiresHandback and no hand-back in the current run, capped by handbackBounces. Related upstream: anthropics/claude-code#105304 (Monitor-wake case). Recorded as docs/tool-feedback/claude-code.md entry 6.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Established from transcripts and source that Claude Code (2.1.332) sends "[handback-send-enforce] Your report has not been delivered. Call SubagentHandback({message: <your full report>})" whenever a resumed subagent ends its run in plain text: 55 of 59 resumed subagents in the AD-358 session got it, the 4 that answered through SubagentHandback did not, and 3 of the 55 resent their report (1 whole). The 2.1.333 code gates it on requiresHandback and no hand-back in the current run, so the first run's delivered report does not count. Recorded as docs/tool-feedback/claude-code.md entry 6 (related upstream #105304, Monitor-wake case); AD-286/AD-287 comments add it to the drafting and filing work; AD-397 proposes asking auto-mode subagents to send notes through SubagentHandback. Verified by two review waves (docs/review-log/2026-11-30-tool-feedback.md) and mise run check. Risk: the reminder is right that a plain-text reply is undelivered, so the upstream ask is about its wording, not its firing.
<!-- SECTION:FINAL_SUMMARY:END -->
