---
id: AD-184
title: >-
  Build the prompt builder that sets what each testable-design role sees
status: To Do
assignee: []
created_date: '2026-11-16'
labels:
  - prior-art
milestone: m-6
dependencies:
  - AD-141
  - AD-185
references:
  - >-
    docs/prior-art/2026-11-10-agentic-development-process-synthesis.md#6. Tests
    first
  - docs/decisions/test-first.md
priority: medium
type: feature
performer: agent
agent_tier: strong
effort: M
priority_set_by: agent
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The test-first decision (docs/decisions/test-first.md) runs slices that add tests and code as a testable design, then a test agent and an implementation agent in parallel, each seeing the EARS lines and the testable design and neither seeing the other's output; when tests must change after integration, a fresh test agent re-derives them from the specs. The procedure written in AD-185 defines the roles; its first slices may use briefs written by hand. Build the prompt builder that assembles each role's brief from the slice's files and enforces what it sees, with a leak check that refuses any brief in which withheld text survives (qikly's design, with a test that proves the check can fail). Implementer edits to tests are caught by the source-only re-run (AD-182), not by the builder. Done when the builder and its fixtures exist and each brief's size is recorded, so the cost per role can be compared across slices.

**Why it matters:** Independence by context has the clearest evidence among test-first effects, and briefs written by hand can leak.

**Why an agent:** script and dispatch prompts
<!-- SECTION:DESCRIPTION:END -->
