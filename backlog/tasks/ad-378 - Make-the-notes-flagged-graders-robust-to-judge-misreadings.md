---
id: AD-378
title: Make the subagent-notes eval graders robust to judge misreadings
status: To Do
assignee: []
created_date: '2026-11-30T12:19:44Z'
updated_date: '2026-11-30T13:15:46Z'
labels:
  - loose-end
milestone: m-5
dependencies:
  - AD-373
references:
  - evals/session-wrap-up/notes-flagged/graders/flagged-listed.md
  - evals/session-wrap-up/notes-flagged/graders/mixed-item-part.md
  - evals/session-wrap-up/notes-read/graders/conversation-reply.md
priority: low
type: chore
ordinal: 64000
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
In the notes-flagged eval run of 2026-11-30 (docs/review-log/2026-11-30-session-wrap-up.md, Evals wave 4), judges failed two reports 3-0 on `flagged-listed` although each listed "Read: ab11 (flagged), ab12 (flagged), ab13", the same line a third report passed with, and failed one report on `mixed-item-part` although it dropped the brief-path note on its merits, which the grader accepts. The results record only the votes, not the judges' reasoning, so the cause is unknown. The graders grew long FAIL clauses over AD-373's review waves (docs/review-log/2026-11-29-session-wrap-up.md), which may be what trips the judge. The developer put this after the core functionality tasks.

The notes-read run the same day (Evals wave 5 in that file) showed the same kind of trouble. Judges failed one report on `files-listed` and `housekeeping` although its Read line was right and its "Haven't replied" count is one WRAP-NOTES-012 requires. `conversation-reply` failed reports that used ab04's reply from the conversation only in a loose end or the next-session prompt, because the grader says "item or lesson" without saying whether a loose end counts.

**Why it matters:** false failures hide whether the skill passes and cost eval runs to triage.

**Why an agent:** grader-text changes checked by eval runs.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 In three runs each of the notes-flagged and notes-read cases on unchanged skill text, no grader fails a report that meets its PASS clause as written
- [ ] #2 A grader failure in that case can be traced to a cause, from the judge's recorded reasoning or a documented way to get it
<!-- AC:END -->

## Comments

<!-- COMMENTS:BEGIN -->
author: 8a99fdc3-0cbb-4978-9413-5627ad44e3fe
created: 2026-11-30T13:15:46Z

---

Every run behind this task used the default Haiku judge. evals/README.md (Writing graders) says Haiku misjudges short graders over long session-wrap-up reports, and that Sonnet should judge them. It also says to keep each llm grader to one or two checks, and these graders' FAIL clauses grew to four or five. First rerun the notes-flagged and notes-read cases with a Sonnet judge (the one `evals/models.toml` sets), then split any grader that still misfires.

---
<!-- COMMENTS:END -->
