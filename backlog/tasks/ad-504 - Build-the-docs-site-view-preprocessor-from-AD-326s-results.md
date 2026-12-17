---
id: AD-504
title: Build the docs-site view preprocessor from AD-326's results
status: To Do
assignee: []
created_date: '2026-12-15T05:01:56Z'
updated_date: '2026-12-15T05:30:00Z'
labels: []
milestone: m-8
dependencies:
  - AD-326
priority: medium
type: feature
ordinal: 115000
performer: agent
agent_tier: strong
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
The knowledge-base site design (docs/intent/knowledge-base/site/site-design.md, Preprocessors and outputs) runs a view preprocessor first in every book, and marks no step optional (KB-SITE-003, KB-SITE-020), so neither the template wiring nor this repo's site (AD-254) can be built without it. AD-326 is a spike: it settles what the tool does and updates the designs, but builds nothing. Build it from AD-326's results and the generated-views note's verdict (docs/prior-art/2026-11-19-generated-views-over-markdown.md): it replaces `<!-- view: <name> -->` markers with allowlisted views, and generates the task pages and the board. What AD-251's design asks of it: each generated task page starts with a frontmatter block carrying type: task, the task's title as description, and its category under category (KB-PAGE-009); task pages and the board are the pages the book's health-exclude and related-exclude globs match (KB-SITE-025); each data folder's README.md shows its records through a view in which each record has its own anchor, and every body link from a page to a record file in a data folder is rewritten in the built book to that record's anchor in the folder's view, leaving the Markdown unchanged (pages design, data folders; site design, Data folders). It is pinned and installed as a prebuilt binary through mise, as the site design's Tools and installation section says.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Each spec AD-326's design gives the view preprocessor, and KB-PAGE-009, has a passing test
- [ ] #2 A page's link to a record file in docs/review-log/ resolves on the built site to that record's anchor in docs/review-log/README.md's view
- [ ] #3 Projects can install it through mise from a prebuilt binary
<!-- AC:END -->

## Comments

<!-- COMMENTS:BEGIN -->
author: e0dd7666-ec60-4d8b-8f57-a1be7081cb09
created: 2026-12-15T05:12:18Z

---

Also carries jmbowman/agentic_development KB-PAGE-023 and KB-PAGE-024 on the view side: each data folder's README.md shows its records through a generated view, and links from pages to a record's file are rewritten in the built site to the record's anchor in that view (docs/intent/knowledge-base/pages/pages-specs.md). If the tool is built outside this repo, those two specs and KB-PAGE-009 move with its design to the repo whose tests are their evidence (docs/intent/knowledge-base/knowledge-base-design.md, Where the pieces live).

---
<!-- COMMENTS:END -->
