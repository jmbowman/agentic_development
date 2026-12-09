---
id: AD-257
title: Decide after the docs-site spike whether to keep the mdBook blend
status: Done
assignee: []
created_date: '2026-11-16'
updated_date: '2026-12-09T00:45:42Z'
labels:
  - prior-art
milestone: m-8
dependencies:
  - AD-252
  - AD-253
references:
  - >-
    docs/prior-art/2026-10-23-docs-site-search-and-graph-features.md#Candidates
    and matrix
  - >-
    docs/prior-art/2026-10-23-docs-site-search-and-graph-features.md#Refresh
    trigger
  - docs/wiki/mdbook-graph-preprocessor.md
  - >-
    https://github.com/jmbowman/agentic_development/issues/54#issuecomment-7536223062
priority: medium
type: decision
performer: human
effort: S
priority_set_by: agent
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Read the spike results (AD-252 for search and frontmatter, AD-253 for the custom preprocessor's size) and choose between the verdict (mdBook + Pagefind + a small custom preprocessor for backlinks, graph and hover previews) and the runner-up (ProperDocs + MaterialX + plugins). The note says the verdict drops below the Python stack if the custom code grows past a small preprocessor and a few hundred lines of JavaScript. Also check the refresh triggers (Zensical module API, MkDocs 2.0, Material for MkDocs end of life, scraps live reload). AD-460's search for what makes a graph view useful may change the graph's design, and so the size of the custom code this choice weighs: decide now on the spike's figures, or wait for that search. Done when the choice is recorded in issue #54; AD-251's HLD then carries it.

**Why it matters:** Gates the template rollout.

**Why the developer:** Chooses between two ranked designs on cost judgment
<!-- SECTION:DESCRIPTION:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Ruled by the developer on 2026-12-08: keep the mdBook blend (mdBook + Pagefind + mdbook-frontmatter-render + a custom preprocessor). The AD-253 spike put the custom code at 257 lines of Rust and 145 of JavaScript, inside the re-rank threshold. Recorded in the prior-art note's Verdict (docs/prior-art/2026-10-23-docs-site-search-and-graph-features.md) and on issue #54: https://github.com/jmbowman/agentic_development/issues/54#issuecomment-7536223062. AD-460 may still change the graph view's design before AD-251.
<!-- SECTION:FINAL_SUMMARY:END -->
