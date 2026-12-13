---
id: AD-223
title: Obtain the reference-clones note's abstract-only papers
status: To Do
assignee: []
created_date: '2026-11-16'
updated_date: '2026-12-12T04:40:48Z'
labels:
  - prior-art
milestone: m-6
dependencies: []
references:
  - >-
    docs/prior-art/2026-11-06-agent-reference-clones.md#Worth retrieving
    manually
priority: low
type: chore
performer: human
effort: S
priority_set_by: agent
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Retrieve full text, from lawful open routes (arXiv pages): From Approval to Abuse (2610.22987), Measuring the Permission Gate (2604.04978), Stale Instruction Files Override the Code (2610.30571), Overeager Coding Agents (2605.18583), Authority Is Not a String / CapScope (2609.08371, DOI 10.1145/3843750.3843843), Deep Agentic Search (2608.01507), and the DL4Code 2026 paper RepoGuardBench (no link; via the DL4Code program page or its author). Then the agent can update the note's read states.

**Why it matters:** Firms up the security claims behind the deny rules and the no-subagent default.

**Why the developer:** obtaining papers is a human task
<!-- SECTION:DESCRIPTION:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
2026-12-11: The developer supplied Authority Is Not a String (CapScope; the arXiv v1 copy). It was read in full, its row was updated, and it is off the "Worth retrieving manually" list. The 33-to-3 drop comes from scoping each sub-agent to its step, not from fixing capabilities before reading: a shared allowlist also fixed before reading let 33 through. The reader-subagent passage now cites it. The other papers in the description remain.
<!-- SECTION:NOTES:END -->
