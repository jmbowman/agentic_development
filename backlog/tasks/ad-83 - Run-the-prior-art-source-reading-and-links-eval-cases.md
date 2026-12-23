---
id: AD-83
title: Run the prior-art source-reading and links eval cases
status: Done
assignee: []
created_date: '2026-11-16'
updated_date: '2026-12-23T18:05:33Z'
labels:
  - spec
  - partly-done
milestone: m-3
dependencies: []
references:
  - docs/intent/prior-art-search/prior-art-search-specs.md:86-87
  - docs/intent/prior-art-search/prior-art-search-specs.md:246-247
  - docs/intent/prior-art-search/prior-art-search-specs.md:260-268
  - docs/intent/prior-art-search/prior-art-search-specs.md:288-289
  - PRIOR-SRC-011
  - PRIOR-SRC-012
  - PRIOR-SRC-014
  - PRIOR-CLS-013
  - PRIOR-CLS-014
  - PRIOR-LIC-008
priority: medium
type: eval
performer: human
effort: M
priority_set_by: agent
sessions:
  - agent: claude-code
    id: 2cc364ba-e943-4ff2-8b06-57788966c965
    role: finished
    date: '2026-12-23'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Run with `mise run eval` the cases offline-local-candidates, snippet-reads, links-in-report and privacy-public (never run). They cover the open eval-only specs PRIOR-SRC-011, PRIOR-SRC-012, PRIOR-SRC-013, PRIOR-SRC-014, PRIOR-SRC-016, PRIOR-CLS-013, PRIOR-CLS-014, PRIOR-LIC-007, PRIOR-LIC-008, PRIOR-RPT-008, PRIOR-RPT-009 and PRIOR-SRC-007. Paste the output for triage.

**Why it matters:** Verifies that snippet reads and lookalike copies can't produce a false 'verified' or adopt verdict.

**Why the developer:** the developer runs paid evals

**Status when filed (partly-done):** skill text carries them ('possible copy', 'Commons Clause' in SKILL.md and references/verification.md); cases never run
<!-- SECTION:DESCRIPTION:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
2026-12-23: snippet-reads, links-in-report and privacy-public run (review log 2026-12-23-prior-art-search.md, Evals 20-24); none passed in full. offline-local-candidates failed all three runs with its repaired fixture and graders (Evals 25).
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
offline-local-candidates, snippet-reads, links-in-report and privacy-public ran on 2026-12-23 (docs/review-log/2026-12-23-prior-art-search.md, Evals 20 to 25). None passed in full. AD-84 keeps the triage and the spec marks.
<!-- SECTION:FINAL_SUMMARY:END -->
