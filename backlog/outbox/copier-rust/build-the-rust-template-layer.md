---
title: Build the Rust template layer
status: To Do
assignee: []
created_date: '2026-12-16'
labels:
- loose-end
references:
- https://github.com/jmbowman/agentic_development/blob/main/docs/high-level-design.md
- https://github.com/jmbowman/agentic_development/blob/main/docs/intent/check-workflow/check-workflow-design.md
priority: medium
type: feature
performer: agent
agent_tier: strong
effort: L
external_blockers:
- copier-python/split-a-copier-base-layer-when-a-second-template-layer-is-ne
priority_set_by: agent
target: github.com/jmbowman/copier-rust
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Build copier-rust, the template layer for Rust projects, applied beside copier-agentic-base (which holds the language-agnostic baseline: hooks, mise base, CI stubs, the skills pin, the LID version gate, the task-tracker and knowledge-base wiring). Its first consumer is mdbook-wayfinding, a Rust mdBook preprocessor (jmbowman/agentic_development AD-453).

What and why: the layer carries Rust's own tooling at the strict baseline: clippy at its strictest practical level with named exceptions, rustfmt, the test runner, mise pins for the Rust toolchain and cargo tools Renovate updates, and the CI stub that calls agentic_development's reusable check workflow for Rust. It is declarative, like every template (no copier tasks, migrations or Jinja extensions), so the hosted Renovate app can run its updates. Start with its HLD and LLDs under LID, following the layer design in agentic_development's HLD (jmbowman/agentic_development AD-514) and copier-python's design as the pattern for a language layer.

Sources: https://github.com/jmbowman/agentic_development/blob/main/docs/high-level-design.md (Approach, Components, Key Design Decisions); the reusable check workflow's design, https://github.com/jmbowman/agentic_development/blob/main/docs/intent/check-workflow/check-workflow-design.md; copier-python's design docs.

Report back: the layer's first release tag, what the reusable check workflow needed for Rust (as a request to agentic_development if it needs a change), and anything in the base layer that didn't fit a Rust project. Releasing is the developer's call.

**Why it matters:** mdbook-wayfinding, and later Rust projects, start from the same baseline as Python ones.

**Why an agent:** a design-then-build slice following an existing layer's pattern

**Also waits on:** jmbowman/agentic_development AD-515 (the developer creates this repository).

**Filed by:** an agent session in agentic_development, 2026-12-16. The receiving repo sets its id and priority.
<!-- SECTION:DESCRIPTION:END -->
