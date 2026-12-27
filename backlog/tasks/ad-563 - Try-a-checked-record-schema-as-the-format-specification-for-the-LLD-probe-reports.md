---
id: AD-563
title: >-
  Try a checked record schema as the format specification for the LLD probe
  reports
status: To Do
assignee: []
created_date: '2026-12-25T13:06:37Z'
labels: []
milestone: m-6
dependencies:
  - AD-566
  - AD-66
  - AD-163.1
references:
  - docs/prior-art/2026-12-25-report-and-record-validation.md
  - docs/intent/lld-probes/lld-probes-specs.md
priority: medium
type: feature
ordinal: 145000
performer: agent
agent_tier: strong
effort: M
priority_set_by: agent
sessions:
  - agent: claude-code
    id: 581f3e60-1a92-497f-a76b-e9b092bab173
    role: created
    date: '2026-12-25'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The search for a record validator and renderer (docs/prior-art/2026-12-25-report-and-record-validation.md) also asked whether the rules a script checks could serve as the specification of an output format, shorter and more exact than prose. No source was found that measured it, so it needs a trial here. The LLD probes are a small, real case: PROBE-EDGE-014 to -022, PROBE-COV-006 and PROBE-COV-009 to -014 say in sixteen prose requirements what two short reports hold. By the note, a schema states six of them whole and the form of eight more, and two (PROBE-EDGE-018 and PROBE-COV-013) are advice no schema holds. The probe reports are read by an agent today and checked by nothing. Open design question 3 of the note (how a design doc cites the rules: a generated table checked for staleness, a link to the rule file, or both) is for this trial to settle. This is the third use of the tool AD-566 builds, after the reports prior-art-search gives in the conversation (AD-66) and the review-log rows (AD-163.1). With three uses there is enough to say whether the general part is stable, and so whether it stays one source copied into each skill or becomes a shared package (open design question 2 of the note). The probes are prompt files in tools/lld-probes/ and not a skill, so they also show whether the tool serves a user that has no skill folder to copy it into.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 The two probe report formats are stated as record types with the tool AD-566 builds, and each of the sixteen specs is either replaced by a reference to the schema or kept as prose with the reason
- [ ] #2 The schema rejects a probe report with a missing part, a Kind outside path and claim, a Confidence on a path finding, and a row judged uncovered with no finding
- [ ] #3 A page or table generated from the schema shows the format to a reader, and a check fails when it is stale
- [ ] #4 The record of the trial says whether the specs got shorter, what was lost, and whether other design docs should do the same
- [ ] #5 The general tool's design records whether, after three uses, the shared part stays copied into each skill or becomes a package, and what each use made it change
<!-- AC:END -->
