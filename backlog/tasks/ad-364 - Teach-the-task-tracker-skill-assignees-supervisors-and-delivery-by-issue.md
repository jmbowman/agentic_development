---
id: AD-364
title: Teach the task-tracker skill assignees, supervisors and delivery by issue
status: To Do
assignee: []
created_date: '2026-11-25T18:49:55Z'
updated_date: '2026-12-11T05:28:49Z'
labels: []
milestone: m-1
dependencies:
  - AD-5.3
references:
  - docs/intent/task-tracker/task-tracker-design.md
  - docs/intent/task-tracker/task-tracker-specs.md
priority: medium
type: feature
ordinal: 53000
performer: agent
agent_tier: moderate
effort: M
priority_set_by: agent
sessions:
  - agent: claude-code
    id: a20b213e-9cc5-4bd1-8407-62658bae5e42
    role: created
    date: '2026-11-25'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The task-tracker design now covers several developers sharing a repo (AD-336): an assignee is the person who does a human task or supervises an agent task, session records carry a supervisor handle, agents learn the current user from the task tool and take work from the queue narrowed to that user, and a draft for a GitHub repo with no backlog is delivered by filing an issue. The skill text and its format reference still tell agents to leave assignee empty and describe one way of delivering a draft. Specs in scope: TASK-SKILL-004, TASK-SKILL-012, TASK-SKILL-017, TASK-SKILL-019, TASK-SKILL-034 to TASK-SKILL-044 and TASK-REPO-015. TASK-SKILL-035 and TASK-SKILL-044 are worded as skill-text rules because a test requires an eval case for every spec marked (eval); when this task adds the case, they become agent-behaviour specs with that marker, as the design's Testing section expects. The rules name the tool commands user and next --mine, which AD-5.3 builds. The handle form needs quoting in YAML, which the format reference must say. backlog/README.md lists the next options and needs the same update.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 The skill and its format reference state each rule the specs in scope give, and the structure tests that cite those specs pass
- [ ] #2 An eval case covers an agent taking up an unassigned agent task: it adds the current user as assignee and supervisor, and never its own name
- [ ] #3 The contract test assigns a task with the pinned Backlog.md and passes
- [ ] #4 backlog/README.md lists the next options for narrowing to a person and the user command, and the root README mentions team use and the per-machine user setting
<!-- AC:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
TASK-SKILL-004 now also covers the focus file's id_ledger key (AD-327's design); AD-421 adds that key to references/task-format.md. Mark TASK-SKILL-004 [x] only once both are in.

2026-12-08: TASK-SKILL-004 now also covers the four blocker forms and that a scheme other than gh must be declared in blocker_schemes (AD-336); this task writes that part of references/task-format.md, and 004 still waits only on AD-421. (AD-463 adds the back-end protocol to the same file under its own spec, TASK-SKILL-059.) TASK-SKILL-034 now covers delivery to a repo with no backlog on any tracker, checking first that a scheme can name the issue.

From AD-336 review wave 3: TASK-SKILL-017 tells agents to name this repo's files by URL in a draft, but nothing tells them how to name another repo's files in a task's or draft's references, and many entries use a <repo>:<path> shorthand that lint now rejects (AD-5.2 rewrites them). Decide whether to widen TASK-SKILL-017 to other repos' files, by URL.

From AD-336 review wave 4 (D3): when TASK-SKILL-034 files nothing because no scheme names the receiving repo's tracker, the deliverer should also tell the developer and show the blocker_schemes entry to add, as TASK-SKILL-052 does; add that clause when writing 034.

From AD-336 review wave 5 (D3): when writing TASK-SKILL-034, judge 'a scheme its focus file declares for that tracker' as TASK-SKILL-052 does (its url links to the tracker's site, or the developer confirms it), and widen 034 to say so.

From the AD-469 slice's review (wave 3). C1: when TASK-SKILL-034 files nothing because no scheme names the receiving repo's tracker and the deliverer shows the blocker_schemes entry to add (wave 4 D3 note above), that scheme is named as TASK-SKILL-061 says (a third-party project's tracker after its project); once 034 gains that clause, have 061 cite 034 too. C2: the format reference's blocker_schemes paragraph (TASK-SKILL-004's scheme part) should say in one sentence that a third-party project's tracker gets a scheme named after the project, since one machine's command serves a scheme name in every repo on it, so developers declaring schemes by hand follow the same convention.
<!-- SECTION:NOTES:END -->

## Comments

<!-- COMMENTS:BEGIN -->
author: a20b213e-9cc5-4bd1-8407-62658bae5e42
created: 2026-11-26T13:02:35Z

---

From AD-336's edge audit and review wave (2026-11-25). Forks left in TASK-SKILL-019 for this task's own edge audit: how an agent tells that the receiving repo has a backlog (a local clone, the forge, or asking the developer); who creates the receiving task (the delivering agent, or a session or person in that repo); and whether "each reference" means only the blockers of open tasks and drafts or every mention in the backlog. Two facts for the contract test (TASK-REPO-015), found by running Backlog.md 1.57.2: `task edit` moves custom keys below `ordinal`, so compare parsed values, not text; and `-a "@alex, sam"` trims the space after the comma, so "as typed" holds only for names with no spaces around them.

---
<!-- COMMENTS:END -->
