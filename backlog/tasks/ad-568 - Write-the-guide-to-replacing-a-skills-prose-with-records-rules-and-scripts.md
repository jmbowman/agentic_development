---
id: AD-568
title: Write the guide to replacing a skill's prose with records, rules and scripts
status: To Do
assignee: []
created_date: '2026-12-27T05:33:07Z'
updated_date: '2026-12-27T05:41:37Z'
labels: []
milestone: m-6
dependencies:
  - AD-66
  - AD-163.1
references:
  - docs/prior-art/2026-12-25-report-and-record-validation.md
  - docs/wiki/what-agents-follow.md
  - AD-566
priority: medium
type: docs
ordinal: 149000
performer: agent
agent_tier: strong
effort: M
priority_set_by: agent
sessions:
  - agent: claude-code
    id: 581f3e60-1a92-497f-a76b-e9b092bab173
    role: created
    date: '2026-12-27'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The tool AD-566 builds is meant as the first of a toolbox of techniques for writing effective skills with little prose and compact specifications. A tool alone does not tell an author which sentences to move into it. The guide is a wiki page that sorts the sentences of a skill by what they state, and names the technique for each: a format or a closed list becomes a record type; something that follows from recorded facts becomes a computed rule; what to do next, given the current state, is printed by the script; a mechanical procedure is done by a script, as skills/prior-art-search/scripts/harvest.py does; and a judgment or a reason stays prose. It is written after the first two uses, so that it rests on what happened in them and not on the plan. The search behind the tool found nobody who had measured replacing prose with a schema, so the figures from the two uses are the evidence.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 A page in docs/wiki/ sorts the sentences of a skill by what they state and names the technique for each, with a worked example from each of the first two uses
- [ ] #2 It gives what the two uses measured: words removed from the skill, eval pass rate and tokens before and after, and where a technique did not help
- [ ] #3 It says what no script can check, so that an author does not take a passing check for a true report
- [ ] #4 docs/wiki/what-agents-follow.md links to it
<!-- AC:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
2026-12-27: AD-66 measures pass rate and tokens before and after, but no eval scores review-log rows, and AD-163.1 counts only the words removed. For its before and after, count how many hand-written rows in docs/review-log/ break a rule of the reference, and how many rendered ones do.
<!-- SECTION:NOTES:END -->
