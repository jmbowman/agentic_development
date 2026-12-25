---
title: Add Mermaid diagrams beside the prose of copier-python's own LLDs
status: To Do
assignee: []
created_date: '2026-11-16'
labels:
- prior-art
references:
- https://github.com/jmbowman/agentic_development/blob/main/docs/prior-art/2026-10-27-review-and-comprehension-burden.md#verdict
- https://github.com/jmbowman/agentic_development/blob/main/docs/intent/knowledge-base/pages/pages-design.md
- https://github.com/jmbowman/agentic_development/blob/main/docs/intent/knowledge-base/pages/pages-specs.md
priority: medium
type: feature
performer: agent
agent_tier: moderate
effort: M
external_blockers:
- copier-python/wire-the-docs-site-pieces-into-the-template-mise-build-tasks
priority_set_by: agent
target: github.com/jmbowman/copier-python
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Once the template renders the docs site, with mdbook-mermaid and merman's lint (the wiring draft, copier-python/wire-the-docs-site-pieces-into-the-template-mise-build-tasks, does that), add Mermaid diagrams to copier-python's own LLDs where they help the prose, following agentic_development's diagram guidance (https://github.com/jmbowman/agentic_development/blob/main/docs/intent/knowledge-base/pages/pages-design.md, Diagrams; jmbowman/agentic_development KB-PAGE-014): a diagram adds to the prose and never replaces it; a state diagram for a lifecycle, a sequence diagram with alt branches for a call chain with failure paths, a flowchart for the edges between components; drawn top-down with short labels, and nothing told by colour alone. Done when the LLDs with a lifecycle, a call chain with failure paths or component edges carry such a diagram, and copier-python's check passes on them.

**Why it matters:** In experiments, diagrams added to a requirements document's text improved comprehension; they weren't shown to save review time.

**Why an agent:** Diagram drafting from the LLDs' own text; the developer reviews

**Filed by:** an agent session in agentic_development, 2026-11-16. The receiving repo sets its id and priority.
<!-- SECTION:DESCRIPTION:END -->
