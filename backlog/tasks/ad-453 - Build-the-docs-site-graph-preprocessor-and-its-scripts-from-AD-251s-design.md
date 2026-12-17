---
id: AD-453
title: Build mdbook-wayfinding and its scripts from AD-251's design
status: To Do
assignee: []
created_date: '2026-12-07T03:18:01Z'
updated_date: '2026-12-16T02:15:24Z'
labels:
  - loose-end
milestone: m-8
dependencies:
  - AD-251
  - AD-505
references:
  - docs/wiki/mdbook-graph-preprocessor.md
  - docs/prior-art/2026-12-09-useful-docs-site-graph-views.md
priority: medium
type: feature
ordinal: 97000
performer: agent
agent_tier: moderate
effort: L
priority_set_by: agent
sessions:
  - agent: claude-code
    id: ab0479fc-3bbf-43b2-bbc5-3fb2097448e8
    role: created
    date: '2026-12-06'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The AD-253 spike built a Rust mdBook preprocessor (backlinks, graph data, Pagefind filter markup) and the graph-view and hover-preview scripts, but its code stays in gitignored tmp/ as a local reference only, and no task builds them for real: AD-251 stops at EARS, and AD-254, AD-326 and the copier-python wiring draft assume a preprocessor to install. The views to build are those of AD-460's verdict (docs/prior-art/2026-12-09-useful-docs-site-graph-views.md) as AD-251 designs them: a docs-health page and a one-hop neighbourhood view over the preprocessor's own edges, a Related section combining those links with page-text similarity, and the hover previews; the spike's whole-site graph page isn't carried by default. Build them test-first from AD-251's EARS, with docs/wiki/mdbook-graph-preprocessor.md as the reference (its Things to know list the spike's known gaps, such as matching the graph marker only as HTML). First check that AD-251's LLD says where the source lives and how it is released; if not, settle that and log it.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 The preprocessor and scripts are built test-first against AD-251's EARS, with tests covering each spec
- [ ] #2 Where the source lives and how projects install it is recorded in the wayfinding LLD (docs/intent/knowledge-base/wayfinding/wayfinding-design.md)
- [ ] #3 The built preprocessor's Rust and the preview script's JavaScript are measured in lines against the docs-site note's re-rank trigger (a small preprocessor and a few hundred lines of JavaScript; docs/prior-art/2026-10-23-docs-site-search-and-graph-features.md), and the result is reported with the knowledge-base design's first Key Design Decision updated to match
<!-- AC:END -->

## Comments

<!-- COMMENTS:BEGIN -->
author: e0dd7666-ec60-4d8b-8f57-a1be7081cb09
created: 2026-12-15T04:45:14Z

---

AD-251's design is in docs/intent/knowledge-base/wayfinding/ (design and KB-WAY-* specs). The preprocessor is named mdbook-wayfinding and lives in a repository of its own, licensed MIT OR Apache-2.0, with prebuilt binaries for Linux and macOS (x86_64, arm64) and Windows (x86_64) installed through mise's github: backend. Creating that repository needs the developer. It also draws the frontmatter ribbon (mdbook-frontmatter-render is dropped), has an install subcommand for its preview script and stylesheet, and computes the Related section's text signal itself (TF-IDF cosine, Snowball stemming from a crate, the stop-words crate's NLTK lists, a pure-Rust maths library for logarithms; route from docs/prior-art/2026-12-14-related-pages-text-similarity.md). Before the first release, read the licences of the stop-word lists the stop-words crate bundles, which the note couldn't. The YAML parser is yours to choose against the LLD's Decisions row (YAML 1.2 core schema, duplicate-key rejection, positions); mdbook-structured-core has no licence file. A spec lives in the repo whose tests are its evidence (knowledge-base-design.md, Where the pieces live): when this build starts in the mdbook-wayfinding repository, move the wayfinding LLD and its KB-WAY specs there and mark them there as your tests cover them (outbox draft mdbook-wayfinding/move-the-wayfinding-design-into-this-repository); until then the specs stay here unmarked as your input. Among your tests, include one that runs Pagefind over a built page and confirms it reads the type filter from the hidden filter element marked data-pagefind-ignore (KB-WAY-OUT-001 rests on Pagefind still reading filters inside an ignored element).

---

author: e0dd7666-ec60-4d8b-8f57-a1be7081cb09
created: 2026-12-15T07:06:00Z

---

The build runs in a session rooted in the mdbook-wayfinding repository (the rule for work that spans repos), not in this repo. AC #2 is met by the wayfinding LLD wherever it then lives, its new home included. The move itself is the outbox draft mdbook-wayfinding/move-the-wayfinding-design-into-this-repository; this repo's side of it (linking the new home, removing the leaf, repointing links) is AD-508.

---

author: e0dd7666-ec60-4d8b-8f57-a1be7081cb09
created: 2026-12-15T07:12:44Z

---

Reword AC #3 to: The built preprocessor's Rust and the preview script's JavaScript are measured in lines against the docs-site note's re-rank trigger (a small preprocessor and a few hundred lines of JavaScript; docs/prior-art/2026-10-23-docs-site-search-and-graph-features.md), the build reports the figures back to this repo, and the session here that closes AD-453 updates the knowledge-base design's first Key Design Decision to match. AC #3's Key Design Decision update is made in this repo (docs/intent/knowledge-base/knowledge-base-design.md, Key Design Decisions, first bullet), from the figures the build reports, by the session that closes AD-453; the build session in mdbook-wayfinding doesn't edit this repo.

---

author: e0dd7666-ec60-4d8b-8f57-a1be7081cb09
created: 2026-12-16T02:15:24Z

---

Stemmer choice: frostem's author describes it as shipping the same Snowball stemmers as rust-stemmers, regenerated automatically from upstream Snowball's main branch, with a small Algorithm/Stemmer API close to rust-stemmers' (https://github.com/CurrySoftware/rust-stemmers/issues/27#issuecomment-5181574429, 2026-08-04, in rust-stemmers' open issue 'Please update to latest Snowball'). rust-stemmers' last release was 2019 (docs/prior-art/2026-12-14-related-pages-text-similarity.md). This favours frostem; pin it exactly, since its releases follow upstream algorithm changes and can change stems.

---
<!-- COMMENTS:END -->
