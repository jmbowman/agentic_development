---
id: AD-571
title: Hold trials of a data model as a spec to the safeguards for LID
status: To Do
assignee: []
created_date: '2026-12-27T23:45:34Z'
labels:
  - loose-end
milestone: m-5
dependencies: []
references:
  - AD-66
  - AD-90
  - AD-552
  - AD-555
  - https://github.com/jszmajda/lid/issues/28
  - https://github.com/jszmajda/lid/pull/120
priority: high
type: feature
ordinal: 152000
performer: agent
agent_tier: strong
effort: S
priority_set_by: agent
sessions:
  - agent: claude-code
    id: 619befc2-5358-407d-90e6-101eef663a4d
    role: created
    date: '2026-12-27'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
On 2026-12-25 the developer agreed to try a data model as the spec of a report format, in place of the prose that says the same, provided the trial does not cripple what is valuable in LID. Since then the search in AD-90 has rescoped AD-66 to the first use of a general record tool (AD-566), and AD-563 tries a schema as the format specification of the LLD probe reports. Neither carries the safeguards agreed then, so put them into both, or say in one why the other holds them.

What a trial must keep. (1) Intent apart from code: the model is a design file, changed at the intent stop and never to make code pass, and the example reports that test it are written from intent, not from the model. (2) Links: each rule in the model keeps an ID of its own that lidc can follow; a single EARS line for the whole model would hide which rule a test covers. (3) Reasons: they stay in the Decisions table, since a model says what and not why. (4) Questions: the edge audit and the blind readings run on the model as they do on EARS lines. (5) Open work: a rule not built yet still shows as open. (6) Judgment stays in EARS.

Why links and questions matter most: in the pilot of the LID cost study (three runs or fewer per cell), LID did well on unstated requirements mostly because it asked, and its documents helped where they linked two parts and hurt where they did not. It also cost 3.3 to 5.8 times a bare agent per change and showed the owner 5 to 12 times as many words. LID issue 28 names the missing force that would shrink a design as it grows.

The report rules of prior-art-search are 16 PRIOR-RPT specs, 948 words, with more held in other areas. The walk to LID 1.5 (AD-555) should come before a trial that compares before with after, so that LID does not change in the middle.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 AD-66 and AD-563 each carry the six safeguards, or name the task that holds them
- [ ] #2 A trial maps each existing rule to the part of the model that holds it, or keeps it as an EARS line with the reason, before any prose is deleted
- [ ] #3 A trial plants the same faults in the model and in the prose it replaces, and fresh reviewers must find at least as many in the model
- [ ] #4 A trial compares the words the developer reads, the review waves and the eval failures with those before, and says whether to extend, change or drop the approach and whether to raise it with LID; if a safeguard failed, the prose comes back
<!-- AC:END -->
