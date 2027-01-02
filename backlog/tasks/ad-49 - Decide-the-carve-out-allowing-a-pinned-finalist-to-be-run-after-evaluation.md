---
id: AD-49
title: Decide the carve-out allowing a pinned finalist to be run after evaluation
status: To Do
assignee: []
created_date: '2026-11-16'
updated_date: '2027-01-02T00:44:54Z'
labels:
  - issue
  - global
milestone: m-3
dependencies: []
references:
  - https://github.com/jmbowman/agentic_development/issues/196
  - docs/prior-art/2026-11-12-task-management-for-humans-and-agents.md
priority: medium
type: decision
performer: human
effort: S
priority_set_by: agent
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Issue #196 proposes a run test after step 9 for a full-method verdict that adopts or builds on a tool: run the finalist against the need's key scenarios in throwaway repos, recorded as verified by running. That needs a carve-out from the global rule never to install, build or run a candidate during evaluation: allow only the pinned released binary or package, after evaluation and before the note's review, in a sandbox. The #196 comment gives a recipe (npm pack plus sha256, bwrap with read-only root, tmpfs HOME, no network, throwaway repo outside the source tree, before/after snapshots) and evidence that a run overturned a source-verified claim for Backlog.md. The developer decides whether to allow it and under which sandbox rules; the global rule lives in the developer's global instructions.

**Why it matters:** Allows the evidence that has twice overturned a note's verdict.

**Why the developer:** changes a safety rule in the developer's global instructions
<!-- SECTION:DESCRIPTION:END -->

## Comments

<!-- COMMENTS:BEGIN -->
author: 715eed7d-e010-4b57-bb86-aeb1c165922e
created: 2027-01-02T00:44:54Z

---

Evidence from AD-585 (2027-01-01): the developer allowed APM and mise only to be run, in isolated scratch directories with their own home folder. The runs overturned routes the docs supported, including keeping LID loose through the object form, and changed what the note told AD-435 to do.

---
<!-- COMMENTS:END -->
