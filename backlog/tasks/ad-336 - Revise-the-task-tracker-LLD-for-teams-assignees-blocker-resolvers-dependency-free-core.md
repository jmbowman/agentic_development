---
id: AD-336
title: >-
  Revise the task-tracker LLD for teams: assignees, blocker resolvers,
  dependency-free core
status: Done
assignee: []
created_date: '2026-11-21T00:45:00Z'
updated_date: '2026-12-11T05:03:39Z'
labels: []
milestone: m-1
dependencies: []
priority: high
type: feature
ordinal: 26000
performer: agent
agent_tier: strong
effort: M
priority_set_by: agent
sessions:
  - agent: claude-code
    id: febc0a58-71fe-4ef9-b3c7-3cc6205db7f4
    role: created
    date: '2026-11-21'
  - agent: claude-code
    id: d5de0f02-d865-48c6-82a7-a60f7b5669eb
    role: worked
    date: '2026-11-23'
  - agent: claude-code
    id: a20b213e-9cc5-4bd1-8407-62658bae5e42
    role: worked
    date: '2026-11-25'
  - agent: claude-code
    id: d6ba4099-5780-4c99-ab21-c552eb23e7fa
    role: worked
    date: '2026-12-06'
  - agent: claude-code
    id: d6d9be4f-0b4a-455e-9680-287233bd92c5
    role: worked
    date: '2026-12-08'
  - agent: claude-code
    id: d6d9be4f-0b4a-455e-9680-287233bd92c5
    role: finished
    date: '2026-12-11'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
A review of the task-tracker specs for use by a team of several developers raised needs the LLD (docs/intent/task-tracker/task-tracker-design.md) does not meet. Settle them through LID (LLD, EARS, edge audit) before AD-5.2 builds the data layer and lint, so that slice is not rebuilt. (1) Several human assignees: the proposal is Backlog.md assignee on human tasks, next --assignee and --mine with the current person set in the per-machine settings, agent tasks never assigned, focus.yml staying one set of rulings for the repo. (2) Blockers in other trackers such as Jira, with no support built in: the proposal is <scheme>:<ref> blockers with gh: built in, and other schemes resolved by a command declared in a repo file that reads references on standard input and prints each state as JSON, under the same cache and fail-closed rules. (3) Adoption without dependencies: the proposal is that the tool parses the restricted YAML the format reference allows using only the standard library, after a quick search for vendorable pure-Python parsers, keeps the per-file rules in code, and needs jsonschema only for a repo schema.json, which also settles AD-26. (4) A Decisions row on why outbox drafts, not issues filed on the receiving repo, are the record of work for another repo (reviewed before leaving the repo, written offline, keeps the task keys, readable by readiness, room for private work, no particular forge; the cost is delivery latency). The developer rules on each proposal at the LLD stop.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 The LLD and specs cover assignees, blocker resolvers and the dependency policy, approved at their LID stops
- [x] #2 The LLD Decisions table has a row comparing outbox drafts with filing issues on the receiving repo
<!-- AC:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Proposal (3), the dependency-free core, is ruled and through its LID stops (LLD, EARS, edge audit, review wave): the tool vendors oneyaml (kept current by vendir and Renovate lock-file maintenance), declares no dependencies and has no lock file; every lint rule is in code; repo schema.json support is dropped (AD-353 parks custom per-repo rules). See the task-tracker LLD: Lint (Rules in code), Reading YAML, Commands and the Decisions rows. AD-354 implements it; AD-26 closed. Proposals (1) assignees, (2) blocker resolvers and (4) the outbox Decisions row remain.

Proposals (1) assignees and (4) the outbox Decisions row: LLD drafted, probed and ruled on 2026-11-25 (ten forks; review log 2026-11-25-task-tracker.md), with one HLD sentence; EARS drafted and awaiting review. Proposal (2) blocker resolvers: not designed; the developer chose a full prior-art search first, to start after planned improvements to the prior-art-search skill.

2026-11-25, later: assignees were widened to agent tasks (the supervising developer) and session records gained a supervisor, by the developer's ruling at the EARS stop. Edge audit run and its nine forks ruled; review wave run (review log 2026-11-25-task-tracker.md has all three rows; the LLD probe ruled nine forks plus one HLD sentence). Follow-ups: AD-364 (skill text), AD-365 (session wrap-up), notes on AD-5.2 and AD-5.3. Still open here: proposal (2), and two small forks from the review wave.

The two review-wave forks are ruled and applied (an agent asks before taking an assigned task from an unnarrowed queue; the user command needs no backlog). Proposal (2) remains.

Proposal (2), blocker resolvers: the full prior-art search ran on 2026-12-06 (docs/prior-art/2026-12-06-external-tracker-blockers.md). The developer stopped it after round 5, so its verdict is inconclusive. Its leading result is a blend: a reference form and a resolver interface of the task tool's own that keeps unreadable distinct and fails closed, with each scheme's back end replaceable per site; gh for GitHub (release inclusion would need the GitHub lookup extended with a release-containment check, read only in docs); existing CLIs for Jira and others, for sites that allow a token-based CLI (sites that allow a tracker only through an MCP server are AD-452's open lead). The interface's shape (batching, the answer set, who declares the command, caching) is left to the LID walk; the note's Verdict table lists what the prior art shows for each open point. Next: the developer rules on the verdict, and decides whether AD-452 (the open leads, including back ends reachable only through an MCP server) runs before the LID walk for proposal (2).

2026-12-08, proposal (2) designed. At intake the developer ruled: adopt the blend from docs/prior-art/2026-12-06-external-tracker-blockers.md (a reference form, a resolver interface of the task tool's own that keeps unreadable distinct and fails closed, a back end per scheme each machine can swap); walk the design now, with a path for answers an agent reads through an MCP server, and run AD-452 later; name back ends in the per-machine settings, never in a tracked file; make release inclusion expressible but not built (AD-461). The task-tracker LLD now has <scheme>:<ref> blockers in schemes the focus file declares (blocker_schemes), command back ends named in blocker_backends, the lookups and answer commands for agent-fetched answers, one cache (.cache/blockers.json, blocker_cache_hours), and the built-in GitHub lookup as the gh back end; specs TASK-LOOK, TASK-FILE-026 and 027, TASK-FOCUS-011 and 012, TASK-LINT-055 and 056, TASK-CMD-036 to 039, TASK-SKILL-052 to 060, with others revised; two HLD sentences widened. Builds: AD-5.2 (grammar, declarations, lint), AD-5.3 (lookup and commands), AD-463 (skill text), AD-364 (TASK-SKILL-004 and 034). Follow-ups: AD-461 (release inclusion), AD-462 (forge paths of more than three parts, backlogs outside git), AD-464 (probe findings on unchanged LLD text), AD-465 (a cache shared across worktrees), AD-466 (the brief marking an in-progress task that is no longer ready); AD-452 checks the design against what it finds. Review log: docs/review-log/2026-12-08-task-tracker.md.
<!-- SECTION:NOTES:END -->

## Comments

<!-- COMMENTS:BEGIN -->
author: a20b213e-9cc5-4bd1-8407-62658bae5e42
created: 2026-11-26T13:02:34Z

---

Proposal (2), blocker resolvers: options sketched on 2026-11-25, before any search. (A) A `<scheme>:<ref>` blocker such as `jira:PROJ-123` is resolved by a command the repo declares, which reads references on standard input and prints each state as JSON, under the `gh:` cache and fail-closed rules. Open point: where the repo declares it; `focus.yml` is already the file agents never edit, which matters because the tool would run the command. (B) The same protocol, with the command declared in the per-machine settings: no tracked file names a command to run, but every developer configures it and CI sees those blockers as unreadable. (C) Nothing built: a blocker in another tracker is a human task or a `defer_until` date. The developer chose a full prior-art search first. The search still needs two inputs from the developer: what they already know of or have dismissed, and the two or three most common uses (assumed so far: a task waiting on a Jira ticket, one waiting on another team's tracker, and CI running `check` with no credentials). Open Question 15 in the LLD (delivery by issue on a forge other than GitHub) waits on the same design.

---

author: d6ba4099-5780-4c99-ab21-c552eb23e7fa
created: 2026-12-07T05:32:04Z

---

Two inputs for the design walk, not in the 2026-12-06 note:
- **Maturity (checked 2026-12-06 from GitHub metadata).** Most candidates are 2026 projects with one regular contributor: fogcutter, jr, AngelMsger/jira-cli, pi-dispatch, shoal, onetaskgraph, stale-skips, issue-graph, todo-by and inkling. The mature back ends are gh, glab, ankitpokhrel/jira-cli (7 regular contributors since 2020), the Steampipe Jira plugin (8, company-backed), linear-cli (10), linearis (8), todocheck (9) and Bugwarrior (43). The note's design ideas mostly rest on long-established conventions anyway: git credential helpers, Docker credHelpers, client-go exec plugins, git-annex, Launchpad bug watches and OSLC.
- **Version ranges.** For a blocker on "a release at or above version X", check purl's companion "vers" version-range spec. This is unverified, from memory.

---
<!-- COMMENTS:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Proposal (2), blockers in other trackers, designed and approved at the delivery checkpoint on 2026-12-11; with proposals (1), (3) and (4) done earlier, the task is complete. The task-tracker LLD (Blocker lookup and the sections around it) and specs now cover <scheme>:<ref> blockers in schemes the focus file declares, command back ends named per machine (run only for a scheme with a usable url, which also gives the back end its site), answers an agent fetches through lookups and answer, and one blocker cache. Verified by eight review waves (one escalation, ruled patch), edge-case probes 5 to 10, decision-coverage checks 12 to 23 and a blind divergence probe (docs/review-log/2026-12-08-task-tracker.md); mise run check, tasks check and lid pass. Builds: AD-5.2, AD-5.3 (after AD-469, the developer's decision), AD-463, AD-364. Follow-ups: AD-461, AD-462, AD-464, AD-465, AD-466. Risk: nothing is built yet; AD-469's ruling may change protocol 1 before AD-5.3.
<!-- SECTION:FINAL_SUMMARY:END -->
