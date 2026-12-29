---
id: AD-126
title: Decide whether to filter which subagents get the notes question
status: To Do
assignee: []
created_date: '2026-11-16'
updated_date: '2026-12-29T19:11:17Z'
labels:
  - open-question
milestone: m-4
dependencies: []
references:
  - docs/intent/subagent-notes/subagent-notes-design.md:166
  - docs/intent/subagent-notes/subagent-notes-design.md:169
priority: medium
type: decision
performer: human
effort: S
priority_set_by: agent
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Every tracked subagent is asked the notes question, and one already asked isn't asked again after later work. The design defers an opt-out filter (skip agents with no tool calls, or a brief marker) until replies of `none` are shown to cost more than they save, and leaves re-asking after later work open. Gather the ratio of `none` replies from notes directories and decide. Done when recorded in the subagent-notes design.

**Why it matters:** Trims housekeeping turns and permission prompts if most replies are empty.

**Why the developer:** a cost-versus-value judgment

**Also waits on (not tracked as a task):** evidence on the cost of `none` replies
<!-- SECTION:DESCRIPTION:END -->

## Comments

<!-- COMMENTS:BEGIN -->
author: 5d1f59d7-5eeb-45e6-86e1-b98e5b50a95e
created: 2026-12-29T19:11:17Z

---

In the AD-554 session, 44 subagents were asked and none replied none. Each question cost the coordinating session about three further turns (the hook's request, the reply's hand-back and a second completion notice), over a hundred turns in all.

---
<!-- COMMENTS:END -->
