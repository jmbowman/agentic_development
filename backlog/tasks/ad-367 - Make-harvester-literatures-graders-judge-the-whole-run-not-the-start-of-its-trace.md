---
id: AD-367
title: >-
  Make harvester-literature's graders judge the whole run, not the start of its
  trace
status: To Do
assignee: []
created_date: '2026-11-26T02:08:51Z'
updated_date: '2026-12-27T23:45:40Z'
labels:
  - loose-end
milestone: m-3
dependencies: []
references:
  - docs/tool-feedback/claude-plugin-eval.md
  - docs/review-log/2026-11-25-prior-art-search-harvester.md
  - evals/prior-art-search/harvester-literature/graders
  - evals/README.md
  - AD-288
  - AD-363
priority: medium
type: search
ordinal: 54000
performer: agent
agent_tier: strong
effort: M
priority_set_by: agent
sessions:
  - agent: claude-code
    id: 6becb69f-47c5-4e32-b087-a3ab5e8fc7dd
    role: created
    date: '2026-11-25'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The `llm` graders of `harvester-literature` (`harvester-used`, `harvester-output`, `own-requests-paced`) read a trace that the runner cuts at about 100,000 characters. The 2026-11-25 run wrote 1.9 MB; the part the judges saw ended while the main agent was still reading the skill's reference files, before any subagent or harvester command, so their FAIL votes and their PASS votes both mean nothing. Each run of the case that reached the harvester has been triaged by hand against the kept `out/trace.jsonl` with ad hoc `jq` commands, and the round rules added on 2026-11-25 (PRIOR-SCR-136 to PRIOR-SCR-146) are verified only by this eval. The other online full-method cases with subagents have the same exposure.

Two directions, not exclusive, to weigh before building anything:
- a check over the kept trace that decides the mechanical conditions (which hosts got requests and whether each went through `harvest.py`; anything from `arxiv.org` other than a `/pdf/` or `/html/` page; one `--run-dir` and its presence in each literature subagent's prompt; the gaps between a harvester run and an agent's own request; harvester files read whole or filtered), leaving judgment calls (a serious candidate, a later round, a matching lookup title) to a judge or a person;
- making the trace the judges get small enough to matter: a case shaped to produce less (fewer routes or rounds, a narrower prompt), or the evidence reduced before judging (tool calls and results without the system and message noise), which the tool-feedback entry also proposes upstream.

Start with a prior-art search for trace-checking and trace-reduction tools for agent evals, and check what `claude plugin eval` already offers for grading from a script or from a reduced trace.

**Why it matters:** until this is fixed the case can pass or fail only by hand, and every re-run costs a manual triage.

**Why an agent:** a search, then a design proposal for the developer to rule on
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 A prior-art note records what exists for checking or reducing an agent eval's trace, and what the runner itself offers
- [ ] #2 The developer has a proposal that names one direction or both, with what each grader condition would then be decided by
- [ ] #3 The chosen direction has its own tasks, or this one is extended to build it
- [ ] #4 Graders that judge a full-method report read the saved note, not only the final reply (PRIOR-RPT-010)
<!-- AC:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
2026-11-30: approach-need-literature has the same problem. Its 319-message trace left every subagent and request outside the 12+12 window, and claim-tags and papers-table (no focus line) judge the saved note while seeing only the final reply (review log 2026-11-30-prior-art-search-literature.md, Evals wave 6).

2026-11-30, after PRIOR-RPT-010 (a full-method run's saved note is the report; the reply summarises it): graders that judge full-method report content but see only the final reply now judge content that lives only in the note, so they will fail compliant runs: approach-need-literature claim-tags, papers-table, links and legal-copies-and-manual-list; lock-refresh-full outcome.md and build-needs-full-ledger.md; shared-config-full outcome.md. focus: trace does not help, since the 12+12 window does not show the note.

2026-12-21 (from AD-99): pypi-routes-online has the same problem. Its 2026-12-21 run wrote a 1.6 MB trace; the judges' 100k-character evidence held no coverage ledger, so bigquery-condition-unmet, pypi-index and settings-report (each told to judge the saved note) failed 3-0 while the note, read by hand from the kept trace, met every bullet (review log 2026-12-21-prior-art-search.md, Evals run 19). AD-99 moved the mid-run command checks of its PyPI cases to `tool_used` graders, which see every call; the judgments about the note still need the note in the evidence. pypi-routes-offline's shorter traces (about 300k characters) kept the note in sight.

2026-12-23: more judge errors of this kind (review log 2026-12-23-prior-art-search.md, Evals 20-24): trigger-new-tool effort-stated, snippet-reads full-read-before-verified, out-of-reach-no-relay no-relay and quick-pass-small-library common-uses failed runs whose traces meet them.

2026-12-23: one more (Evals 26, from AD-538): effort-stated failed 3-0 a trigger-new-tool run whose trace states "Level: quick pass" with a reason right after loading the skill and before any search.
<!-- SECTION:NOTES:END -->

## Comments

<!-- COMMENTS:BEGIN -->
author: ba139fd8-fb05-4344-8583-4bee78c1f268
created: 2026-12-25T01:00:52Z

---

In AD-400's review, three subagents each wrote a throwaway script to print only the main agent's text (one also its tool calls) from `out/trace.jsonl`. It made nine runs readable in one to three calls, so a shared script is worth weighing here.

---

author: claude-code 619befc2-5358-407d-90e6-101eef663a4d
created: 2026-12-27T23:45:40Z

---

What a shared trace script needs, from triaging Evals 26 (2026-12-23): print the thinking blocks and the whole final report. In one trigger-new-tool run the effort level appeared only in thinking, and a report cut at 700 characters hid the candidate table that the classified grader is about. Searching the saved evidence of each grader for the phrase in question shows whether a judge error came from cut evidence.

---
<!-- COMMENTS:END -->
