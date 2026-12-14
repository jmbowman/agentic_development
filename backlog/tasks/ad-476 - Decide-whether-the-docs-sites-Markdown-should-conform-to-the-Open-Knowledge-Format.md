---
id: AD-476
title: Decide which docs pages carry an Open Knowledge Format type
status: Done
assignee: []
created_date: '2026-12-09T13:55:36Z'
updated_date: '2026-12-14T03:20:33Z'
labels:
  - prior-art
milestone: m-8
dependencies: []
references:
  - docs/prior-art/2026-12-09-useful-docs-site-graph-views.md
  - docs/prior-art/2026-10-23-progressive-disclosure-knowledge-base.md
  - >-
    https://github.com/open-knowledge-format/open-knowledge-format/blob/main/SPEC.md
priority: medium
type: decision
ordinal: 99000
performer: human
effort: S
priority_set_by: agent
sessions:
  - agent: claude-code
    id: 786845d7-ef32-4b71-b4e6-122a29991978
    role: created
    date: '2026-12-09'
  - agent: claude-code
    id: 786845d7-ef32-4b71-b4e6-122a29991978
    role: finished
    date: '2026-12-13'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The developer asked whether the docs can be both an mdBook site and an Open Knowledge Format (OKF) bundle, and is open to it if they're compatible and OKF adds value. The AD-460 search (docs/prior-art/2026-12-09-useful-docs-site-graph-views.md, section OKF compatibility) read OKF v0.3, the current spec at open-knowledge-format/open-knowledge-format (the Google Cloud repository holding v0.2 is deprecated). Under v0.3 a Markdown file without frontmatter or without a type is simply not a concept and doesn't affect conformance, so SUMMARY.md and README.md landing pages stay as they are; conformance needs only that frontmatter parses as a YAML mapping and that any index.md or log.md follows OKF's format. With docs/ as the bundle root, the docs conform today, but in an empty sense: 17 of 135 pages carry frontmatter and none of it has a type (only LID's node, parent and prefix keys), so OKF tools would see no concepts. So the ruling is which pages get a type, and with what values: none (OKF's optional fields only, as the 2026-10-23 knowledge-base note chose), the arrow's kinds and knowledge pages, or every page. It decides what the docs site's views can draw on: the verdict shows each page's type as a shape and a group, taking it from frontmatter where present and otherwise from a path rule AD-251 settles (task files excepted: their frontmatter type is Backlog.md's task category, not an OKF type, so the path rule types them as tasks), and the health page can read stale_after, verified and status. Against wider adoption: the spec is six months old, on its third version, and may still break compatibility before 1.0.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 The ruling (which pages carry a type, and its values, or none) is recorded where AD-251's design will read it
<!-- AC:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
From the AD-460 review (wave 2, deferred here): per-folder OKF index.md listings would clash with mdBook in folders whose landing page is README.md, since mdBook renders README.md as index.html and warns when the folder also has an index.md (crates/mdbook-driver/src/builtin_preprocessors/index.rs at 3781f78). docs/tool-feedback, docs/review-log and docs/wiki/success-stories have README.md landing pages. A ruling that adds index.md listings needs to settle which of the two each folder keeps.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Ruled by the developer on 2026-12-13. No design document yet governs this, so the ruling is recorded here and carried into AD-251's design. (1) The OKF bundle is docs/, with backlog/ outside it. (2) docs/ pages carry an OKF type and a description in their frontmatter; AD-251 chooses the type values, named from the questions readers ask (the AD-460 note, verdict item 4), and none reuses Backlog.md's ten task categories (bug, chore, decision, docs, eval, feature, review, search, spike, upstream), so the two type fields never share a value. (3) OKF's index.md listings, log.md and okf_version are deferred until the spec settles; SUMMARY.md stays hand-curated. (4) Task pages join the docs site as pages generated at build time by a preprocessor (AD-326), not by moving backlog/ under docs/ or by a second site, so search covers them while OKF tools pointed at docs/ never see them. Basis: docs/prior-art/2026-12-09-useful-docs-site-graph-views.md (OKF compatibility), mdBook's handling of a chapter outside its source folder (mdBook 0.5.4, tried 2026-12-13: a SUMMARY.md link to ../backlog/t.md builds, but writes t.html outside the build folder and links the sidebar there; its loader assumes chapters are inside the book, crates/mdbook-driver/src/load.rs:116-118 at 3781f78, with a check that doesn't catch ../ paths), and OKF v0.3 §3.2 and §11.
<!-- SECTION:FINAL_SUMMARY:END -->
