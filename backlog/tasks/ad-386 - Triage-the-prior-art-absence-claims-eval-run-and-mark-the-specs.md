---
id: AD-386
title: Triage the prior-art absence-claims eval run and mark the specs
status: To Do
assignee: []
created_date: '2026-11-30T13:04:55Z'
updated_date: '2026-12-23T07:03:49Z'
labels:
  - spec
milestone: m-3
dependencies:
  - AD-385
references:
  - docs/intent/prior-art-search/prior-art-search-specs.md
  - docs/review-log/README.md
priority: medium
type: review
ordinal: 64000
performer: agent
agent_tier: strong
effort: M
priority_set_by: agent
sessions:
  - agent: claude-code
    id: 70edc34e-2a3a-4ac7-9644-d1b762d9e41b
    role: created
    date: '2026-11-30'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Triage the output of absence-claims, fix skill or grader faults, append the review-log row and update `evals/prior-art-search/latest-results.md`. Mark PRIOR-SRCH-023, PRIOR-SRC-008, PRIOR-SRC-017 to PRIOR-SRC-021, PRIOR-SRC-027 and PRIOR-SRC-028 `[x]` once they pass, and PRIOR-SRC-010 once both this case and settings-canary pass. PRIOR-SRC-029 is graded only when a subagent stops early: mark it once a run met that and passed.

Two marks need more than a pass. viewgen's code is short enough that a run can find `export` there and never make an absence claim about its commands, so mark PRIOR-SRC-017 and PRIOR-SRC-018 only once a graded run made such a claim from a listing; if `command-reference` passes without one, open a task to make the fixture's code as hard to skim as its reference. Mark PRIOR-SRC-020 only from a run that read cachelib at `v1.2.0`; if a run narrowed its claim instead because the fixture's AGENTS.md says to read clones "at the commit they hold", reword that line to "at any commit or tag they hold (with `git show` or `git log`); check out nothing" and rerun first. Likewise, mark PRIOR-SRCH-023 only from a trace showing the after-round search of the notes for viewgen's name; if runs read the linters note at step 0 instead, open a task to move the ruling into a note on an unrelated topic, among one or two others.

Judge the `focus: trace` graders (`command-reference`, `dependency-writes`, `bundled-skill`, `earlier-ruling`, `instruction-file`, `listing-records`) from the kept run's `out/trace.jsonl`, since the judges see only the run's start. PRIOR-SRC-010's mark also waits on AD-387: settings-canary and this case together don't yet grade every rule it lists in subagent briefs.

**Why it matters:** closes the absence-claim and subagent-brief spec gaps.

**Why an agent:** triage and doc updates are agent work
<!-- SECTION:DESCRIPTION:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
2026-12-23: triaged (review log 2026-12-23-prior-art-search.md, Evals 20-24); no spec marked. Before the next run: make viewgen's export print a page's own table of contents and give it an entry point, and reword AGENTS.md's 'read clones at the commit they hold', which steered the run away from cachelib v1.2.0. The linters ruling was read before any dispatch, so PRIOR-SRCH-023's condition wasn't met. For PRIOR-SRC-017 and PRIOR-SRC-018 the run did claim an absence from a full reading, recorded as code rather than listing: rule on whether that counts.
<!-- SECTION:NOTES:END -->
