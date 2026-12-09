---
id: AD-254
title: Add the docs site to this repo so prior-art notes can be browsed
status: To Do
assignee: []
created_date: '2026-11-16'
updated_date: '2026-12-07T02:40:33Z'
labels:
  - issue
milestone: m-8
dependencies: []
references:
  - https://github.com/jmbowman/agentic_development/issues/54
  - docs/wiki/mdbook-graph-preprocessor.md
priority: medium
type: feature
performer: agent
agent_tier: moderate
effort: M
external_blockers:
- copier-python/wire-the-docs-site-pieces-into-the-template-mise-build-tasks
priority_set_by: agent
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Issue #54 task 5: build and publish the site for agentic_development docs (prior-art notes, intent, decisions) once the template setup exists. Add mise tasks and CI per the template. Enabling GitHub Pages in repo settings needs the developer. This repo's docs link to `README.md` files, which mdBook renders as `index.html` while rewriting the links to `README.html`, so those links break until the site or the docs deal with it (docs/wiki/mdbook-graph-preprocessor.md, Things to know). Done means docs/ renders as a site with search, linked from the README.

**Why it matters:** Notes become readable without opening raw files.

**Why an agent:** repo wiring following the template
<!-- SECTION:DESCRIPTION:END -->
