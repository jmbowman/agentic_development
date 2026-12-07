---
id: AD-456
title: >-
  Check whether backlog browser's idle CPU use is known upstream, and record
  tool feedback if not
status: Done
assignee: []
created_date: '2026-12-07T04:19:21Z'
updated_date: '2026-12-07T05:03:52Z'
labels:
  - loose-end
milestone: m-9
dependencies: []
priority: low
type: chore
ordinal: 97000
performer: agent
agent_tier: moderate
effort: S
priority_set_by: agent
sessions:
  - agent: claude-code
    id: bf521231-a1c2-4515-97d7-a144938e9938
    role: created
    date: '2026-12-06'
  - agent: claude-code
    id: 606d0ad7-fb5a-44b4-8b00-6fda1f507856
    role: worked
    date: '2026-12-06'
  - agent: claude-code
    id: 606d0ad7-fb5a-44b4-8b00-6fda1f507856
    role: finished
    date: '2026-12-07'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
On 2026-12-06 a `backlog browser` process on the developer laptop had run for 2 days 20 hours and averaged 62% of one core (`ps`), with nobody using the board. Keeping it open for querying is useful, so the cost matters. Check Backlog.md's CLI docs, changelog and issues for whether this is known or intended (a file watcher, for example), and whether this repo's own data causes it (many worktrees, `tmp/` contents). Not checked in that session.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 The cause is recorded: an entry in `docs/tool-feedback/backlog.md` with evidence, or a note in this task saying the behaviour is documented or caused by this repo's data, with the source.
<!-- AC:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
2026-12-06: reproduced with a headless Chromium tab on the board: 79 to 90% of a core while one tab is open, under 0.1% with none. Cause: the refetch loop in MrLesk/Backlog.md#1301 (open), triggered here by AD-164, AD-180 and AD-199, renamed on main with a day-only created_date while 24 local branches keep their old file names; reduced to one branch (ad-336-dependency-free), and that branch with the three files renamed stays idle. Recorded in docs/tool-feedback/backlog-md.md; the #1301 comment is added to AD-284 (drafting) and AD-285 (filing).

2026-12-07: only reduce.log and the server logs (EMFILE traces) were kept from the runs; the CPU and request counts in the entry were read from terminal output.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Cause found and recorded in docs/tool-feedback/backlog-md.md ("An open browser tab keeps the server busy when a branch holds a task under an older file name"). The CPU goes to a refetch loop between an open board tab and the server, already reported upstream as MrLesk/Backlog.md#1301 (open, no fix on main). In this repo it is triggered by AD-164, AD-180 and AD-199, renamed on main with a day-only created_date while 24 local branches keep their old file names; it is not caused by worktrees or tmp/ contents. Verified by running 1.57.4 with a headless Chromium tab: 79-92% of a core with the tab, under 0.1% without; 0% with check_active_branches false; reduced to one branch, which stays idle once its three files carry the current names. The new variant is queued as a #1301 comment in AD-284 (draft) and AD-285 (post). Two review waves: 3 fixes in wave 1, nothing in wave 2.
<!-- SECTION:FINAL_SUMMARY:END -->
