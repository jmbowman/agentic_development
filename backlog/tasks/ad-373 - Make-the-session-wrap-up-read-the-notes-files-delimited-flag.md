---
id: AD-373
title: Make the session wrap-up read the notes files' delimited flag
status: Done
assignee: []
created_date: '2026-11-28T13:22:28Z'
updated_date: '2026-11-30T12:56:02Z'
labels:
  - loose-end
milestone: m-4
dependencies:
  - AD-358
references:
  - docs/intent/subagent-notes/subagent-notes-specs.md
  - skills/session-wrap-up/SKILL.md
priority: low
type: feature
ordinal: 60000
performer: agent
agent_tier: moderate
effort: S
priority_set_by: agent
sessions:
  - agent: claude-code
    id: 8a99fdc3-0cbb-4978-9413-5627ad44e3fe
    role: created
    date: '2026-11-28'
  - agent: claude-code
    id: 8a99fdc3-0cbb-4978-9413-5627ad44e3fe
    role: worked
    date: '2026-11-28'
  - agent: claude-code
    id: 8a99fdc3-0cbb-4978-9413-5627ad44e3fe
    role: finished
    date: '2026-11-30'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The subagent notes hooks now save only the part of a reply between `<notes>` tags, and save a reply without tags whole with `delimited: false` in the front matter, since it may hold a resent report (NOTES-CAP-007, NOTES-CAP-008, from AD-358). The session wrap-up still reads every notes file the same way, so a flagged file's report findings can still pass as process notes, and files written before the flag existed have no `delimited` key. The wrap-up's rules for reading notes files (skills/session-wrap-up/SKILL.md, Subagent notes) belong to the session-wrap-up segment, so AD-358 left them alone. `delimited: false` also marks a bare untagged reply such as `None.`, which the wrap-up should read as no notes.

**Why it matters:** the flag only helps if its reader acts on it.

**Why an agent:** a skill-text change through LID, with an eval case.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 A notes file with `delimited: false` is not read as notes alone: the wrap-up takes only process-note items from it, or names it as unsorted, as its design decides
- [x] #2 A notes file with no `delimited` key is handled as the design decides, and an eval case covers it
<!-- AC:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
The session wrap-up now treats a notes file whose front matter lacks the line `delimited: true` (it says `false`, or predates the flag) as flagged, since it may hold a resent report. From a flagged file it takes only items about how the subagent's own work went, whatever heading they sit under, and only the process part of a mixed item. It never names, lists or summarises (even by kind) what it leaves out, and never leaves a kept item unmentioned. The Read line marks flagged files "(flagged)". Arrow: session-wrap-up LLD (platform fact, Subagent notes paragraph, Decisions row) and specs WRAP-NOTES-006, -009, -021 to -026; skill text in skills/session-wrap-up/SKILL.md. New eval case evals/session-wrap-up/notes-flagged; older notes cases now seed `delimited: true`. Verified: `mise run check` passes; the last notes-flagged run (docs/review-log/2026-11-30-session-wrap-up.md, Evals 4) had all three reports following these specs, with failures traced to judge faults and the older send-mention miss (AD-377); the developer accepted it. Review: 15 waves with two escalations, logged in docs/review-log/2026-11-29-session-wrap-up.md. Risks and follow-ups: AD-377 (report mentions the sends), AD-378 (judge false fails on notes-flagged and notes-read graders), AD-379 (citations without file name and description in notes-read; whether the longer bullets play a part is unknown).
<!-- SECTION:FINAL_SUMMARY:END -->
