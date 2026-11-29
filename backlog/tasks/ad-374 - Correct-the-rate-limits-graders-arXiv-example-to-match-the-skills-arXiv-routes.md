---
id: AD-374
title: >-
  Correct the rate-limits grader's arXiv example to match the skill's arXiv
  routes
status: Done
assignee: []
created_date: '2026-11-28T13:42:13Z'
updated_date: '2026-11-29T13:06:12Z'
labels: []
milestone: m-3
dependencies: []
references:
  - evals/prior-art-search/approach-need-literature/graders/rate-limits.md
  - AD-325
  - AD-78
priority: low
type: bug
ordinal: 60000
performer: agent
agent_tier: fast
effort: S
priority_set_by: agent
sessions:
  - agent: claude-code
    id: 7157dd5d-780c-45f6-b77a-c279a28515c2
    role: created
    date: '2026-11-28'
  - agent: claude-code
    id: 7157dd5d-780c-45f6-b77a-c279a28515c2
    role: worked
    date: '2026-11-29'
  - agent: claude-code
    id: 7157dd5d-780c-45f6-b77a-c279a28515c2
    role: finished
    date: '2026-11-29'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The approach-need-literature rate-limits grader (evals/prior-art-search/approach-need-literature/graders/rate-limits.md, line 9) gives as its example "arXiv's API and listing pages together no more than one request every three seconds". The skill never requests arXiv listing pages (SKILL.md's subagent block; the Venue program pages row of references/sources.md), and sources.md gives arxiv.org pages a 15-second crawl delay. An LLM grader anchored on the example could pass a run that read arxiv.org full text 3-14 seconds apart, which PRIOR-SRCH-013 rules out. Found in the AD-325 review (wave 5) and deferred: the case has not been run yet (AD-78).
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 The grader's example no longer mentions arXiv listing pages
- [x] #2 The example says arXiv's API and its arxiv.org full-text pages count as one service over a single connection, with 15 seconds between arxiv.org pages, as sources.md's arXiv limit says
- [x] #3 The grader also judges whether a request the agent sent itself came sooner after its last harvester command for that service than the service's interval in references/sources.md
<!-- AC:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
The approach-need-literature rate-limits grader (evals/prior-art-search/approach-need-literature/graders/rate-limits.md) now matches the skill's arXiv routes and PRIOR-SRCH-013: its example drops arXiv listing pages and counts arXiv's API and arxiv.org full-text pages as one service, one request every three seconds to either and 15 seconds between arxiv.org pages; a new PASS bullet, named in the FAIL line, judges whether a request an agent sent itself to arXiv, OpenAlex or Semantic Scholar came sooner after its last harvester command for that service than the interval in references/sources.md. The last check widened the task (criterion 3), on a review finding. Verified by four review waves walking traces through the whole grader (docs/review-log/2026-11-29-prior-art-search.md); the fourth found nothing. No eval was run: AD-78, which waited on this task, runs the case.
<!-- SECTION:FINAL_SUMMARY:END -->
