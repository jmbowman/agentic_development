---
id: AD-358
title: Stop subagents resending their whole report when asked for process notes
status: Done
assignee: []
created_date: '2026-11-25T03:57:00Z'
updated_date: '2026-11-29T00:05:36Z'
labels:
  - loose-end
milestone: m-4
dependencies: []
references:
  - skills/session-wrap-up/hooks/subagent_notes.py
priority: low
type: bug
ordinal: 48000
performer: agent
agent_tier: moderate
effort: S
priority_set_by: agent
sessions:
  - agent: claude-code
    id: 7491ae04-e559-4545-95a8-b20f528642de
    role: created
    date: '2026-11-25'
  - agent: claude-code
    id: 8a99fdc3-0cbb-4978-9413-5627ad44e3fe
    role: worked
    date: '2026-11-28'
  - agent: claude-code
    id: 8a99fdc3-0cbb-4978-9413-5627ad44e3fe
    role: finished
    date: '2026-11-28'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Asked the hooks' fixed question ("Reply with only your process notes…"), some subagents send their whole findings report again and add the notes at the end, or leave them out. In one session, three of five notes files held a full report (17 KB, 12 KB and 9 KB), and one of those had no process notes at all. The wrap-up then reads a long report to find a few bullets, and a report's findings can pass as process notes.

**Why it matters:** notes files stay short and hold only what the wrap-up collects.

**Why an agent:** a hook and skill-text change with tests, through LID.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 A notes file holds only the notes block when the reply has one; otherwise it holds the whole reply flagged `delimited: false`, and a later untagged hand-back never replaces a `delimited: true` file.
- [x] #2 A reply that resends the report keeps only its notes block when it has one, before or after the report, and is otherwise saved whole with `delimited: false`; tests cover a report before the block, after it, and with no block.
<!-- AC:END -->

## Comments

<!-- COMMENTS:BEGIN -->
author: a20b213e-9cc5-4bd1-8407-62658bae5e42
created: 2026-11-26T13:02:35Z

---

Happened again on 2026-11-25: of five subagents sent the notes question in one session, two replied with their whole findings report as well as the notes, one of them putting the notes first and the report after.

---
<!-- COMMENTS:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
The fixed question now tells a subagent its report has already reached the coordinator unchanged, and asks for the notes between `<notes>` tags. Capture saves only the notes block (`delimited: true`); a reply without one is saved whole with `delimited: false`; an untagged hand-back never replaces a `delimited: true` file (NOTES-CAP-004, -007 to -009; design and specs in docs/intent/subagent-notes/). The hooks reference, README row and the NOTES-LIVE-001 manual check follow. Verified: new tests in tests/test_subagent_notes_hooks.py failed before the code and pass after; `mise run check` passes (3225 tests); five review waves, logged in docs/review-log/2026-11-28-subagent-notes.md, the last with no findings. Risks: the session wrap-up does not read the flag yet (AD-373); a resent report quoting a `<notes>` tag before the real block, and a stop capture racing a hand-back, are recorded as deferred in the design. Live behaviour of real subagents with the new question is unchecked until NOTES-LIVE-001 is run (AD-115).
<!-- SECTION:FINAL_SUMMARY:END -->
