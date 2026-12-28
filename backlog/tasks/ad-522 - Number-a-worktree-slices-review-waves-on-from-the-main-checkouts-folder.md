---
id: AD-522
title: Keep each slice's review records in a folder of its own named for its task
status: To Do
assignee: []
created_date: '2026-12-17T18:08:09Z'
updated_date: '2026-12-27T23:45:39Z'
labels: []
milestone: m-6
dependencies: []
references:
  - AD-517
  - AD-408
  - DLV-LOOP-REF-004
priority: medium
type: feature
ordinal: 128000
performer: agent
agent_tier: moderate
effort: M
priority_set_by: human
sessions:
  - agent: claude-code
    id: 5a6c76fb-67d9-4bbc-9d4c-356cb4b22148
    role: created
    date: '2026-12-17'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The delivery-loop skill keeps a slice's review records under tmp/review-waves/<component>/: one decisions.md holding every slice under its own heading, and wave-<n> folders whose numbers run on across the component's slices (skills/delivery-loop/references/slice.md, The component; references/review-loop.md, step 2 Snapshot; DLV-LOOP-REF-004). This repo's LLD probe reports go in tmp/review-waves/<component>/probes/, numbered per LLD (AGENTS.md, LLD probes rule 5; the LLD probes design's Record). Numbers that run on are unique only within one checkout: a slice in a fresh linked worktree starts at 1, and once the session wrap-up moves a finished worktree's scratch to the same path in the main checkout (AD-408; session-wrap-up LLD, Scratch in a worktree; WRAP-SCR-007), the next worktree slice of the component collides there. Running numbers also make a wave folder's number differ from the wave's number in the review log, which needs its "1 (folder wave-19)" form. Found in AD-517's edge audit (E1) and intent review (wave 1, W1-B4); the developer ruled at its intent checkpoint (2026-12-18) for a folder per slice.

Change the delivery-loop leaf (docs/intent/delivery-process/delivery-loop/) and its references (slice.md, review-loop.md, stops.md for the decision log's path, review-log.md for the folder note), and this repo's AGENTS.md LLD probes rule and the LLD probes design, so that each slice keeps its records under tmp/review-waves/<component>/<task ID>/: its own decisions.md, probes/, and wave folders numbered from 1 in each loop, named intent-wave-<n> and delivery-wave-<n> when a slice runs both loops. Picking a slice back up reads its own folder. Folders made under the old layout stay where they are.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 A slice keeps its decision log, probe reports and wave folders under tmp/review-waves/<component>/<task ID>/
- [ ] #2 Wave folders are numbered from 1 in each loop, as intent-wave-<n> and delivery-wave-<n> when the slice runs both loops, so a folder's number matches the review log's Wave column
- [ ] #3 The delivery-loop LLD, specs and references, AGENTS.md's LLD probes rule and the LLD probes design state the layout
<!-- AC:END -->

## Comments

<!-- COMMENTS:BEGIN -->
author: claude-code 619befc2-5358-407d-90e6-101eef663a4d
created: 2026-12-27T23:45:39Z

---

Parallel worktrees collide too, not only successive ones. AD-544 and AD-533 ran at the same time and both used wave folders 42 to 45, and docs/review-log/2026-12-23-prior-art-search.md has two Probe rows each numbered 14, 23 and 24. A folder per slice fixes the folders but not the run numbers in the log, so the change should also say how Probe and Evals rows are numbered across parallel slices.

---
<!-- COMMENTS:END -->
