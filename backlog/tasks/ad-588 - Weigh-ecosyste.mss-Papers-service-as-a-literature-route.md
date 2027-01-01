---
id: AD-588
title: Weigh ecosyste.ms's Papers service as a literature route
status: To Do
assignee: []
created_date: '2027-01-01T18:23:10Z'
labels: []
milestone: m-3
dependencies: []
references:
  - https://papers.ecosyste.ms
  - skills/prior-art-search/references/sources.md
priority: low
type: spike
ordinal: 167000
performer: agent
agent_tier: moderate
effort: S
priority_set_by: agent
sessions:
  - agent: claude-code
    id: ac64b383-1890-476b-ac16-8ce8f64bea31
    role: created
    date: '2027-01-01'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
papers.ecosyste.ms maps scientific papers to the software projects they mention. Its API lists the papers that mention a package (/api/v1/projects/<ecosystem>/<name>/mentions) and the projects a paper mentions (/api/v1/papers/<doi>/mentions); it has no search by topic. The prior-art-search skill could use the first to show that a candidate is used in published research, and the second to find the tools behind a paper. Tried once on 2027-01-01: pytest returned papers by DOI. Weigh what it adds to OpenAlex on a few past searches, which ecosystems it covers, and how current it is. Its use counts toward the ecosyste.ms limit of 60 requests a run and is left out of searches for work (the design, Decisions rows on ecosyste.ms).
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 sources.md has a Papers tactic, or the design row on what ecosyste.ms is used for says why not, with what the trial searches showed
<!-- AC:END -->
