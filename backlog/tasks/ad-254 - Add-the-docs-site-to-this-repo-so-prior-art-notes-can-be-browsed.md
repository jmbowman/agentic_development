---
id: AD-254
title: Add the docs site to this repo so prior-art notes can be browsed
status: To Do
assignee: []
created_date: '2026-11-16'
updated_date: '2026-12-15T07:05:59Z'
labels:
  - issue
milestone: m-8
dependencies:
  - AD-502
  - AD-504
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

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 A test in tests/, run by mise run check, cites KB-PAGE-017 and checks that the bundle page holding <!-- wayfinding: health --> carries type: reference
<!-- AC:END -->

## Comments

<!-- COMMENTS:BEGIN -->
author: e0dd7666-ec60-4d8b-8f57-a1be7081cb09
created: 2026-12-15T04:45:15Z

---

AD-251's site design (docs/intent/knowledge-base/site/, KB-SITE-*) is what this repo's book follows: docs/README.md as the first chapter (this repo has none yet), docs/review-log/ named as a data folder, mdbook-wayfinding's links to README pages repaired (which covers the broken review-log/README.md links). The check build errors on pages without type and description, so AD-502's backfill lands first.

---

author: e0dd7666-ec60-4d8b-8f57-a1be7081cb09
created: 2026-12-15T05:02:31Z

---

Two points from AD-251's review. (1) The KB-SITE specs constrain the book a template renders into a project; copier-python's tests are their evidence, and a spec lives in the repo whose tests are its evidence (docs/intent/knowledge-base/knowledge-base-design.md, Where the pieces live), so the site LLD and its specs move into copier-python's design tree when the template wiring starts and are marked there. This repo isn't a template consumer, so this task follows the site design, wherever it then lives, without marking any KB-SITE spec. (2) Give this repo's book a docs-health page: a chapter listed in SUMMARY.md, carrying type: reference (KB-PAGE-017), whose content holds the marker <!-- wayfinding: health -->, as the template's starting pages do (KB-SITE-028). The view preprocessor runs first in the book, so this waits on AD-504, which builds it.

---
<!-- COMMENTS:END -->
