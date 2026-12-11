---
title: Revisit template-provided AGENTS.md fragments at the second consumer
status: To Do
assignee: []
created_date: '2026-11-16'
labels:
- open-question
references:
- copier-python:docs/intent/baseline-files/baseline-files-design.md:209
- copier-python:docs/high-level-design.md:38
priority: medium
type: decision
performer: human
effort: S
priority_set_by: agent
target: github.com/jmbowman/copier-python
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
copier-python renders no instruction file (LID's `/update-lid` owns it) and defers template-owned `AGENTS.md` fragments until a second consumer exists. Several agentic_development working rules were repeated by hand in each tooling repo's AGENTS.md. Commit-message drafting and the README re-read now reach rendered repos through the `delivery-loop` skill's always-loaded core and a step reference (agentic_development's docs/decisions/process-component.md, and the draft copier-python/load-the-delivery-loop-core-and-offer-the-checkpoint-cadence). What stays open here is repo-specific rules that aren't part of the shipped process, such as the public-content rule. Decide whether to provide fragments for those when the trigger fires. Done when the deferred item is decided.

**Why it matters:** Would stop working rules drifting between repos.

**Why the developer:** a design direction choice

**Also waits on (not tracked as a task):** A second template consumer exists

**Filed by:** an agent session in agentic_development, 2026-11-16. The receiving repo sets its id and priority.
<!-- SECTION:DESCRIPTION:END -->
