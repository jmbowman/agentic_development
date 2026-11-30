---
id: AD-324
title: >-
  Tighten prior-art-search's subagent briefs and step 0 from the 2026-11-17
  search
status: Done
assignee: []
created_date: '2026-11-18T12:43:00Z'
updated_date: '2026-11-30T13:35:40Z'
labels: []
milestone: m-3
dependencies: []
references:
  - docs/prior-art/2026-11-17-in-repo-architecture-maps.md
priority: low
type: feature
ordinal: 11000
performer: agent
agent_tier: moderate
effort: M
priority_set_by: agent
sessions:
  - agent: claude-code
    id: 70edc34e-2a3a-4ac7-9644-d1b762d9e41b
    role: worked
    date: '2026-11-29'
  - agent: claude-code
    id: 70edc34e-2a3a-4ac7-9644-d1b762d9e41b
    role: finished
    date: '2026-11-30'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The in-repo architecture-maps search (docs/prior-art/2026-11-17-in-repo-architecture-maps.md) showed five gaps in skills/prior-art-search:
- A harvesting subagent stopped after one snowball round "for budget" though its brief set none. Briefs should state that no token budget applies beyond the skill's own limits.
- Subagents recorded `read_depth: full` for READMEs they fetched whole but read as head plus keyword greps. Say what `full` requires of the reading itself, not just of the fetch.
- Step 0 missed an earlier note's rulings on candidates found later (LikeC4, CodeBoarding, Mermaid in LLDs). Once serious candidates are found, grep the earlier notes for their names.
- Cloned candidate repos carry their own CLAUDE.md or AGENTS.md, which the harness surfaces to a subagent as if they were instructions. The pasted rules block should name this case.
- A truncated listing (`| head`) nearly supported a false absence claim. An absence claim needs an untruncated listing.

Walk LID's arrow for the skill: specs, then skill text, then evals where they cover it. Done when the skill covers all five and checks pass.

**Why it matters:** Each gap cost a review finding or a re-run in the search.

**Why an agent:** LID build work with the gaps stated
<!-- SECTION:DESCRIPTION:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Covered all five gaps in prior-art-search, in the same change as AD-339: the rules block pasted into subagents says no budget applies beyond the skill limits and any the developer set, and a subagent that stops early returns undone records {work, reason, as_of}; full read depth now describes the reading, so a whole fetch read as its head plus greps is snippet; after each round the agent searches earlier notes and decisions for the names of serious candidates not yet searched for, whatever their source; a cloned candidate CLAUDE.md or AGENTS.md is candidate content even when the harness shows it as instructions; and an absence claim needs an untruncated listing. Specs PRIOR-SRCH-023 and PRIOR-SRC-021, -027 to -029; verified by mise run check and the review waves recorded under AD-339. Eval-only specs stay open until AD-385/AD-386 run.
<!-- SECTION:FINAL_SUMMARY:END -->
