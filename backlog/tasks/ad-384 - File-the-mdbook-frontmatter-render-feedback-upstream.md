---
id: AD-384
title: File the mdbook-frontmatter-render feedback upstream
status: To Do
assignee: []
created_date: '2026-11-30T12:57:09Z'
updated_date: '2026-12-15T04:45:16Z'
labels:
  - tool-feedback
  - upstream
  - loose-end
milestone: m-9
dependencies:
  - AD-382
  - AD-254
references:
  - docs/tool-feedback/mdbook-frontmatter-render.md
priority: low
type: upstream
ordinal: 64000
performer: human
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
After approving the draft, and once the docs site works locally (AD-254), file each entry in `docs/tool-feedback/mdbook-frontmatter-render.md` on the repository it concerns: the release-binaries request on github.com/OptimalCNC/mdbook-frontmatter, and the missing license file of its dependency on github.com/OptimalCNC/mdbook-structured. This is an outward-facing action in the developer's name. Done when each entry is raised or marked why not, with its URL recorded on that page.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Each entry in docs/tool-feedback/mdbook-frontmatter-render.md is raised upstream or marked why not, with the issue link recorded
<!-- AC:END -->

## Comments

<!-- COMMENTS:BEGIN -->
author: e0dd7666-ec60-4d8b-8f57-a1be7081cb09
created: 2026-12-15T04:45:16Z

---

AD-251's design drops mdbook-frontmatter-render: mdbook-wayfinding draws the ribbon itself. Whether filing the feedback is still worth it is for whoever picks this up; the page-position setting matters less now.

---
<!-- COMMENTS:END -->
