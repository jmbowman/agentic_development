---
id: AD-579
title: >-
  Decide whether the user agent of the prior-art search should name this repo
  and its owner
status: To Do
assignee: []
created_date: '2026-12-30T00:22:26Z'
labels:
  - loose-end
milestone: m-5
dependencies: []
priority: low
type: decision
ordinal: 158000
performer: human
effort: S
priority_set_by: agent
sessions:
  - agent: claude-code
    id: 45004644-dea7-446b-aef6-ab7f3231680d
    role: created
    date: '2026-12-29'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The rules block in skills/prior-art-search/SKILL.md, and the user-agent paragraph of references/sources.md, tell searchers to send a user agent holding the web address of this repo, which includes the handle of its owner. The built-in instructions of Claude Code forbid putting the name or project of the user in requests to outside services unless the user asks. On 2026-12-25 one searcher followed the second and sent only `prior-art-search agent skill`; no service refused it. The skill also ships to other repos, whose users did not choose the address. Options: keep the address, since some services ask automated clients for a contact; drop it from the default; or make it a setting. Until this is ruled on, searchers will differ in what they send.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 The prior-art-search design records the ruling, and the skill text agrees with it, or a task to change the text exists
<!-- AC:END -->
