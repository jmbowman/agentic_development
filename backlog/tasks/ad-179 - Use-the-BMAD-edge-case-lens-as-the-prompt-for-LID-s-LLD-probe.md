---
id: AD-179
title: Use the BMAD edge-case lens as the prompt for LID's LLD probe
status: Done
assignee: []
created_date: '2026-11-16'
updated_date: '2026-12-03T13:50:32Z'
labels:
  - prior-art
milestone: m-6
dependencies: []
references:
  - >-
    docs/prior-art/2026-11-10-agentic-development-process-synthesis.md#2.
    Design: the LLD
priority: medium
type: feature
performer: agent
agent_tier: strong
effort: M
priority_set_by: agent
sessions:
  - agent: claude-code
    id: 8cbde005-7c86-4e35-bfeb-6f6fc0fb2623
    role: worked
    date: '2026-12-03'
  - agent: claude-code
    id: 8cbde005-7c86-4e35-bfeb-6f6fc0fb2623
    role: finished
    date: '2026-12-03'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Reimplement BMAD's edge-case hunter (enumerate every branch and boundary, report only unhandled paths, then try to falsify the author's claims; MIT) as the prompt for LID's LLD-level probe run by a blind subagent, and add the GSD-style decision-coverage check (every row of an LLD's Decisions table reflected in at least one EARS line). The developer finds this lens most useful on plans before implementation. Done when the probe prompt and check exist and are used in a review.

**Why it matters:** Strengthens the stage where the developer's attention pays most.

**Why an agent:** prompt authoring and a small check
<!-- SECTION:DESCRIPTION:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Verified by 53 structure tests (`tests/test_lld_probes.py`; about two thirds of the 67 specs are verified by review, cited in that file), by `mise run check`, and by use. On this LLD the edge-case prompt ran three times (once on the whole LLD, twice scoped to changed sections: 26, 19 and 9 findings counted, 14 fixed) and the coverage prompt four times (1 finding, fixed; the three scoped runs found nothing). On the task-tracker LLD each ran once (54 and 3 findings, all handed to AD-406 unruled). The intent passed six review waves and the build five; rows are in `docs/review-log/2026-12-03-lld-probes.md`.

The reader writes its report to a path the brief names, as the developer ruled at the delivery checkpoint (AD-407). The runs before that ruling have condensed records, since the session could save a report only by retyping it; the four runs after it are on disk whole.

Risks and follow-ups: no eval measures what a reader finds (AD-404); a subagent carries a standing instruction not to write report files, which the prompts meet by naming the file as the run's output, with the reply as the fallback; the rule is the longest in `AGENTS.md` and loads into every session (noted on AD-175); AD-405 fixes the HLD line references this change shifted.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Added the LLD probes component: `tools/lld-probes/edge-case-probe.md` (a reimplementation of the BMAD edge-case lens for design documents: trace every branch and boundary, check fixed sets, report only unhandled paths, then try to falsify the LLD's own claims) and `tools/lld-probes/decision-coverage.md` (each Decisions row must be reflected by a spec that a rejected alternative would fail), the `LLD probes` working rule in `AGENTS.md` that runs them on a first draft and again, scoped to the changes, after later revisions in a slice, and the *Probe* row rules in `docs/review-log/README.md`. Design and specs are in `docs/intent/lld-probes/`. The coverage check is a prompt, not a script, as the developer ruled at intake. Each reader writes its report to a path its brief names and replies with one line.
<!-- SECTION:FINAL_SUMMARY:END -->
