---
id: AD-461
title: Check whether a change is in a release, for release-inclusion blockers
status: To Do
assignee: []
created_date: '2026-12-08T23:33:50Z'
updated_date: '2026-12-09T01:20:58Z'
labels:
  - prior-art
dependencies:
  - AD-336
references:
  - docs/prior-art/2026-12-06-external-tracker-blockers.md#Verdict
priority: low
type: feature
ordinal: 99000
performer: agent
agent_tier: strong
effort: M
priority_set_by: agent
sessions:
  - agent: claude-code
    id: d6d9be4f-0b4a-455e-9680-287233bd92c5
    role: created
    date: '2026-12-08'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
AD-336 designed blockers in other trackers as <scheme>:<ref> references answered by a back end, and left the release-inclusion use (U3 in docs/prior-art/2026-12-06-external-tracker-blockers.md: a task waits on a change being included in a release of another package) as form only: a ref can name a release, but no back end answers it. For a package released on GitHub, the built-in lookup could compare a pull request's merge commit with the repo's release tags (git-released's find-release.ts:71-283 at 87114d6 is the model; whether gh can do this was read only in docs). For packages released elsewhere (PyPI, npm), no back end was found. For writing a version range in a ref, check purl's companion vers version-range spec (unverified). Why it matters: a task that waits on an upstream fix being released has no way to notice the release today. Why an agent: a design slice with sources named.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 The task-tracker LLD and specs say how a release-inclusion blocker is written and which back end answers it for a package released on GitHub
<!-- AC:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
For packages released outside GitHub (PyPI, npm), AD-452's search is the source of any back end; its acceptance criterion 2 says whether one was found.

From AD-336 review wave 5: a command back end reads its site from the scheme's declared url and answers unreadable when there is none, so a release-inclusion scheme (pypi-release:, say) needs a url in blocker_schemes for any command back end to answer it.
<!-- SECTION:NOTES:END -->
