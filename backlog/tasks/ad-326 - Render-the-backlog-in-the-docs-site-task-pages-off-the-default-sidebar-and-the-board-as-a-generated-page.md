---
id: AD-326
title: >-
  Render the backlog in the docs site: task pages off the default sidebar, and
  the board as a generated page
status: To Do
assignee: []
created_date: '2026-11-18T12:55:00Z'
updated_date: '2026-12-14T03:20:48Z'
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
<!-- COMMENTS:END -->
