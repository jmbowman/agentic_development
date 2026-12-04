---
id: AD-407
title: Decide how a probe's report reaches disk whole
status: Done
assignee: []
created_date: '2026-12-03T13:38:32Z'
updated_date: '2026-12-04T02:03:55Z'
labels: []
milestone: m-6
dependencies: []
references:
  - docs/intent/lld-probes/lld-probes-design.md
priority: low
type: decision
ordinal: 79000
performer: human
effort: S
priority_set_by: agent
sessions:
  - agent: claude-code
    id: 8cbde005-7c86-4e35-bfeb-6f6fc0fb2623
    role: created
    date: '2026-12-03'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The `LLD probes` rule in `AGENTS.md` (PROBE-RUN-008) says to save each probe report when it arrives and write the rulings under it. A session gets a subagent's report as a message, not a file, so it can save it only by retyping it. The first runs (AD-179, 2026-12-03) saved condensed records instead, and the readers' full reports were lost; AD-406 carries one-line items for the task-tracker runs as a result. The gap between the rule and what a session will do recurs on every run.

Options: the brief gives the reader a path under `tmp/review-waves/<component>/probes/` to write its report to, which changes both prompts, the brief specs (PROBE-RUN-005, PROBE-RUN-006) and the edge-case prompt's bar on `tmp/`; the rule allows a condensed record and says what it must keep; or the rule stays and the retyping cost is accepted.

**Why it matters:** a later session can't check a condensed finding against what the reader wrote, and work handed to another task loses its detail.

**Why the developer:** it trades the reader's blindness and write access against the record's completeness.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 The LLD probes design and PROBE-RUN-008 say how a report is saved, in a way a session can follow without retyping it
<!-- AC:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Ruled by the developer at AD-179's delivery checkpoint (2026-12-03): the brief gives the reader a path to write its report to. A general-purpose subagent was first shown to write a file under `tmp/review-waves/` with no prompt in that session. The ruling is recorded in the "How a report reaches disk" row of `docs/intent/lld-probes/lld-probes-design.md`, with PROBE-EDGE-026, PROBE-COV-017 and the reworded PROBE-RUN-005, 006, 008, 013 and 016; both prompts and the `LLD probes` rule in `AGENTS.md` were changed in the same commit as AD-179.
<!-- SECTION:FINAL_SUMMARY:END -->
