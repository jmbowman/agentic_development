---
id: AD-340
title: Obtain the parallel-session note's abstract-only papers
status: To Do
assignee: []
created_date: '2026-11-22T00:15:00Z'
updated_date: '2026-12-24T05:49:08Z'
labels:
  - loose-end
milestone: m-6
dependencies: []
references:
  - docs/prior-art/2026-11-18-parallel-session-and-worktree-management.md
priority: low
type: chore
ordinal: 31000
performer: human
effort: S
priority_set_by: agent
sessions:
  - agent: claude-code
    id: d7b6ac42-ae0a-43d4-910b-471bd3b28ac7
    role: created
    date: '2026-11-21'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The note's "Worth retrieving manually" list has three papers read only as abstracts:
- Palantír (doi:10.1109/tse.2011.64), on whether workspace-awareness notices reduce conflicts;
- Fan-out (doi:10.1145/985692.985722), on how many agents one person can supervise;
- "Informed but Still Colliding": check whether its open Zenodo record (doi:10.5281/zenodo.23113537) includes the manuscript.

Lawfully obtain what's worth reading (author pages, a library, the ACM Digital Library, the authors) and drop it in inbox/.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 The supplied papers are in inbox/
- [ ] #2 The note's papers table and "Worth retrieving manually" list are updated
<!-- AC:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
2026-12-11: The developer supplied Palantír from a library visit. It was read in full, and the note was updated. Its row and the blend line now say what the experiment measured (detection and resolution of seeded conflicts) and that Clash implements only the same-file half. The entry is off the "Worth retrieving manually" list. "Informed but Still Colliding" remains, and still waits for its manuscript.

2026-12-24: The AD-533 trial found no copy of the "Informed but Still Colliding" manuscript, on arXiv or by web search; its Zenodo record still lists only the replication package.
<!-- SECTION:NOTES:END -->

## Comments

<!-- COMMENTS:BEGIN -->
author: d7b6ac42-ae0a-43d4-910b-471bd3b28ac7
created: 2026-11-22T02:19:00Z

---

2026-11-21: Fan-out (doi:10.1145/985692.985722) was supplied in inbox/, read in full, and added to the note's papers table; it's off the 'Worth retrieving manually' list. The 'Informed but Still Colliding' manuscript doesn't appear to be available yet. The developer plans to get Palantír from a library.

---
<!-- COMMENTS:END -->
