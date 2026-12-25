---
id: AD-78
title: Run the prior-art literature eval cases
status: In Progress
assignee: []
created_date: '2026-11-16'
updated_date: '2026-12-24T03:53:19Z'
labels:
  - spec
  - partly-done
milestone: m-3
dependencies:
  - AD-374
references:
  - docs/intent/prior-art-search/prior-art-search-specs.md:34
  - docs/intent/prior-art-search/prior-art-search-specs.md:63
  - docs/intent/prior-art-search/prior-art-search-specs.md:65
  - docs/intent/prior-art-search/prior-art-search-specs.md:91-107
  - docs/intent/prior-art-search/prior-art-search-specs.md:116
  - docs/intent/prior-art-search/prior-art-search-specs.md:124
  - docs/intent/prior-art-search/prior-art-search-specs.md:264
  - docs/intent/prior-art-search/prior-art-search-specs.md:281-289
  - docs/intent/prior-art-search/prior-art-search-specs.md:301
  - PRIOR-TRIG-004
  - PRIOR-LIT-001
  - PRIOR-LIT-017
  - PRIOR-SAVE-009
  - AD-66
priority: medium
type: eval
performer: human
effort: M
priority_set_by: agent
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Run with `mise run eval` the cases approach-need-literature, approach-only-findings, quick-pass-approach, paper-supplied-update and approach-question-asks-first (all never run). They cover the open eval-only specs PRIOR-TRIG-004, PRIOR-LIT-001 to PRIOR-LIT-014, PRIOR-LIT-016, PRIOR-LIT-017, PRIOR-SRCH-013, PRIOR-SRCH-015, PRIOR-ACC-006, PRIOR-ACC-014, PRIOR-SRC-015, PRIOR-RPT-001, PRIOR-RPT-002, PRIOR-RPT-008, PRIOR-RPT-009 and PRIOR-SAVE-009. Paste the output for triage.

**Why it matters:** The literature half of the skill has never been checked by an eval at all.

**Why the developer:** the developer runs paid evals

**Status when filed (partly-done):** skill text carries the literature specs (commit 02137cf, 'Worth retrieving manually' in SKILL.md); cases never run
<!-- SECTION:DESCRIPTION:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
2026-11-30 session (agent ran the evals with the developer's go-ahead; review log 2026-11-30-prior-art-search-literature.md): paper-supplied-update, approach-question-asks-first and quick-pass-approach pass (quick-pass twice). approach-only-findings still fails on near-complete reports: papers mentioned unlinked or unclassified outside the papers table, tags given once for the table. approach-need-literature failed; triaged against the full trace, its skill gaps are AD-396 and its grader visibility AD-367. Ruled by the developer in the session: PRIOR-TRIG-004 offers the sourced search and may answer from memory first if it says so; a full-method reply summarises the saved note (PRIOR-RPT-010); PRIOR-SRCH-008's "quick pass" exclusion doesn't apply to the routes PRIOR-LIT-016 keeps; a public note may say how the developer obtained a supplied copy.

2026-12-01: three runs each on the current text (review log 2026-12-01-prior-art-search-literature.md). asks-first and paper-supplied-update passed 3 of 3; PRIOR-TRIG-004, PRIOR-LIT-008 and PRIOR-LIT-012 marked [x] at the developer's request. quick-pass-approach passed 1 of 3: papers listed as "seen, not classified" without read state or class (PRIOR-LIT-014), a license called read in full after reading its first lines, and a conditional two-verdict answer (PRIOR-RPT-001); one run hung for 7.3 hours. PRIOR-LIT-014 stays open.

2026-12-01, later: SKILL.md now says papers are never listed as seen and a report gives one verdict (PRIOR-RPT-005 and the LLD follow, by the developer's ruling). quick-pass-approach still passed 1 of 3. Re-judged: both failures gave read state and class for a group of papers, which the skill forbids in three places; compliance, not a text gap. Further prose rules have not moved the pass rate.

2026-12-02: a quick-pass report template (references/report-template.md) was tried as the last attempt before pivoting: five of six runs filled it in, all six failed (review log 2026-12-01, Evals wave 11). The pivot is AD-400, a search for proven compliance techniques; quick-pass-approach and approach-only-findings wait on it.

2026-12-23 (AD-400): the search is done (docs/prior-art/2026-12-23-following-loaded-instructions.md). quick-pass-approach and approach-only-findings now wait on AD-66, which builds the report checker it recommends: rerun them, three runs each, once the checker is wired into the report step.
<!-- SECTION:NOTES:END -->
