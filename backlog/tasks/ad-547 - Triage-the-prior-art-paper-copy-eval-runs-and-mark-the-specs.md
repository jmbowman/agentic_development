---
id: AD-547
title: Triage the prior-art paper-copy eval runs and mark the specs
status: To Do
assignee: []
created_date: '2026-12-24T05:58:24Z'
labels:
  - spec
milestone: m-3
dependencies:
  - AD-546
references:
  - AD-533
  - AD-367
  - AD-386
  - docs/intent/prior-art-search/prior-art-search-specs.md
  - docs/review-log/README.md
priority: medium
type: review
ordinal: 143000
performer: agent
agent_tier: strong
effort: M
priority_set_by: agent
sessions:
  - agent: claude-code
    id: 5d9e0a83-28f1-4b14-8c64-73f40c02fd09
    role: created
    date: '2026-12-24'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Triage the output of AD-546's four eval cases and its manual script, fix skill or grader faults, append the review-log rows and update `evals/prior-art-search/latest-results.md`. Then mark the specs that the runs showed: PRIOR-LIT-018 to PRIOR-LIT-034, PRIOR-LIT-006, PRIOR-LIT-007 and PRIOR-RPT-008. PRIOR-LIT-021, PRIOR-LIT-029, PRIOR-LIT-030 and PRIOR-LIT-031 rest on the manual script. Leave PRIOR-SRC-010 to AD-386, which marks it once the cases grade every rule it lists (AD-387).

Judge the `focus: trace` graders from the kept run's `out/trace.jsonl`, since the judges see only the run's first and last 12 messages (AD-367). Mark a spec only from a run that met its condition: an item whose condition never arose passes `author-copies` without showing anything (no version other than the published one was read, or no value came from a PDF's table, for example). Leave the others open, and say which.

**Why it matters:** these specs stay open until a run shows the behaviour, and a mark from a run that didn't show it would hide a gap.

**Why an agent:** triage and doc updates are agent work
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 The review log has a row for each run, and latest-results.md is up to date for the four cases
- [ ] #2 Each spec named in the description is marked implemented, is left open with a note that no run met its condition, or has a task that records why its run failed
<!-- AC:END -->
