---
id: AD-381
title: Draft the Pagefind tool-feedback entry
status: To Do
assignee: []
created_date: '2026-11-30T12:56:56Z'
labels:
  - tool-feedback
  - upstream
  - loose-end
milestone: m-9
dependencies: []
references:
  - docs/wiki/mdbook-pagefind.md
priority: low
type: upstream
ordinal: 61000
performer: agent
agent_tier: fast
effort: S
priority_set_by: agent
sessions:
  - agent: claude-code
    id: c8e7e976-94d3-476a-8105-6b60df18c5b2
    role: created
    date: '2026-11-30'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
During the AD-252 spike, Pagefind 1.6.0's Component UI fell back to `/pagefind/` for its bundle on a site served under a sub-path. Its docs say the bundle path is detected from the script's location. But the bundle's `detectBundlePath` reads `document.currentScript`, which is null in the `type="module"` script the docs tell sites to use, so detection can't work there. Check Pagefind's issues and changelog first. If it isn't known or intended, add `docs/tool-feedback/pagefind.md` (where, what, evidence, suggested fix, not yet raised) and list it in `docs/tool-feedback/README.md`.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 `docs/tool-feedback/pagefind.md` records the finding with its evidence, or the task's notes say why it's known or intended upstream
- [ ] #2 `docs/tool-feedback/README.md` lists the page
<!-- AC:END -->
