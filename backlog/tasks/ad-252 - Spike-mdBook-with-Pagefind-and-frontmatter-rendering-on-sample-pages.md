---
id: AD-252
title: Spike mdBook with Pagefind and frontmatter rendering on sample pages
status: Done
assignee: []
created_date: '2026-11-16'
updated_date: '2026-11-29T00:29:01Z'
labels:
  - issue
milestone: m-8
dependencies: []
references:
  - https://github.com/jmbowman/agentic_development/issues/54
  - docs/prior-art/2026-10-23-docs-site-search-and-graph-features.md#Verdict
  - >-
    docs/prior-art/2026-10-23-docs-site-search-and-graph-features.md#Limitations
    checked in source
priority: medium
type: spike
performer: agent
agent_tier: moderate
effort: M
priority_set_by: agent
sessions:
  - agent: claude-code
    id: c8e7e976-94d3-476a-8105-6b60df18c5b2
    role: worked
    date: '2026-11-28'
  - agent: claude-code
    id: c8e7e976-94d3-476a-8105-6b60df18c5b2
    role: finished
    date: '2026-11-28'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Issue #54 task 2: on a sample of IWE/OKF pages, try mdBook with a Pagefind theme override (built-in search disabled via [output.html.search] enable = false) and mdbook-frontmatter-render. Check how Pagefind's index refresh fits the mdbook serve loop. Report findings in a note. Agents search the Markdown directly, not Pagefind, per the 2026-10-25 comment.

**Why it matters:** Validates the verdict before wiring it into the template.

**Why an agent:** hands-on spike with a clear check list
<!-- SECTION:DESCRIPTION:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Spike run in tmp/mdbook-spike/ (gitignored): mdBook 0.5.4, Pagefind 1.6.0 Component UI, mdbook-frontmatter-render 0.1.1 on 11 sample pages. Checked in headless Chromium via Playwright, including a sub-path deploy and an edit during mdbook serve.

Findings written up as docs/wiki/mdbook-pagefind.md; prior-art note scenario 1 and could-not-verify item updated; README wiki line updated. Review wave 1 running.

Review waves 1-5 done (rows in docs/review-log/2026-11-28-docs-site.md); wave 5 accepted nothing. Fixes along the way also touched the prior-art install row and scenario 2, AD-251, AD-253, AD-257, AD-326 and the copier-python wiring draft. Developer ruled two forks: AD-257 waits on AD-253; AD-251 waits on AD-257.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Spiked mdBook 0.5.4 + Pagefind 1.6.0 (Component UI) + mdbook-frontmatter-render 0.1.1 on 11 sample pages and wrote the result up as docs/wiki/mdbook-pagefind.md: a working book.toml and four-place theme override, results per check, and caveats (first chapter, filters need a preprocessor, crate-only install, watcher and .gitignore traps). Key finding: Pagefind runs as a second mdBook output, so mdbook build and each mdbook serve rebuild refresh the index before the reload, with no wrapper script. Verified in headless Chromium via Playwright: search, sub-results, filters, a /<repo>/ sub-path, the 404 page at a nested missing URL, and an edit during serve searchable after the reload; mdBook claims checked in its source at v0.5.4. Downstream tasks updated to carry the findings and the developer rulings on ordering. Risks: not tried on macOS, Windows, arm64, a real GitHub Pages deploy or a whole docs/ tree; the frontmatter tool needs a Rust toolchain or cache in CI.
<!-- SECTION:FINAL_SUMMARY:END -->
