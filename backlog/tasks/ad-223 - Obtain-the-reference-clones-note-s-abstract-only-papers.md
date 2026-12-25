---
id: AD-223
title: Obtain the reference-clones note's abstract-only papers
status: Done
assignee: []
created_date: '2026-11-16'
updated_date: '2026-12-25T06:33:08Z'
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
performer: agent
agent_tier: moderate
effort: M
priority_set_by: agent
sessions:
  - agent: claude-code
    id: 7c0f265b-ac7e-4ca9-8361-438d90cc7643
    role: worked
    date: '2026-12-25'
  - agent: claude-code
    id: 7c0f265b-ac7e-4ca9-8361-438d90cc7643
    role: finished
    date: '2026-12-25'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Retrieve full text, from lawful open routes (arXiv pages): From Approval to Abuse (2610.22987), Measuring the Permission Gate (2604.04978), Stale Instruction Files Override the Code (2610.30571), Overeager Coding Agents (2605.18583), Authority Is Not a String / CapScope (2609.08371, DOI 10.1145/3843750.3843843), Deep Agentic Search (2608.01507), and the DL4Code 2026 paper RepoGuardBench (no link; via the DL4Code program page or its author). Then the agent can update the note's read states.

**Why it matters:** Firms up the security claims behind the deny rules and the no-subagent default.

**Why an agent:** a script can download every paper left (see the 2026-12-24 note)
<!-- SECTION:DESCRIPTION:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
2026-12-11: The developer supplied Authority Is Not a String (CapScope; the arXiv v1 copy). It was read in full, its row was updated, and it is off the "Worth retrieving manually" list. The 33-to-3 drop comes from scoping each sub-agent to its step, not from fixing capabilities before reading: a shared allowlist also fixed before reading let 33 through. The reader-subagent passage now cites it. The other papers in the description remain.

2026-12-24: The AD-533 trial found RepoGuardBench: its author, Daoyuan Li, keeps the paper in the GitHub repo DaoyuanLi2816/RepoGuardBench (https://github.com/DaoyuanLi2816/RepoGuardBench/blob/main/paper/main.pdf, marked as accepted at the DL4C workshop at ICML 2026). A script can download it from raw.githubusercontent.com, and the five other papers left are on arXiv, so an agent can read all six and no developer step remains.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Read the six papers left on the reference-clones note's list (five in full, Measuring the Permission Gate in part: its body, with the per-prompt appendices sampled) and updated their rows, the passages that cite them, the coverage ledger and the "Worth retrieving manually" list, now None. RepoGuardBench has a row for the first time.

The verdict is unchanged. What the full texts changed: From Approval to Abuse sought shell-command rules and tested no deny rule, so it now backs rejecting proposed allow-rules, not the Edit deny rule. Deep Agentic Search has no arm in which one agent greps for itself, so it shows that hand-offs lose answers, not that direct reading does better. Code comments, which the excludes cannot remove, and auto mode's classifier are now under residual risk.

Review also corrected the note's account of the Edit deny rule from Claude Code's docs: it covers some Bash writes, and where sandboxing is on it would block the refresh task. AD-211 now tests both.

Verified by checking each abstract's numbers against the body and tables. Other notes that record these papers as abstract only were left as they are.
<!-- SECTION:FINAL_SUMMARY:END -->
