---
id: AD-438
title: >-
  Fold the AD-371 review lessons into the prior-art skill and the review-wave
  rule
status: To Do
assignee: []
created_date: '2026-12-06T13:37:31Z'
updated_date: '2026-12-07T05:31:56Z'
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
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The AD-371 prior-art note took eight review waves and two escalations, mostly refining an alternative (APM install) the verdict did not pick. Five lessons from it: (1) keep a prior-art note to evidence and a verdict; where a finalist's cost depends on design not yet done, record an open question for the design task instead of working out the route (the LID split between intent and design). (2) Run the edge-case probe (tools/lld-probes/edge-case-probe.md) over a note's verdict and its strongest alternative before the first review wave. (3) Before each wave, check that every candidate's state agrees across the shortlist, candidates table, matrix, near-fit classes, gaps table, gap comparison and scenario walk, or keep each candidate's state in one place. (4) After each fix, find every place that restates the changed fact before the next wave. (5) Check each claim against its source when writing it, not only through review. Evidence: docs/review-log/2026-12-06-prior-art-guidance-delivery.md (waves 1-8). Decide which belong in the prior-art-search skill (and its LLD and specs), which in AGENTS.md's Review waves rule, and which as a checklist; then make the changes through LID.

**Why it matters:** each wave cost about half a million tokens, and most findings were of these five kinds.

**Why an agent:** a LID slice over skill text and a working rule, with the developer ruling at checkpoints.
<!-- SECTION:DESCRIPTION:END -->

## Comments

<!-- COMMENTS:BEGIN -->
author: d6ba4099-5780-4c99-ab21-c552eb23e7fa
created: 2026-12-07T05:31:56Z

---

This came up again in the AD-336 note (docs/review-log/2026-12-06-prior-art-external-tracker-blockers.md), whose wave 2 escalated on the fix-caused trigger. Fixes weren't carried into every place that restates them, and that includes the session's decision log (a row went stale) and the need record the reviewers read (it was missing a requirement the developer added mid-search). Each wave's fixes.md should also name the rows and sections a fix added or rewrote, so triage can tag fix-caused findings without grepping each snapshot line by line.

---
<!-- COMMENTS:END -->
