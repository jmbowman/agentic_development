---
id: AD-416
title: Rule on moving agents to commit rung 1
status: To Do
assignee: []
created_date: '2026-12-05T00:38:33Z'
updated_date: '2026-12-16T03:35:54Z'
labels: []
milestone: m-6
dependencies:
  - AD-181
  - AD-182
  - AD-163
  - AD-191
  - AD-192
  - AD-186
references:
  - docs/decisions/commit-autonomy.md
priority: low
type: decision
ordinal: 85000
performer: human
effort: S
priority_set_by: agent
sessions:
  - agent: claude-code
    id: 2fa720f4-077d-48bd-951c-cea33604fab4
    role: created
    date: '2026-12-04'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The commit-autonomy decision (docs/decisions/commit-autonomy.md) keeps the developer making every commit (rung 0) until the test-property checks and the review ledger have run on several slices, then leaves the move to rung 1 (an agent commits on a work branch with a message sealed from the developer's own prompt) to the developer's ruling rather than a fixed threshold. This task holds that ruling, including whether the seal binds the tree the developer saw as well as the message. Its dependencies are met when the checks are built, not when they have run on several slices; the dependency on AD-186 (the testable-design keep-or-drop ruling, made after its first slices have run under the checks) stands in for that, and the ruling waits for enough slices whatever the dependencies say. The ruling starts from a summary of what the checks and the ledger showed on the slices run so far. Done means the ruling recorded in docs/decisions/commit-autonomy.md and, if it moves agents to rung 1, an agent task created to update AGENTS.md's Commits rule here and to draft, as an outbox draft, the request to change the developer's machine-level agent instructions and git-state guard, which live outside this repo and forbid agent commits.
<!-- SECTION:DESCRIPTION:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
AD-486 moved AGENTS.md's Commits rule into skills/delivery-loop/rules/commits.md, the rule at rung 0. Moving this repo to rung 1 means excluding that file in claudeMdExcludes and stating the rung-1 rule in AGENTS.md.
<!-- SECTION:NOTES:END -->
