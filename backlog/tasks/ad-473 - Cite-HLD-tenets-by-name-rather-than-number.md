---
id: AD-473
title: Cite HLD tenets by name rather than number
status: To Do
assignee: []
created_date: '2026-12-09T13:04:34Z'
labels:
  - loose-end
milestone: m-6
dependencies: []
references:
  - docs/high-level-design.md
priority: low
type: chore
ordinal: 101000
performer: agent
agent_tier: moderate
effort: M
priority_set_by: agent
sessions:
  - agent: claude-code
    id: 28c5b8f7-3f76-44ae-a330-56f12f652b5e
    role: created
    date: '2026-12-09'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The HLD orders its tenets by priority, so adding, removing or reordering one renumbers every citation: 52 lines in 19 files under docs/ cite a tenet by number (counted 2026-12-09), and AGENTS.md carries a rule to grep `tenet [0-9]` and fix them. LID's own skill cites tenets by their bold lead phrase instead. Citing by name removes the sweep, and a small test could check that each cited name still exists in the HLD. Done through LID: the HLD and AGENTS.md rule, the citations, and the test.

**Why it matters:** Removes a sweep across 19 files from every tenet change, and a rule from AGENTS.md.

**Why an agent:** mechanical rewrite plus a small test
<!-- SECTION:DESCRIPTION:END -->
