---
id: AD-408
title: >-
  Have the session wrap-up sort what a session left in tmp/ before its worktree
  is deleted
status: In Progress
assignee: []
created_date: '2026-12-04T03:27:14Z'
updated_date: '2026-12-18T12:52:58Z'
labels: []
milestone: m-4
dependencies: []
parent_task_id: AD-517
priority: medium
type: feature
ordinal: 80000
performer: agent
agent_tier: moderate
effort: M
priority_set_by: agent
sessions:
  - agent: claude-code
    id: 4ffcb5e0-fe9a-4a23-ba22-c7d80c0b4ffb
    role: created
    date: '2026-12-03'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Deleting an Orca worktree (or any worktree) removes its gitignored files, and tmp/ is where sessions here leave scratch work: reference clones, review-wave snapshots and decision logs, scratch scripts. Orca's Delete dialog lists all of tmp/ as one entry, so the developer can't tell from it what inside is worth keeping, and the main checkout's tmp/ has the same problem (63 entries on 2026-12-03). The wrap-up is the natural point to sort it: list what the session left in tmp/, classify each item as regenerable (a clone of a public repo at a known revision), summarised elsewhere (review-wave records whose rows are in docs/review-log/), or worth keeping, and propose moving only the last group somewhere durable, under its usual approval steps.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 At wrap-up, the report lists each item the session left in tmp/ with its class (regenerable, summarised elsewhere, worth keeping) and the reason
- [ ] #2 Items worth keeping are proposed as approved moves to a named durable location; nothing is moved or deleted without the developer confirming it
<!-- AC:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Delivered by AD-517's slice (2026-12-17/18): LLD and specs (slice 7, Review in the diff; WRAP-SHIP, WRAP-SCR, WRAP-COMMIT, WRAP-GATE-050/052, WRAP-RUN-031), skill text (SKILL.md steps 0, 3, 5, 9, 10, 11; references/routing.md Shipped rules; references/tasks.md), seven new eval cases and rewritten manual scripts. Intent loop 4 waves, delivery loop 7 waves (escalated once, ruled patch). The acceptance criteria wait on the runs in AD-525.
<!-- SECTION:NOTES:END -->

## Comments

<!-- COMMENTS:BEGIN -->
author: 512ecee3-2455-4dfa-bddf-f12bf30485b7
created: 2026-12-17T05:13:00Z

---

From the AD-513 session (2026-12-17): the durable home for what is worth keeping is the main checkout's tmp/, under the same path. A component's tmp/review-waves/<component>/decisions.md there may already hold earlier slices, so the slice's section is appended rather than the file replaced, and wave folders are copied only where the name is free. Copy, compare, then delete from the worktree. commit-message.md stays, since the developer commits from the worktree.

---
<!-- COMMENTS:END -->
