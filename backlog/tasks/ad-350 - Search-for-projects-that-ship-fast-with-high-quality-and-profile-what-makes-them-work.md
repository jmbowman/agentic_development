---
id: AD-350
title: >-
  Search for projects that ship fast with high quality, and profile what makes
  them work
status: Done
assignee: []
created_date: '2026-11-23T11:17:00Z'
updated_date: '2026-12-10T05:09:17Z'
labels: []
milestone: m-6
dependencies: []
references:
  - docs/wiki/success-stories/README.md
  - docs/wiki/success-stories/orca.md
  - docs/prior-art/2026-12-09-agentic-success-stories.md
priority: medium
type: search
ordinal: 41000
performer: agent
agent_tier: strong
effort: L
priority_set_by: agent
sessions:
  - agent: claude-code
    id: 27e13044-1d02-40c4-90d7-0134d1214b1d
    role: created
    date: '2026-11-23'
  - agent: claude-code
    id: f80bed8e-2f54-48ef-93c5-4a29ac4d5c23
    role: worked
    date: '2026-12-09'
  - agent: claude-code
    id: f80bed8e-2f54-48ef-93c5-4a29ac4d5c23
    role: finished
    date: '2026-12-10'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The developer wants to learn from projects that develop quickly without losing quality, especially with small teams or one developer, by profiling each in docs/wiki/success-stories/ and then finding the practices several share, to decide what to adopt first here and in the projects that use this repo's tooling. Orca is profiled (docs/wiki/success-stories/orca.md); mise ("moving fast and not breaking things") and, to a lesser extent, Backlog.md are named candidates. Run a focused search for more, using the prior-art-search skill's auditable method where it fits (sources logged, candidates classified, claims verified in each repository), then write a profile per selected project in the format docs/wiki/success-stories/README.md sets, and fill its Common threads section once there are three or more. Each practice that fits gets a task or an outbox draft, linked from the profile's Fit here table; the Orca profile's untaken rows are inputs too.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 docs/wiki/success-stories/ holds a profile for mise, Backlog.md and each project the search selects, each claim tagged by what it rests on and each number dated
- [x] #2 The README's Common threads section names the practices three or more profiled projects share, and which to adopt first
- [x] #3 Each practice judged to fit has a task or outbox draft linked from its profile
<!-- AC:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Searched GitHub, GitLab, the web and the literature (prior-art-search full method, findings verdict; note docs/prior-art/2026-12-09-agentic-success-stories.md) and profiled nine more authors or organizations in docs/wiki/success-stories/ (jdx, Backlog.md, Earendil, Kenn, Simon Willison, Adminer, Pagecord, Recursive AI, SpaceXSI's Grok Bot team), each claim cited to a pinned commit or a write-up and tagged by what it rests on, measures dated 2026-12-09. The README's Common threads name ten shared practices with the profiles counted, the instruction-file split, and the other recurring practices with reasons; it ranks thread 1 (repeated mistakes become checks: AD-412, AD-114) first, then reference testing (AD-479) and recorded slice demonstrations (AD-198). New tasks AD-478 to AD-481 and a copier-python outbox draft take up the practices that fit, linked from each Fit here table. Reviewed in three waves (35 findings: 18 accepted, 0 deferred, 17 rejected; loop stopped at wave 3). Limits: the forge search hit the ten-round cap while still adding candidates, so the profiles are a sample; open leads are listed in the note.
<!-- SECTION:FINAL_SUMMARY:END -->
