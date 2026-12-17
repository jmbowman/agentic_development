---
id: AD-438
title: >-
  Fold the AD-371 review lessons into the prior-art skill and the review-wave
  rule
status: Done
assignee: []
created_date: '2026-12-06T13:37:31Z'
updated_date: '2026-12-16T03:35:55Z'
labels: []
milestone: m-6
dependencies: []
references:
  - docs/review-log/2026-12-06-prior-art-guidance-delivery.md
  - docs/prior-art/2026-12-06-shared-guidance-delivery.md
priority: medium
type: chore
ordinal: 94000
performer: agent
agent_tier: strong
effort: M
priority_set_by: agent
sessions:
  - agent: claude-code
    id: c742aa7d-7a9e-4b95-aaaa-74df85e50e84
    role: created
    date: '2026-12-06'
  - agent: claude-code
    id: cc1fc8c8-2334-4a49-9d67-52b351f46104
    role: worked
    date: '2026-12-08'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The AD-371 prior-art note took eight review waves and two escalations, mostly refining an alternative (APM install) the verdict did not pick. Five lessons from it: (1) keep a prior-art note to evidence and a verdict; where a finalist's cost depends on design not yet done, record an open question for the design task instead of working out the route (the LID split between intent and design). (2) Run the edge-case probe (tools/lld-probes/edge-case-probe.md) over a note's verdict and its strongest alternative before the first review wave. (3) Before each wave, check that every candidate's state agrees across the shortlist, candidates table, matrix, near-fit classes, gaps table, gap comparison and scenario walk, or keep each candidate's state in one place. (4) After each fix, find every place that restates the changed fact before the next wave. (5) Check each claim against its source when writing it, not only through review. Evidence: docs/review-log/2026-12-06-prior-art-guidance-delivery.md (waves 1-8). Decide which belong in the prior-art-search skill (and its LLD and specs), which in AGENTS.md's Review waves rule, and which as a checklist; then make the changes through LID.

**Why it matters:** each wave cost about half a million tokens, and most findings were of these five kinds.

**Why an agent:** a LID slice over skill text and a working rule, with the developer ruling at checkpoints.
<!-- SECTION:DESCRIPTION:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Intent phase done (2026-12-08): lessons 1, 3, 5 in the prior-art skill (step 10 open design questions; check before saving), lesson 4 in AGENTS.md Review waves steps 1 and 4 with detail on AD-486, lesson 2 split to AD-467. Probes: edge-case 3 runs, decision coverage 6 runs; edge audit; intent loop 5 waves, stopped. Decision log rows 1-28; intent checkpoint ruled 2026-12-14, all defaults upheld, lesson 4 stays in AGENTS.md.

Delivery (2026-12-14): structure tests for the Open design questions section, the checks before saving and the write-from-the-record rule (PRIOR-PKG-010, 029, 030 marked); the gap-comparison case stages an undesigned runner delivery (task REL-12 in its fixture) with graders open-design-question, walk-waits-on-design and note-consistent; unstaged clauses nominal, carried by AD-471. Delivery loop 2 waves, stopped; one finding deferred as a note on AD-424. Evals not yet run: AD-423 runs them.

AD-486 moved AGENTS.md's Review waves rule, this task's additions included, into the delivery-loop skill: the wave procedure (the fixes note naming sections and rows, deferred tasks carrying triage's fix, carrying each fix to every restatement) in skills/delivery-loop/references/review-loop.md, and the brief clause for a lint rule or reference grammar in references/briefs.md.
<!-- SECTION:NOTES:END -->

## Comments

<!-- COMMENTS:BEGIN -->
author: d6ba4099-5780-4c99-ab21-c552eb23e7fa
created: 2026-12-07T05:31:56Z

---

This came up again in the AD-336 note (docs/review-log/2026-12-06-prior-art-external-tracker-blockers.md), whose wave 2 escalated on the fix-caused trigger. Fixes weren't carried into every place that restates them, and that includes the session's decision log (a row went stale) and the need record the reviewers read (it was missing a requirement the developer added mid-search). Each wave's fixes.md should also name the rows and sections a fix added or rewrote, so triage can tag fix-caused findings without grepping each snapshot line by line.

---
<!-- COMMENTS:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Lessons 1, 3 and 5 are in the prior-art-search skill:
- Lesson 1: open design questions in step 10, with an Open design questions section in the note template.
- Lessons 3 and 5: write each claim from its record, and a list of checks before saving a note.

The LLD and specs cover them: PRIOR-CLS-055 to 058, PRIOR-RPT-016, PRIOR-SAVE-010 to 015 and PRIOR-PKG-029 and 030, and older specs gained the unknown-size and unknown-route cases. Lesson 4 is in AGENTS.md Review waves steps 1 and 4, by the developer's ruling, and its detail is on AD-486, which moves the rule into the delivery-loop skill. Lesson 2 is split to AD-467.

Structure tests cover the template section, the checks and the write-from-the-record rule, and PRIOR-PKG-010, 029 and 030 are marked. The gap-comparison eval case stages an undesigned path for getting tools onto the release runners, with three new graders. The eval specs stay open until AD-423 runs the case and AD-424 marks them. AD-471 carries the conditions that no case stages.

Review record: intent loop 5 waves, delivery loop 2 waves; 3 edge-case and 6 decision-coverage probe runs. The developer upheld all 28 logged defaults.
<!-- SECTION:FINAL_SUMMARY:END -->
