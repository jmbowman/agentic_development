---
id: AD-556
title: >-
  Use the lidc spec queries in review briefs, and drop the copied citations they
  make unneeded
status: Done
assignee: []
created_date: '2026-12-25T06:17:38Z'
updated_date: '2026-12-29T18:51:30Z'
labels: []
milestone: m-6
dependencies: []
references:
  - skills/delivery-loop/references/briefs.md
  - evals/README.md
  - docs/tool-feedback/lid-tooling.md
  - AD-169
  - AD-170
priority: high
type: chore
ordinal: 151000
performer: agent
agent_tier: moderate
effort: M
priority_set_by: agent
sessions:
  - agent: claude-code
    id: 619befc2-5358-407d-90e6-101eef663a4d
    role: created
    date: '2026-12-25'
  - agent: claude-code
    id: 5d1f59d7-5eeb-45e6-86e1-b98e5b50a95e
    role: finished
    date: '2026-12-29'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Renovate keeps lidc current, but the way work is done here still dates from 0.3.0. (1) Agents grep for specs or read whole specs files. The 16 PRIOR-RPT specs are 7,995 characters from lidc specs --prefix PRIOR-RPT --json, against 167,683 for the specs file; the default listing cuts the text short, so a reader needs --json. lidc refs lists what cites a spec, and lidc impact lists the specs that changed files cite. The spec-ID bullet in the briefs reference of delivery-loop still says to grep; the skill ships to repos that may not have lidc, so grep stays as the fallback. (2) Since 0.4.0 lidc counts the citations in evals/**/case.yaml as tests. tests/test_prior_art_skill.py still copies every eval-checked spec into a 58-line comment block for lidc, and without it lidc finds no spec uncovered (tried on a scratch copy, 2026-12-25). The block in tests/test_session_wrap_up_skill.py also covers specs checked by the manual script, and removing it leaves 66 uncovered, so only its eval part can go. evals/README.md and the design of each skill describe the workaround.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 The briefs reference tells a reader to use the lidc queries where the repo has lidc, and grep otherwise
- [x] #2 The working rules here name the queries, so that agents look up specs instead of reading a whole specs file
- [x] #3 No eval citation is copied into a pytest file only for lidc, coverage still passes, and the docs no longer describe the workaround
<!-- AC:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Agents now look specs up with lidc: the delivery-loop briefs reference has a brief tell its reader to use lidc specs with --json, lidc refs and lidc impact where the repo has lidc 0.5.0 or later, with --root for the tree under review, and to grep otherwise; a new Spec lookups working rule in AGENTS.md names the same queries for every session here, and the delivery-loop design records why the rule is in both places. Two specs hold it, DLV-LOOP-REF-019 and DLV-LOOP-REPO-006, each with a key-term test. The eval citations copied into pytest files only for lidc are removed from four test files (the two the task named, and one line each in the task-tracker and delivery-loop test files); the citations for specs a manual script checks stay, since lidc does not count a citation in manual.md as a test, and without them 66 session-wrap-up specs would be uncovered. The prior-art-search and interactive-evals designs, evals/README.md and docs/tool-feedback/lid-tooling.md no longer describe the workaround. Verified by mise run check and mise run lid on the rebased tree (no findings, 4362 tests), by mutating each clause the two specs name and seeing its test fail, and by a review loop of two waves with an edge-case probe and a decision-coverage check between them. Left to tasks: AD-170 (remove the rule sentence on --segment when the arrow overlay is filled), AD-470 (the lidc workarounds not taken here), AD-147 and AD-148 (the upstream issues still to draft and file), and AD-560 (name the review log Measurement rows in the design, and give the REF-019 test a term for each form of lidc specs).
<!-- SECTION:FINAL_SUMMARY:END -->
