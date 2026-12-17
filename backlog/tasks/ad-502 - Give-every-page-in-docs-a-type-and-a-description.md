---
id: AD-502
title: Give every page in docs/ a type and a description
status: To Do
assignee: []
created_date: '2026-12-15T04:44:21Z'
updated_date: '2026-12-15T05:26:00Z'
labels:
  - loose-end
milestone: m-8
dependencies:
  - AD-251
  - AD-258
  - AD-503
references:
  - docs/intent/knowledge-base/pages/pages-design.md
  - docs/intent/knowledge-base/pages/pages-specs.md
priority: medium
type: docs
ordinal: 113000
performer: agent
agent_tier: moderate
effort: M
priority_set_by: agent
sessions:
  - agent: claude-code
    id: e0dd7666-ec60-4d8b-8f57-a1be7081cb09
    role: created
    date: '2026-12-14'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
AD-251's knowledge-base design requires every docs/ page (other than the book's own docs/SUMMARY.md and data-folder files such as docs/review-log/'s daily tables, whose README.md is still a page) to carry an Open Knowledge Format type from the nine kinds and a one-sentence description (docs/intent/knowledge-base/pages/pages-design.md, Kinds and How pages gain their keys). Today 19 tracked pages carry frontmatter (LID's parent, prefix and node keys), besides the knowledge-base designs, and none has a type. Backfill them by the kinds table, choosing page by page where a folder holds more than one kind (docs/wiki/) or the table names no folder (docs/task-tracking-pilot.md). lidc 0.4.1's configured checks were tried with type and description on a design and a spec file and pass. No page is named index.md, log.md, CONTRIBUTING.md, LICENSE.md, CHANGELOG.md or SUMMARY.md (in any letter case, the book's own docs/SUMMARY.md aside) today; rename any added since. AD-254's site check turns missing keys into errors, so this lands first. It waits on the authoring rules file (AD-258) and the prior-art note template (AD-503), so pages written after the backfill gain the keys too.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Every docs/ page meets KB-PAGE-001 to KB-PAGE-006, KB-PAGE-013, KB-PAGE-016, KB-PAGE-018 to KB-PAGE-021 and KB-PAGE-022
- [ ] #2 mise run check passes
- [ ] #3 A pytest in tests/, run by mise run check, reads every bundle page's frontmatter (the records in docs/review-log/ left out, its README.md in) and cites the KB-PAGE specs it checks: KB-PAGE-001 to KB-PAGE-006, KB-PAGE-013, KB-PAGE-016, KB-PAGE-021 and KB-PAGE-022
<!-- AC:END -->
