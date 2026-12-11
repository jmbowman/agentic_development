---
id: AD-175
title: Write review lenses as files with closed defect lists
status: To Do
assignee: []
created_date: '2026-11-16'
updated_date: '2026-12-10T13:24:07Z'
labels:
  - prior-art
milestone: m-6
dependencies:
  - AD-140
  - AD-372
  - AD-483
references:
  - >-
    docs/prior-art/2026-11-10-agentic-development-process-synthesis.md#9. Review
    waves and triage
  - >-
    docs/prior-art/2026-11-10-agentic-development-process-synthesis.md#4. Spec
    and plan review
  - docs/intent/lld-probes/lld-probes-design.md
priority: medium
type: feature
performer: agent
agent_tier: strong
effort: M
priority_set_by: agent
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Slice 6 part 1: lenses as files in the skills package, each a method with a closed defect list per phase: edge case (BMAD lens, MIT), verification gap, intent alignment, cold read, ease of human review (with brooks-lint's finding format and what-not-to-flag lists, severity left to triage). Done when the lens files exist, each stating its defect types, and the current review waves can use them.

**Why it matters:** Makes review lenses reusable, measurable and reviewable.

**Why an agent:** prompt and doc authoring
<!-- SECTION:DESCRIPTION:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
The LLD probes stay this repo's rule until AD-489 rules on their trial (docs/decisions/process-component.md, Question 1); a kept probe then moves into the `delivery-loop` skill. So the lens files here may borrow from tools/lld-probes/, but don't move, package or ship those prompts; the 2026-12-03 comment is superseded on that point.
<!-- SECTION:NOTES:END -->

## Comments

<!-- COMMENTS:BEGIN -->
author: claude-code
created: 2026-12-03T05:22:37Z

---

AD-179 wrote the edge-case lens as `tools/lld-probes/edge-case-probe.md`, a repo-local prompt for LID walks here (design: `docs/intent/lld-probes/lld-probes-design.md`). The edge-case part of this task is moving or packaging that file as a lens, not writing one, and it settles that LLD's first open question (whether the prompts move into the skills package and what consumer walks then run). The decision-coverage prompt beside it is a candidate lens too.

---

author: claude-code
created: 2026-12-03T13:45:09Z

---

This task's design must also settle how much of the run procedure stays in the always-loaded `LLD probes` rule in `AGENTS.md` (902 of its 4,951 words on 2026-12-03) and how much moves to a file a session opens when it dispatches a probe: the brief contents, retry cases, record naming and ruling options are used only then (AD-179 delivery wave 2).

---
<!-- COMMENTS:END -->
