---
id: AD-172
title: Write the commit-message and PR-description skill
status: To Do
assignee: []
created_date: '2026-11-16'
updated_date: '2026-12-25T05:33:44Z'
labels:
  - spec
milestone: m-6
dependencies:
  - AD-171
  - AD-552
references:
  - docs/high-level-design.md:60
  - >-
    docs/prior-art/2026-11-10-agentic-development-process-synthesis.md#Build
    order
  - docs/high-level-design.md:59-60
  - README.md#Status
  - >-
    docs/prior-art/2026-11-10-agentic-development-process-synthesis.md#12.
    Commit, pull request and merge autonomy
  - AD-552
priority: high
type: feature
performer: agent
agent_tier: strong
effort: M
priority_set_by: agent
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
HLD planned component: a skill giving a clear style and detail calibrated for review that does not restate the diff, with linting only as a form check. It is the other half of the commit-form work in synthesis stage 12 (rung 0 now, sealed messages at rung 1 later). Done when a skill exists in skills/ through LID with evals, and the trial verdict on lint is wired in.

**Why it matters:** Better review-ready commit messages without restating diffs.

**Why an agent:** skill authoring through LID
<!-- SECTION:DESCRIPTION:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
2026-12-25: this is the first trial of the skill-authoring method (AD-552), chosen because the skill is new and small, so it tests authoring and not repair. Record what the method asks for, at least: how agents do without the skill, the mechanism chosen for each requirement, the words shipped, and the eval and review rounds it took to reach basic intent. Say in the final summary what the method got wrong. Raised to high for that reason.
<!-- SECTION:NOTES:END -->
