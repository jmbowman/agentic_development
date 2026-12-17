---
id: AD-403
title: Revisit the checkpoint cadence once the review log can judge it
status: To Do
assignee: []
created_date: '2026-12-03T03:10:48Z'
updated_date: '2026-12-11T13:01:16Z'
labels: []
milestone: m-6
dependencies:
  - AD-487
references:
  - docs/decisions/checkpoint-cadence.md
  - docs/review-log/README.md
priority: medium
type: decision
ordinal: 75000
performer: human
effort: S
defer_until: '2027-01-04'
priority_set_by: agent
sessions:
  - agent: claude-code
    id: 06726228-3d74-4fa7-b088-b5dc2b60ff36
    role: created
    date: '2026-12-02'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
docs/decisions/checkpoint-cadence.md replaces a developer stop at each LID phase with three checkpoints and logged defaults, on the developer's observation that the recommended answer was nearly always accepted. Each delivery checkpoint leaves a Checkpoint row in docs/review-log/ with the defaults taken, the defaults overturned and the stops outside the three checkpoints. Once about ten slices have such rows, read them and rule: keep the cadence, move a kind of default that is often overturned back to being asked, or drop a checkpoint. Also judge whether the prose rules held (sessions that stopped anyway, or skipped the decision log), which decides how soon a mechanical check is needed.

When reading the rows: a slice whose session ran with a stop at every phase, at the developer's request, still gets a Checkpoint row, showing no defaults and nothing to mark it, so identify or leave out such slices, and decide whether the row's Lenses cell should say so. An escalation's hold of a checkpoint is a checkpoint, not a stop outside them; the wave's own row records the escalation.

**Why it matters:** The cadence rests on an uncounted observation and on prose rules.

**Why the developer:** it governs how the developer reviews
<!-- SECTION:DESCRIPTION:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
From AD-372's ruling (docs/decisions/process-component.md, Question 2): judge the cadence from the multi-turn cadence scenarios (AD-487), which check that a session stops where its cadence says and nowhere else, as well as from the review log's Checkpoint rows, which now name the cadence each slice ran under. Once this task keeps the three-checkpoint cadence, copier-python's checkpoint_cadence question can take it as its default (outbox draft copier-python/carry-the-three-checkpoint-session-cadence-to-rendered-repos).

AD-486 defines what a developer's request for a stop at every phase means mid-slice (DLV-LOOP-CAD-006; the *Checkpoint* row, DLV-LOOP-REF-010): the rest of the slice runs under the every-phase cadence, and its Checkpoint row names every phase. Count such slices under every phase when judging the three-checkpoint cadence.
<!-- SECTION:NOTES:END -->
