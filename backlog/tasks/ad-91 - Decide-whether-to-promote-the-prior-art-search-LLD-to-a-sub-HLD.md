---
id: AD-91
title: Decide whether to promote the prior-art-search LLD to a sub-HLD
status: To Do
assignee: []
created_date: '2026-11-16'
updated_date: '2026-12-20T13:22:23Z'
labels:
  - open-question
milestone: m-3
dependencies: []
references:
  - docs/intent/prior-art-search/prior-art-search-design.md:523
priority: medium
type: decision
performer: human
effort: S
priority_set_by: agent
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The prior-art-search LLD is about 115 KB, and the design says promoting it to a sub-HLD over child leaves (which renames every `PRIOR-` spec ID) is weighed when the next #157 script is designed. Decide before that design starts, since it changes where the new `PRIOR-SCR-` specs go. Done when the decision is recorded in the LLD's Decisions table.

**Why it matters:** Settles the doc structure before more harvester specs are added.

**Why the developer:** a structural choice about the design tree that renames every spec ID
<!-- SECTION:DESCRIPTION:END -->

## Comments

<!-- COMMENTS:BEGIN -->
author: 139287da-95d5-44f7-995d-1d29b28c6d8c
created: 2026-12-20T13:22:23Z

---

The prior-art-search LLD is now about 264 KB, up from the 115 KB this task's description gives, and over the Read tool's 256 KB limit. In the AD-99 slice every probe reader and reviewer had to read it in offset/limit chunks, and some read only the sections in scope. Its Access configuration bullet is a single line of several thousand characters.

---
<!-- COMMENTS:END -->
