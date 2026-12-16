---
id: AD-185
title: >-
  Write the testable-design procedure and its per-slice record and keep-or-drop
  rule
status: To Do
assignee: []
created_date: '2026-11-16'
updated_date: '2026-12-16T03:35:53Z'
labels:
  - prior-art
milestone: m-6
dependencies:
  - AD-141
references:
  - docs/decisions/test-first.md
  - >-
    docs/prior-art/2026-11-10-agentic-development-process-synthesis.md#6. Tests
    first
  - >-
    docs/prior-art/2026-11-10-agentic-development-process-synthesis.md#What to
    measure
priority: high
type: docs
performer: agent
agent_tier: strong
effort: M
priority_set_by: agent
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The test-first decision (docs/decisions/test-first.md) adopts a testable design, then parallel test and implementation agents, on real slices that add tests and code, without a formal trial first; its "What it obligates" list sets what this task writes. LID's skill is installed from upstream, so the procedure lives in this repo: the testable design's contents (entry point and signature, observable outcome, seams and fixtures per EARS ID, with a row for every EARS ID in the slice), how each parallel agent is kept from reading the other's output (a separate worktree starts from HEAD and lacks the slice's uncommitted specs and design, so a brief must carry them), how integration runs the baseline-red check and the tests and triages each failure, and how a spec gap walks back up the arrow. Add an `AGENTS.md` rule that points to it and update the delivery checkpoint's "write the tests, then the code". The rule says that, for slices using the procedure, it governs over LID's Phase 5 (`.claude/skills/linked-intent-dev/SKILL.md`, Phase 5, Tests first: "Write tests before the code that satisfies them"; "Do not proceed to code until tests exist and fail in the expected way"), its tests-first dispatch gate (Delegation discipline: "write failing tests first; do not proceed to code until they fail as expected") and over the `## LID` workflow line's "failing tests first → code", as the Checkpoints rule governs over "ambiguous spec readings go back to the user"; otherwise an implementer's brief would carry a gate it cannot meet. Until AD-181 and AD-182 exist, the procedure says how their properties are checked by hand. Also define, before the first slice uses it, what each slice records (tokens, wall-clock time, integration mismatches and their resolution, findings that escaped to later waves or evals), how many slices precede the keep-or-drop ruling, and the rule for that ruling. Done when the procedure, the rule and the record's definition are committed.

**Why it matters:** The first slice can't use the variant until the procedure exists, and a keep-or-drop rule written after the results would be fitted to them.

**Why an agent:** procedure and rule writing through LID; the developer reviews at the checkpoints
<!-- SECTION:DESCRIPTION:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
From AD-372's ruling (docs/decisions/process-component.md, Questions 1 and 5): the testable-design procedure stays this repo's rule while on trial, so write its change to the delivery checkpoint as a rule in this repo's AGENTS.md now. Once the checkpoint rule is in the shipped `delivery-loop` core (AD-486), the trial overrides it the Question 5 way: this repo excludes that rule file in its own claudeMdExcludes and states the trial form in full in its own instructions, rather than editing the shipped rule. The procedure moves into the skill only if its trial keeps it, by its own decision.

Under AD-486's delivery-loop skill, the core's rules/cadence.md holds the cadences whole, the delivery checkpoint's wording among them (DLV-LOOP-CAD-007, CAD-011). Overriding it the Question 5 way means excluding rules/cadence.md and stating the whole cadence, with the trial's form of the delivery checkpoint, in this repo's own instructions. The trial may bring a narrower route to the developer when it runs.

AD-486 moved the delivery checkpoint into the shipped core: skills/delivery-loop/rules/cadence.md (three checkpoints, Delivery). The trial form overrides it by listing that file in claudeMdExcludes and stating the cadence in full in AGENTS.md, not by editing the shipped file.
<!-- SECTION:NOTES:END -->
