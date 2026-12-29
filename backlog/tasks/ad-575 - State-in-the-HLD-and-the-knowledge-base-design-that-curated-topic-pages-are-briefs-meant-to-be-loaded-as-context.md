---
id: AD-575
title: >-
  State in the HLD and the knowledge-base design that curated topic pages are
  briefs meant to be loaded as context
status: To Do
assignee: []
created_date: '2026-12-28T19:53:40Z'
updated_date: '2026-12-28T19:53:49Z'
labels: []
milestone: m-8
dependencies: []
references:
  - docs/high-level-design.md
  - docs/intent/knowledge-base/knowledge-base-design.md
  - docs/prior-art/2026-12-25-coordination-practices-for-agents.md
  - AD-574
priority: medium
type: docs
ordinal: 146000
performer: agent
agent_tier: strong
effort: M
priority_set_by: agent
sessions:
  - agent: claude-code
    id: 5d1f59d7-5eeb-45e6-86e1-b98e5b50a95e
    role: created
    date: '2026-12-28'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The developer's intent, stated on 2026-12-28: the knowledge base's curated pages (the wiki, one page per topic) are meant to give a session the shared picture of a topic cheaply. Each sums up what the accumulated notes, cloned references and experiment results say, and is loaded as context for research, planning and development work.

The design doesn't say so yet. The HLD's knowledge-base section and the knowledge-base design define the knowledge base as all of `docs/`, each page with a `type` and a one-line `description`, which agents grep; the design's Problem is that an agent has no short summary of a page to read before deciding whether to read the whole of it. Neither says that some pages are briefs written to stand in for their sources as context. Walk the arrow from the HLD to state that purpose, and what it asks of such a page (kept current with its sources, found when its topic comes up, short enough to load).

The purpose can be stated before it is measured. AD-574 plans a trial of whether a session given a brief answers as well as one given its sources, for fewer tokens; the design names that trial as what would confirm the purpose or change it.

**Why it matters:** the intent now lives only in a session's conversation and a prior-art note's margin, and the docs-site work would otherwise be designed without it.

**Why an agent:** a design change walked through LID; the developer has stated the intent and reviews the wording at the design stop.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 The HLD's knowledge-base section and the knowledge-base design's Problem and Target Users say what curated topic pages are for, walked through LID, with any specs and tests the walk calls for
- [ ] #2 The Wiki rule in AGENTS.md agrees with what the design then says
- [ ] #3 The design names AD-574's trial as what would confirm or change the purpose
<!-- AC:END -->
