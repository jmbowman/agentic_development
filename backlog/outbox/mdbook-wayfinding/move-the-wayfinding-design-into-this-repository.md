---
title: Move the wayfinding design and its specs into this repository
status: To Do
assignee: []
created_date: '2026-12-15'
labels:
- loose-end
references:
- https://github.com/jmbowman/agentic_development/blob/main/docs/intent/knowledge-base/wayfinding/wayfinding-design.md
- https://github.com/jmbowman/agentic_development/blob/main/docs/intent/knowledge-base/wayfinding/wayfinding-specs.md
- https://github.com/jmbowman/agentic_development/blob/main/docs/intent/knowledge-base/knowledge-base-design.md
priority: medium
type: chore
performer: agent
agent_tier: moderate
effort: S
priority_set_by: agent
target: github.com/jmbowman/mdbook-wayfinding
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
At the start of the mdbook-wayfinding build (jmbowman/agentic_development AD-453), move the preprocessor's design into this repository: the wayfinding LLD (https://github.com/jmbowman/agentic_development/blob/main/docs/intent/knowledge-base/wayfinding/wayfinding-design.md) and its specs, jmbowman/agentic_development KB-WAY-CFG-001 to KB-WAY-PERF-001 (https://github.com/jmbowman/agentic_development/blob/main/docs/intent/knowledge-base/wayfinding/wayfinding-specs.md). A spec lives in the repository whose tests are its evidence (https://github.com/jmbowman/agentic_development/blob/main/docs/intent/knowledge-base/knowledge-base-design.md, Where the pieces live), and this repository's tests will be. Keep the spec IDs unless this repository's LID setup needs another prefix, and give the design a parent node here. Done when the LLD and specs are committed here; report the commit and their paths back to agentic_development, whose jmbowman/agentic_development AD-508 then links the new home and removes its copy.

**Why it matters:** The specs can only be marked done where the tests that evidence them run.

**Why an agent:** A file move with link and front-matter fixes, at the start of a build session.

**Filed by:** an agent session in agentic_development, 2026-12-15. The receiving repo sets its id and priority.
<!-- SECTION:DESCRIPTION:END -->
