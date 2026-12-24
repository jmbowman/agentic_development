---
id: AD-529
title: Design what agent reviewers and the developer each review across a slice
status: To Do
assignee: []
created_date: '2026-12-19T05:38:01Z'
labels:
  - prior-art
milestone: m-7
dependencies: []
references:
  - docs/prior-art/2026-12-19-human-review-across-the-process.md
priority: high
type: feature
ordinal: 133000
performer: agent
effort: L
agent_tier: strong
priority_set_by: agent
sessions:
  - agent: claude-code
    id: 1d8d2a34-b725-484d-8130-ff5f883ed650
    role: created
    date: '2026-12-19'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The developer's reading and answering time is the bottleneck on velocity. They see the same facts across intake questions, checkpoint summaries, design docs, code, commit messages and task text, and design docs mix three altitudes (what and why, key decisions, implementation detail). The prior-art note docs/prior-art/2026-12-19-human-review-across-the-process.md found no tool to adopt and gives a starting direction per requirement (R1-R6): measure detection before reading less; ask only what only the developer can judge; put the top altitude first; give each fact one home and link or give deltas elsewhere; spend scrutiny by risk, sample and exception with floors; keep the developer active. Its Open design questions table lists the choices this design makes. Review runs in two layers in series: agent review waves should catch most problems, and the developer what they missed. So the design covers what each layer reviews and how their misses differ, not the developer's reading alone: the developer's attention goes where agents are systematically weak, correlated misses between same-model reviewers make extra waves find less than their count suggests and make an estimate of what was missed from the waves' overlap with each other optimistic, while no study measures how the developer's misses correlate with the waves', and a human who only sees agent-cleaned work faces the constant-reliability conditions that breed complacency. A seeded-defect corpus (AD-166, AD-168) measures the agent layer's misses by defect type, and a passive escape log the developer's (AD-529.2); the developer ruled on 2026-12-21 that defects aren't seeded into their own reviews by default (AD-245's note); AD-158 and AD-201 test cross-model reviewers. Related tasks it should reconcile with: AD-172, AD-238, AD-245, AD-403, AD-415, AD-242, and the artifact-first checkpoint rule in the delivery-loop skill's references/stops.md (AD-369's ruling, AD-180).
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 A design doc under docs/intent/ settles each open design question in the note's table, or names the task that settles it
- [ ] #2 The design names the calibration measure and how a lighter reading is checked against it before it becomes the default
- [ ] #3 The design says how the agent and human layers' misses are measured separately, by defect type, and what the developer reads closely as a result
<!-- AC:END -->
