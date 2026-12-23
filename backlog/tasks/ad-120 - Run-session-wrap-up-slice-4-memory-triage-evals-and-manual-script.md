---
id: AD-120
title: Run session-wrap-up slice 4 memory-triage evals
status: Done
assignee: []
created_date: '2026-11-16'
updated_date: '2026-12-23T02:49:41Z'
labels:
  - spec
milestone: m-4
dependencies:
  - AD-119
references:
  - docs/intent/session-wrap-up/session-wrap-up-specs.md#Memory (slice 4)
  - evals/README.md
  - evals/session-wrap-up/latest-results.md
priority: medium
type: eval
performer: human
effort: M
priority_set_by: agent
sessions:
  - agent: claude-code
    id: 78b68029-f30e-4205-8371-668704c9f16f
    role: worked
    date: '2026-12-21'
  - agent: claude-code
    id: 78b68029-f30e-4205-8371-668704c9f16f
    role: finished
    date: '2026-12-22'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Run the eval cases of the memory triage slice 4 built: the eight `memory-*` cases in `evals/session-wrap-up/`, for the specs marked *(eval)* under "Memory (slice 4)", with `mise run eval`. Then paste the output for triage and the review log. Done when every case has a dated result.

The manual checks of the slice belong to other tasks: the memory scripts to AD-534, the steps AD-119 rewrote for items that cannot be applied to AD-138, and the memory half of "No stated memory location" to AD-128. The comments below that ask for manual steps are covered there.

**Why it matters:** Shows that a wrap-up proposes the right memory moves, merges and retirements. It does not show that confirming and applying them is safe: that waits on AD-534.

**Why the developer:** the developer runs paid evals
<!-- SECTION:DESCRIPTION:END -->

## Comments

<!-- COMMENTS:BEGIN -->
author: claude-code e2e1731d-b15d-4175-95c9-431107d67c7b
created: 2026-12-20T21:10:30Z

---

From AD-119 intent review wave 1 (finding FIT-3): the description lists the manual specs by ID and is short by WRAP-MEM-046, -048 and -049; name the section instead ("the specs marked *(manual)* under Memory (slice 4)"). Also run the manual script step for the reopened WRAP-COMMIT-001: a run whose only chosen item is a memory move updates the commit-message draft. Refresh or drop the stale line anchor in references (specs.md:258-264).

---

author: claude-code e2e1731d-b15d-4175-95c9-431107d67c7b
created: 2026-12-20T21:28:47Z

---

From AD-119 intent review wave 2 (finding FIT-1): also run the rewritten not-selectable steps of the manual script (step 7 of the confirmation script, and steps 1 to 3 of "Items that can't be applied"), which AD-119 changes when memory items become selectable.

---
<!-- COMMENTS:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Ran the eight memory eval cases; every case has a dated result in evals/session-wrap-up/latest-results.md, and the runs are rows Evals 1 to 8 of the 2026-12-21 and 2026-12-22 session-wrap-up review logs. On the final text (Evals 8), 15 of 16 runs passed whole, each case at least once; the other, of memory-verdicts, gave every entry the right verdict and missed on report layout and wording. The earlier runs led to fixes in SKILL.md, references/routing.md, WRAP-RUN-012, the new WRAP-RUN-032 and the graders, each reviewed in the AD-119 delivery loop. Known limits, logged and left by the developer's policy: a run now and then leaves out or misworks the status line, groups a move under its destination, or miscounts the kept entries. Six of the cases ran only once or twice on the final text. Not shown here: that confirming and applying memory items is safe, which waits on AD-534.
<!-- SECTION:FINAL_SUMMARY:END -->
