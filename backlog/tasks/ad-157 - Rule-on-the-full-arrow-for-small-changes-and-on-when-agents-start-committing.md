---
id: AD-157
title: Rule on the full arrow for small changes and on when agents start committing
status: Done
assignee: []
created_date: '2026-11-16'
updated_date: '2026-12-05T00:53:37Z'
labels:
  - open-question
milestone: m-6
dependencies: []
references:
  - >-
    docs/prior-art/2026-11-10-agentic-development-process-synthesis.md#Tensions
    and open questions for the developer
  - docs/decisions/commit-autonomy.md
priority: medium
type: decision
performer: human
effort: S
priority_set_by: agent
sessions:
  - agent: claude-code
    id: 2fa720f4-077d-48bd-951c-cea33604fab4
    role: finished
    date: '2026-12-04'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Synthesis Decisions 6 and 8. Decision 6: keep the rule that every change, including small fixes, walks the full arrow, and measure overhead by change size from the ledger. Decision 8: stay at commit rung 0 (developer commits) until the stage 6 and 8 checks and the ledger have run on several slices, then move to rung 1 with sealed messages. Both come with recommendations; the developer confirms or changes each.

**Why it matters:** Settles two standing policies the later slices assume.

**Why the developer:** policy on the developer's own commits and workflow
<!-- SECTION:DESCRIPTION:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Ruled on both. Decision 6: every change, small fixes included, keeps walking the full arrow, as AGENTS.md's LID section already says (bug fixes take no short-circuit); AD-415 reports overhead by change size from the ledger so the rule can be revisited. Decision 8: stay at rung 0 (the developer commits) until the test-property checks and the review ledger have run on several slices; the move to rung 1 (agent commits on a work branch with sealed messages) is the developer's ruling then, not a fixed threshold. Recorded in docs/decisions/commit-autonomy.md and linked from the HLD's Key Design Decisions. Cascade: AD-416 holds the rung-1 ruling, including whether the seal binds the tree the developer saw, and depends on AD-186 as a stand-in for slices having run; if it moves to rung 1 it creates the agent task for AGENTS.md's Commits rule and the request to change the machine-level instructions and guard outside this repo. AD-192 records the approval so it can carry a tree digest; AD-191 references the decision.
<!-- SECTION:FINAL_SUMMARY:END -->
