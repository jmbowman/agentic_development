---
id: AD-447
title: Say what an offline mise run test does with tests marked network
status: To Do
assignee: []
created_date: '2026-12-07T02:26:12Z'
updated_date: '2026-12-31T00:16:40Z'
labels: []
milestone: m-2
dependencies: []
priority: low
type: bug
ordinal: 96000
performer: agent
agent_tier: moderate
effort: S
priority_set_by: agent
sessions:
  - agent: claude-code
    id: bf521231-a1c2-4515-97d7-a144938e9938
    role: created
    date: '2026-12-06'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The repo-setup LLD says a local `mise run test` works offline once the skills have been installed once, but the `network` marker in `pyproject.toml` is documentation only: nothing deselects or skips those tests (for example the lock refresh tests that run `mise lock`), so offline they presumably fail. Found by the edge-case probe on the repo-setup LLD during AD-446; not caused by parallel runs, which deselect nothing either. Either make offline runs skip or deselect network tests, or correct the LLD claim.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 The repo-setup LLD states what an offline `mise run test` does with tests marked `network`, and a run without network behaves as it says
<!-- AC:END -->

## Comments

<!-- COMMENTS:BEGIN -->
author: bf521231-a1c2-4515-97d7-a144938e9938
created: 2026-12-07T04:19:25Z

---

`unshare -rn` is refused on the developer laptop (writing `/proc/self/uid_map` isn't permitted), so an offline run needs another way to cut the network.

---

author: 74fedf90-fc50-4ed3-b207-4e56020ec31c
created: 2026-12-31T00:16:40Z

---

AD-580 corrected the claim in the LLD: `mise run skills` works offline once the locked versions are cached, and the tests marked `network` need the network every time. The new package-install test is one of them. What remains is checking that an offline run behaves that way.

---
<!-- COMMENTS:END -->
