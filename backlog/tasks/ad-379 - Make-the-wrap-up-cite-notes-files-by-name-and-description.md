---
id: AD-379
title: Make the wrap-up cite notes files by name and description
status: To Do
assignee: []
created_date: '2026-11-30T12:55:35Z'
labels:
  - loose-end
milestone: m-4
dependencies:
  - AD-373
references:
  - skills/session-wrap-up/SKILL.md
  - docs/intent/session-wrap-up/session-wrap-up-specs.md
  - evals/session-wrap-up/notes-read/case.yaml
priority: low
type: bug
ordinal: 65000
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
In the notes-read eval run of 2026-11-30 (docs/review-log/2026-11-30-session-wrap-up.md, Evals wave 5), two of three with-skill reports cited subagent notes as "ab01 notes" or "the ab02 notes", without the notes file's name and the agent's description that WRAP-NOTES-008 requires, so `bullet-lesson` and `paragraph-lesson` failed. The previous notes-read run (2026-11-14) was one run on much older skill text, so it is not known whether the longer Subagent notes bullets AD-373 added made the slip more likely. A likely fix is to put the citation form where the item is written (the report template's `from:` field), as AD-373 did for the "(flagged)" mark. The developer put this after the core functionality tasks.

**Why it matters:** the citation is how the developer finds the note behind a proposed lesson.

**Why an agent:** a skill-text change checked by the notes-read eval.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 In three runs of the notes-read case, every item taken from a notes file cites the file's name and the agent's description
<!-- AC:END -->
