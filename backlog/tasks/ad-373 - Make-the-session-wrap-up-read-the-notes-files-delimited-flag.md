---
id: AD-373
title: Make the session wrap-up read the notes files' delimited flag
status: To Do
assignee: []
created_date: '2026-11-28T13:22:28Z'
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
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The subagent notes hooks now save only the part of a reply between `<notes>` tags, and save a reply without tags whole with `delimited: false` in the front matter, since it may hold a resent report (NOTES-CAP-007, NOTES-CAP-008, from AD-358). The session wrap-up still reads every notes file the same way, so a flagged file's report findings can still pass as process notes, and files written before the flag existed have no `delimited` key. The wrap-up's rules for reading notes files (skills/session-wrap-up/SKILL.md, Subagent notes) belong to the session-wrap-up segment, so AD-358 left them alone. `delimited: false` also marks a bare untagged reply such as `None.`, which the wrap-up should read as no notes.

**Why it matters:** the flag only helps if its reader acts on it.

**Why an agent:** a skill-text change through LID, with an eval case.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 A notes file with `delimited: false` is not read as notes alone: the wrap-up takes only process-note items from it, or names it as unsorted, as its design decides
- [ ] #2 A notes file with no `delimited` key is handled as the design decides, and an eval case covers it
<!-- AC:END -->
