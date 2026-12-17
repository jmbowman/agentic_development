---
id: AD-326
title: >-
  Render the backlog in the docs site: task pages off the default sidebar, and
  the board as a generated page
status: To Do
assignee: []
created_date: '2026-11-18T12:55:00Z'
updated_date: '2026-12-15T05:26:01Z'
labels: []
milestone: m-8
dependencies:
  - AD-252
  - AD-251
references:
  - docs/intent/task-tracker/task-tracker-design.md
  - docs/wiki/mdbook-pagefind.md
  - docs/prior-art/2026-10-23-docs-site-search-and-graph-features.md
  - docs/prior-art/2026-11-19-generated-views-over-markdown.md#Verdict
  - docs/wiki/mdbook-graph-preprocessor.md
  - docs/prior-art/2026-12-09-useful-docs-site-graph-views.md
priority: medium
type: spike
ordinal: 13000
performer: agent
agent_tier: strong
effort: M
priority_set_by: agent
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The task tracker computes its views on read (HLD tenet 10), so a board generated when the docs site is built needs no tracked or gitignored file, and custom views over the backlog can sit in the site's normal navigation. The backlog stays in backlog/, outside docs/: AD-476 ruled that task pages join the site as pages a preprocessor generates at build time, so site search covers them while the Open Knowledge Format bundle (docs/) never holds them, and mdBook doesn't serve a chapter outside its source folder: a SUMMARY.md link to ../backlog/ builds, but writes the page outside the build folder (mdBook 0.5.4, tried 2026-12-13). In the mdBook spikes, check: generated task pages (frontmatter shown or hidden as for notes) without hundreds of entries in the sidebar (a folded Backlog chapter, CSS, or a preprocessor that leaves them out of the navigation); the board as a preprocessor-generated page; how seiso and the link checkers treat task pages; and whether outbox drafts belong on the public site. The developer plans a preprocessor that generates useful views of task data for the site, the board among them, once the docs site is set up; the spike should find what it needs from the task tool, such as links relative to the site and a machine-readable output, rather than a second reader of the format. The generated-views search (docs/prior-art/2026-11-19-generated-views-over-markdown.md, Verdict) shapes that preprocessor as a small view tool: it uses mdBook 0.5's preprocessor protocol, replaces `<!-- view: <name> -->` markers with the output of named commands from an allowlist in its configuration (the task tool's views, and mq queries run with `--allow-read` limited to their folders and never `--allow-run`), never runs a command written in a page, and fails the build when a command exits non-zero or a page names a view that isn't in the allowlist. If AD-331 rules for tracked index pages, the same tool also needs `sync` and `check` modes that write the views into committed pages and fail prek and CI when one is stale. The docs site also runs a custom graph preprocessor (docs/wiki/mdbook-graph-preprocessor.md): the view preprocessor's order against it decides whether generated links reach the graph and backlinks, task pages kept as chapters would each become a graph node with a backlinks section, and whether the two belong in one preprocessor is for AD-251 to settle. Done when the spike's results say which of these work, and the docs-site and task-tracker designs are updated to match.
<!-- SECTION:DESCRIPTION:END -->

## Comments

<!-- COMMENTS:BEGIN -->
author: a83d57b3-ccde-4032-8a68-b0d049aa9a66
created: 2026-11-23T00:03:00Z

---

The task-tracker design's open item 13 (docs/intent/task-tracker/task-tracker-design.md:411) still says the generated-views note recommends a preprocessor "borrowing mdbook-cmdrun's marker". The note now recommends a small view tool that runs only an allowlist of views, with its own `<!-- view: <name> -->` marker, and never runs a command written in a page. Updating that design is part of this task's done criteria.

---

author: e0dd7666-ec60-4d8b-8f57-a1be7081cb09
created: 2026-12-15T04:45:15Z

---

AD-251's design fixes these for the view preprocessor: it runs before mdBook's index and links preprocessors (KB-SITE-003); each generated task page starts with a frontmatter block carrying type: task, a description from the task, and the task's category under a key other than type (KB-PAGE-009), plus its title; the book marks task as generated-only and excludes task pages and the board from the health lists and Related lists (KB-SITE-025). The board's own kind is yours to choose. The review log's daily files are a data folder (pages design): docs/review-log/README.md should show them through one of your views. The view preprocessor is pinned and installed by the same rule as the site's other tools (site design).

---

author: e0dd7666-ec60-4d8b-8f57-a1be7081cb09
created: 2026-12-15T05:02:45Z

---

From AD-251's review. (1) Links into a data folder: a page that refers to one record links to the record's file (docs/review-log/<date>-<component>.md), which works on GitHub and for agents, but mdBook copies no .md file that isn't a chapter, so the link breaks on the site. The view preprocessor gives each record its own id (anchor) in the folder's generated view, and rewrites each body link into a data folder, in the built book only, to that record's anchor in the folder's view (pages design, data folders; site design, Data folders). Design that here; AD-504 builds the tool. (2) When this task updates the task-tracker design for open item 13, also update docs/intent/task-tracker/task-tracker-design.md:36, whose example of moving the backlog "under docs/ so a docs site can render it" is a reason the knowledge-base design rules out (task pages are generated into the book, and backlog/ stays outside the docs/ bundle; knowledge-base-design.md, Key Design Decisions): pick another example, or drop it.

---

author: e0dd7666-ec60-4d8b-8f57-a1be7081cb09
created: 2026-12-15T05:26:01Z

---

From AD-251's second review. (1) Your results include the view preprocessor's LLD and EARS specs, in a named design segment, and say where the tool lives and how it is released. A spec lives in the repo whose tests are its evidence (docs/intent/knowledge-base/knowledge-base-design.md, Where the pieces live), so if the tool is built outside this repo, its specs go there, and KB-PAGE-009, KB-PAGE-023 and KB-PAGE-024 move with them. If it needs a new repository, create a performer: human task like AD-505 to create it, and make AD-504 depend on that task. (2) Correcting the earlier comment: each generated task page's frontmatter carries type: task, the task's title as description, and its category under category (KB-PAGE-009).

---
<!-- COMMENTS:END -->
