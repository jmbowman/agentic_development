---
id: AD-489
title: Rule whether the LLD probes ship in the delivery-loop skill
status: To Do
assignee: []
created_date: '2026-12-10T13:11:58Z'
updated_date: '2026-12-16T03:27:13Z'
labels: []
milestone: m-6
dependencies: []
references:
  - docs/intent/lld-probes/lld-probes-design.md
  - docs/decisions/process-component.md
priority: low
type: decision
ordinal: 110000
performer: human
effort: S
priority_set_by: agent
sessions:
  - agent: claude-code
    id: 55762320-b9ff-4b7d-9688-1e4c795eda1a
    role: created
    date: '2026-12-10'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The LLD probes (docs/intent/lld-probes/lld-probes-design.md) run on trial in this repo and are not shipped. docs/decisions/process-component.md (Question 1) rules that they ship once their trial shows they work well: their prompts and the rule that runs them then move into the `delivery-loop` skill, by their own decision. Once enough probe runs have Probe rows in docs/review-log/, read those rows (findings accepted against rejected, what the later review waves found that the probes missed, cost) and rule whether each probe ships, changes, or is dropped. A kept probe moves into the skill in a task created with the ruling.

**Why it matters:** no task judges the probes' trial, so they would stay this repo's rule indefinitely.

**Why the developer:** keeping or dropping a trial is the developer's ruling
<!-- SECTION:DESCRIPTION:END -->

## Comments

<!-- COMMENTS:BEGIN -->
author: 0f05b27d-6b3b-4b0f-97eb-2f0e5b19d114
created: 2026-12-12T04:10:18Z

---

Evidence from AD-486 slice 1 (delivery-loop leaf, 2026-12-11; rows in docs/review-log/2026-12-11-delivery-loop.md): the edge-case probe ran 8 times, once after each substantial batch, and kept finding things: 22, 16, 16, 14, 13, 8, 11 and 9 findings and questions. Most were fixed as one-clause edits, and a large share were rejected repeats of earlier rulings. The run counts didn't converge the way the review waves did. Coverage runs found 6 gaps in 10 runs, all real. Probe rulings also produced forks that the decision log missed twice, and one ruling (probe 7 Q1) was reversed by a later wave. Weigh the cost per run against yield when ruling whether the probes ship.

---

author: cd59cdcb-ef85-4306-b50a-8e94b2c67d88
created: 2026-12-16T03:27:13Z

---

More evidence from AD-486 slice 1, after the developer ruled rework (2026-12-11 to 2026-12-15; rows in docs/review-log/2026-12-11-, 2026-12-12- and 2026-12-14-delivery-loop.md). These runs were ruled against the bar of fixing only what an agent would get wrong in common use:
- The edge-case runs 9–13 raised 63 findings and questions; 14 were fixed and 49 rejected as rare paths or already settled.
- The decision-coverage runs 11–17 found 1 uncovered row in 7 runs.
- Most edge-case items asked what happens on a rare path, and after the first run on the rewritten LLD the yield was low.

If the probes ship, consider putting that bar in the edge-case prompt itself.

---
<!-- COMMENTS:END -->
