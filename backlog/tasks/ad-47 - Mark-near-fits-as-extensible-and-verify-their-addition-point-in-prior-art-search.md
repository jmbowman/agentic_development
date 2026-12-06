---
id: AD-47
title: >-
  Mark near-fits as extensible and verify their addition point in
  prior-art-search
status: Done
assignee: []
created_date: '2026-11-16'
updated_date: '2026-12-05T06:17:44Z'
labels:
  - issue
  - partly-done
milestone: m-3
dependencies: []
references:
  - https://github.com/jmbowman/agentic_development/issues/191
  - skills/prior-art-search/SKILL.md:86
  - docs/prior-art/2026-11-07-search-harvest-pipeline.md
priority: medium
type: feature
performer: agent
agent_tier: strong
effort: M
priority_set_by: agent
sessions:
  - agent: claude-code
    id: 304e2af8-69e1-4b52-8443-a9128726558d
    role: worked
    date: '2026-12-03'
  - agent: claude-code
    id: 304e2af8-69e1-4b52-8443-a9128726558d
    role: finished
    date: '2026-12-05'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Issue #191: a candidate that fails a hard criterion only because a small addition could fix it is excluded before step 10, so the blend is never weighed (harvest-pipeline search: 15 multi-service clients were dismissed, then a second pass found several with one request chokepoint). Change steps 7-9 of skills/prior-art-search/SKILL.md so such candidates get support value extensible with the addition's size, the top near-fits in each class are verified for the addition point, and the report lists class-level options (wrap, extend, contribute upstream, fork) with rough size. Note `extensible` already exists as a support value (SKILL.md line 86); the procedure must make the agent test for it. LID pass with specs, tests and an eval case.

**Why it matters:** Prevents wrongly dismissing a whole class of tools that one small wrapper would fix.

**Why an agent:** skill and spec edits following a written proposal

**Status when filed (partly-done):** the extensible value exists in SKILL.md and verification.md, but the test-for-it procedure and class-level options are not there
<!-- SECTION:DESCRIPTION:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Delivered with AD-46 as one slice. A candidate that fails a hard criterion is now tested, before it is excluded, for whether a small or medium addition could supply it (the near-fit test, step 7); such a candidate stays a serious candidate with the criterion marked extensible, a size and what the addition would attach to. Step 9 verifies the two highest-ranked near-fits of each class for their addition point, with rules for when a member is replaced, and the report lists each class with its routes (wrap, extend, contribute upstream, fork). Design and specs: docs/intent/prior-art-search/ (PRIOR-CLS-015 to PRIOR-CLS-027, PRIOR-CLS-045, PRIOR-CLS-048 to PRIOR-CLS-051, PRIOR-EFF-009, PRIOR-RPT-012, PRIOR-RPT-015). Skill text: SKILL.md steps 7 to 9 and references/verification.md (Addition points, Sizes, Routes). Verified by: mise run check (3459 tests, including new structure tests for PRIOR-PKG-027 and PRIOR-PKG-028), an intent review loop and a delivery review loop that each stopped with nothing accepted. Not yet verified: the behavior evals. The offline case near-fits has never been run (AD-423 runs it, AD-424 triages and marks the specs), so the eval-only specs stay open.
<!-- SECTION:FINAL_SUMMARY:END -->
