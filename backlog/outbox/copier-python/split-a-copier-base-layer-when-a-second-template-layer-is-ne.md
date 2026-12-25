---
title: Split the base concerns into copier-agentic-base
status: To Do
assignee: []
created_date: '2026-11-16'
labels:
- open-question
references:
- copier-python:docs/intent/baseline-files/baseline-files-design.md:210
- copier-python:docs/high-level-design.md:107
- https://github.com/jmbowman/agentic_development/issues/54
priority: medium
type: feature
performer: agent
agent_tier: strong
effort: L
priority_set_by: agent
target: github.com/jmbowman/copier-python
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
copier-python keeps base concerns (hooks, mise base, stubs, skills pin, session hook, LID version gate) until a second language or documentation layer needs them, then splits them out into a base layer and consumers move to two answers files. The trigger has come: agentic_development is adding copier-rust for its first Rust project, mdbook-wayfinding (jmbowman/agentic_development AD-453). Split the base concerns into the new repository copier-agentic-base, named for the agentic-development pieces it holds; the language layers keep plain names, since they will carry mostly language tooling. The base also takes the language-agnostic wiring agentic_development has designed since this draft: the links to the always-loaded rules that skills ship (delivery-loop's core and prior-art-search's trigger rule), the task-tracker wiring, and the knowledge-base site's book and checks (https://github.com/jmbowman/agentic_development/blob/main/docs/intent/knowledge-base/site/site-design.md). The system-level shape of the layers is designed in agentic_development's HLD by jmbowman/agentic_development AD-514; follow it, and report back where it doesn't fit copier-python's design. Done when the split is designed in copier-python's HLD and copier-agentic-base's, built and released, and copier-python consumes the base.

**Why it matters:** Lets the Rust layer, and any later layer, reuse the base without duplicating it.

**Why an agent:** a design-then-build slice now that a second layer is decided

**Also waits on:** jmbowman/agentic_development AD-514 (the layers' design) and AD-515 (the developer creates the copier-agentic-base repository).

**Filed by:** an agent session in agentic_development, 2026-11-16. The receiving repo sets its id and priority.
<!-- SECTION:DESCRIPTION:END -->
