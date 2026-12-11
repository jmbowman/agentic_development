---
id: AD-380
title: Mark which dependents become ready in `tasks why`
status: To Do
assignee: []
created_date: '2026-11-30T12:56:30Z'
updated_date: '2026-12-11T03:40:53Z'
labels:
  - loose-end
milestone: m-1
dependencies: []
references:
  - docs/intent/task-tracker/task-tracker-design.md
priority: low
type: feature
ordinal: 60000
performer: agent
agent_tier: moderate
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
`mise run tasks -- why <ID>` lists every task the given one unblocks, whether directly, further down the chain, or through an outbox draft's `external_blockers`, without saying which. To find which tasks a change makes ready, reviewers had to read each dependent's `dependencies` and `external_blockers` by hand; five review subagents in AD-252's review loop did. Mark each dependent as direct or indirect, and say which would become ready if the task were done.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 `why` marks each unblocked task as direct or indirect
- [ ] #2 `why` says which dependents would become ready if the task were done, counting their other dependencies and external blockers
<!-- AC:END -->

## Comments

<!-- COMMENTS:BEGIN -->
author: a7d8c46c-9695-4332-8283-e8c02bc9c13b
created: 2026-12-02T11:29:17Z

---

When nothing depends on the task, `why` prints no line about dependents, so a reader can't tell none from a failure to list them (a reviewer in AD-397's review loop hesitated over this). Print an explicit "nothing waits on it" line.

---

author: 8cbde005-7c86-4e35-bfeb-6f6fc0fb2623
created: 2026-12-04T03:27:53Z

---

`why` prints no dependents line at all when nothing waits on a task, so a reader can't tell "none" from "not shown". Two reviewers in AD-179's waves had to grep the task files for the ID to be sure. A line such as "nothing waits on this" would settle it.

---

author: 2fa720f4-077d-48bd-951c-cea33604fab4
created: 2026-12-05T12:28:48Z

---

On a task that is Done, `why` lists none of its dependents (AD-142, AD-143 and AD-157 printed only their own line), and it never shows tasks that cite the task in prose or references. Review subagents grepped `dependencies:` blocks and task bodies by hand in every wave of the AD-141 to AD-157 loops.

---

author: ab0479fc-3bbf-43b2-bbc5-3fb2097448e8
created: 2026-12-09T01:02:59Z

---

In AD-253's review loop (2026-12-06 to 2026-12-08), three more review subagents had to work out by hand which of `why`'s dependents would actually become ready, since it lists indirect dependents and those behind outbox drafts alongside direct ones.

---

author: 55762320-b9ff-4b7d-9688-1e4c795eda1a
created: 2026-12-11T03:40:53Z

---

`why <ID>` also doesn't say whether the task itself is ready. Three reviewers in AD-372's slice 2 review loop (2026-12-10) worked that out by reading `dependencies` by hand or by checking for a missing "waits on" line. A condition stated only in a task's body, with no edge behind it (AD-488's "once greenfield repos have run…"), shows up nowhere in its output. Print an explicit ready or not-ready line for the task itself.

---
<!-- COMMENTS:END -->
