---
id: AD-448
title: Draft the mdBook tool-feedback entry for links to README.md
status: To Do
assignee: []
created_date: '2026-12-07T02:57:56Z'
labels:
  - tool-feedback
  - upstream
  - loose-end
milestone: m-9
dependencies: []
references:
  - docs/wiki/mdbook-graph-preprocessor.md
priority: low
type: upstream
performer: agent
agent_tier: fast
effort: S
priority_set_by: agent
sessions:
  - agent: claude-code
    id: ab0479fc-3bbf-43b2-bbc5-3fb2097448e8
    role: created
    date: '2026-12-06'
ordinal: 95000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
mdBook 0.5.4 renders a README.md chapter as index.html (its index preprocessor), but rewrites a link to README.md as README.html, because its link fix-up only swaps the extension (crates/mdbook-html/src/html/tree.rs:1127-1150 at 2ea30c0). Links to a README.md therefore break on the built site; this repo's docs/ has some (docs/wiki/mdbook-graph-preprocessor.md, Things to know). Check mdBook's issues and changelog first for whether this is known or intended. Then add docs/tool-feedback/mdbook.md with the evidence and a suggested fix (rewrite README.md links to index.html when the index preprocessor is on), and list it in docs/tool-feedback/README.md.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 docs/tool-feedback/mdbook.md records the problem with its evidence, or the task notes say why it is already raised or intended upstream
- [ ] #2 docs/tool-feedback/README.md lists the page
<!-- AC:END -->
