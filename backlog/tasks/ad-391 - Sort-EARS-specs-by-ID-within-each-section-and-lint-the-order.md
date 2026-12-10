---
id: AD-391
title: Sort EARS specs by ID within each section, and lint the order
status: To Do
assignee: []
created_date: '2026-11-30T13:43:14Z'
updated_date: '2026-12-09T01:10:13Z'
labels: []
milestone: m-6
dependencies: []
priority: low
type: chore
ordinal: 67000
performer: agent
agent_tier: moderate
effort: M
priority_set_by: agent
sessions:
  - agent: claude-code
    id: 70edc34e-2a3a-4ac7-9644-d1b762d9e41b
    role: created
    date: '2026-11-30'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Specs added over time were placed beside related ones rather than in ID order, so in the ten `*-specs.md` files under docs/intent/ a spec is hard to find by ID (in prior-art-search-specs.md, for one, PRIOR-PKG-026 sits among PKG-021/022 and PRIOR-SRC-010 after SRC-029). LID sets no rule on order: IDs are stable and found by grep. The developer wants each section sorted by ID, and the order kept by a check, so it does not drift back. Section headings, not position, carry any topic grouping a sort gives up.

Before writing the check, see whether lidc (pinned in mise.toml as lid-tooling) can enforce order, or has an issue for it; if not, record the idea in docs/tool-feedback/ for upstream as well as adding a local check. Do the reorder in a commit of its own, so a reviewer can confirm it only moves lines (sort the old and new files and compare).
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Within every section of every specs file under docs/intent/, spec lines are in ascending ID order
- [ ] #2 `mise run check` fails when a spec line is out of order within its section
- [ ] #3 The reorder changes no spec line, only line positions
<!-- AC:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
The upstream idea is already recorded, as enhancement (h) in docs/tool-feedback/lid-tooling.md (2026-12-08): lidc has no order check and no issue for one at 7b94ce2. It is held there until this task's local check has run; offering it upstream (a drafted issue, shown to the developer before filing) is part of this task.
<!-- SECTION:NOTES:END -->
