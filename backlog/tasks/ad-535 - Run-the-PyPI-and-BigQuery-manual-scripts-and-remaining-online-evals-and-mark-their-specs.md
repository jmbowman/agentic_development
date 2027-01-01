---
id: AD-535
title: >-
  Run the PyPI and BigQuery manual scripts and remaining online evals, and mark
  their specs
status: To Do
assignee: []
created_date: '2026-12-22T04:02:27Z'
updated_date: '2027-01-01T15:47:46Z'
labels: []
milestone: m-3
dependencies:
  - AD-136
references:
  - evals/prior-art-search/manual.md
  - docs/intent/prior-art-search/prior-art-search-specs.md
  - AD-99
  - AD-80
  - AD-454
  - AD-367
  - AD-68
  - AD-144
priority: medium
type: chore
ordinal: 135000
performer: human
effort: M
priority_set_by: agent
sessions:
  - agent: claude-code
    id: f8dec9d1-1ced-4bb4-b878-89f8e6fad99d
    role: created
    date: '2026-12-21'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
AD-99 added the PyPI index route, the PyPI BigQuery table route and settings states (set, declined, undecided) to the prior-art-search skill, with tests for its structure and harvester specs. Its eval-only and manual specs stay [ ] until graded: PRIOR-SRCH-024 to PRIOR-SRCH-027, PRIOR-ACC-016 to PRIOR-ACC-025 and PRIOR-BQ-001 to PRIOR-BQ-017. Left from AD-99: the manual scripts Undecided settings asked once and Signed-in BigQuery in evals/prior-art-search/manual.md (Relay named in instructions, which now also checks PRIOR-BQ-013, runs under AD-454), which the developer plans to turn into interactive scenarios first (AD-136); and two more runs of pypi-routes-online. One run (review log 2026-12-21, Evals row 18) stopped to ask the settings question in a single-prompt run; a later one (row 19) searched without asking. AD-99 notes say not to count that stop as fixed until three runs each search without asking, and give the fork to put to the developer if it recurs. The judged graders of pypi-routes-online cannot see the note in a long trace (AD-367), so triage reads the kept trace. Signed-in BigQuery also records the HTTP status and error reason BigQuery gives for a project that does not exist, which may correct the LLD Condition bullet and PRIOR-BQ-011. The settings eval cases run under AD-80. When AD-68 rewrites PRIOR-SRCH-024 and PRIOR-SRCH-025 for its harvester, its tests take over those two specs from the evals.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Each listed spec is marked from a recorded run, or listed as unreached with a reason
- [ ] #2 Three runs of pypi-routes-online on the same skill text each search without stopping to ask, or the developer has ruled on the fork AD-99 notes give
- [ ] #3 The review log has a row for each run, and evals/prior-art-search/latest-results.md is updated
<!-- AC:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
2026-12-23: the fork AD-99's notes give was taken as a default for the eval prompts: they say nobody will be around to answer. pypi-routes-online has the line too and still needs its runs.

2027-01-01 (from AD-477): libraries.io has left the route table, so a Python need no longer selects a route that ends unavailable for want of its key. The eval case for the PyPI routes without BigQuery can now assert build outright where its grader only says that the BigQuery exclusion is not a reason against build.
<!-- SECTION:NOTES:END -->
