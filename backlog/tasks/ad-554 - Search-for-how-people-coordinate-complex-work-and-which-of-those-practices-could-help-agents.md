---
id: AD-554
title: >-
  Search for how people coordinate complex work, and which of those practices
  could help agents
status: Done
assignee: []
created_date: '2026-12-25T05:33:42Z'
updated_date: '2026-12-29T14:27:20Z'
labels: []
milestone: m-5
dependencies: []
references:
  - docs/prior-art/2026-12-19-human-review-across-the-process.md
  - docs/prior-art/2026-12-23-following-loaded-instructions.md
  - docs/wiki/what-agents-follow.md
  - docs/prior-art/2026-12-25-coordination-practices-for-agents.md
priority: medium
type: search
ordinal: 149000
performer: agent
agent_tier: strong
effort: L
priority_set_by: agent
sessions:
  - agent: claude-code
    id: 619befc2-5358-407d-90e6-101eef663a4d
    role: created
    date: '2026-12-25'
  - agent: claude-code
    id: 5d1f59d7-5eeb-45e6-86e1-b98e5b50a95e
    role: finished
    date: '2026-12-29'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
People have tried many ways to let groups achieve what no one person could, and the developer expects some to help agents, which work differently but similarly enough. The notes here cover how people review agents work (docs/prior-art/2026-12-19-human-review-across-the-process.md) and what makes agents follow text (AD-400), not how people organise their own work. Run the prior-art-search skill, mainly its literature routes, organised by the failures seen here and not by discipline: a condition noticed but not acted on, information lost in a handoff, weak or non-independent checking, not stopping or escalating, dividing work badly, losing the shared picture, and lessons that do not carry over. Seed fields: aviation and surgical checklists, clinical handoff protocols, high-reliability organisations, mistake-proofing and stop-the-line in manufacturing, military intent and after-action review, and software team research. For each practice, ask what makes it work for people and whether that holds for agents: copies of one model share blind spots, a session starts fresh, and fatigue and status do not apply. Each is an idea to test here, not a proven fix.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 A prior-art note lists the practices by the failure they address, each with its evidence among people, failed replications included, tagged by what was read
- [x] #2 For each practice it says what it depends on, whether that holds for agents, and any direct evidence with agents
- [x] #3 It names the few worth testing first, each with a test this repo could run
- [x] #4 docs/wiki/what-agents-follow.md links the result
<!-- AC:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
A full-method prior-art search, mainly of the literature, saved as docs/prior-art/2026-12-25-coordination-practices-for-agents.md. Its verdict is findings: 23 practices people use against the seven failures, each with its evidence among people (failed replications and null results included), what it depends on, whether an agent has that, and the direct evidence with agents; six practices worth testing first, each with a test this repo could run; and a list not worth testing yet. Behind it are 124 papers, 5 read in full, 49 in part and 70 as an abstract, each row tagged with its read state, evidence strength and review status; five papers that could be read only as abstracts are listed for the developer to retrieve. docs/wiki/what-agents-follow.md links the note. Verified by a review loop of three waves, in which the figures, links, read states and counts were checked against the searchers' records, and two more waves on a passage the developer asked for at delivery (a curated brief per topic as the written counterpart of a shared mental model); the developer ruled on that passage's forks and on its last finding. Limits: the search stopped after its third snowball round while recommendations were still adding papers on agents, and the note lists the leads left; the papers on agents are nearly all 2026 preprints on other models. Follow-up tasks: AD-574 pre-registers a trial of curated briefs against their sources, and AD-575 states in the HLD and the knowledge-base design what curated topic pages are for.
<!-- SECTION:FINAL_SUMMARY:END -->
