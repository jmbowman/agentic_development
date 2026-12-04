---
id: AD-404
title: Add seeded cases for the LLD probe prompts to the reviewer eval corpus
status: To Do
assignee: []
created_date: '2026-12-03T05:22:14Z'
labels: []
milestone: m-6
dependencies:
  - AD-166
priority: low
type: eval
ordinal: 76000
references:
  - docs/intent/lld-probes/lld-probes-design.md
performer: agent
agent_tier: strong
effort: M
priority_set_by: agent
sessions:
  - agent: claude-code
    id: 8cbde005-7c86-4e35-bfeb-6f6fc0fb2623
    role: created
    date: '2026-12-03'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The two LLD probe prompts (`tools/lld-probes/edge-case-probe.md` and `tools/lld-probes/decision-coverage.md`, design in `docs/intent/lld-probes/lld-probes-design.md`) have structure tests only: nothing measures what a subagent finds when it follows one, so a change to a prompt can only be judged from the review log after it has been used. Add seeded cases to the reviewer eval corpus (AD-166): LLDs with known unhandled paths and false claims for the edge-case probe, and LLD and spec pairs with known uncovered and contradicted Decisions rows for the coverage check, with clean cases for the false-alarm rate. The LLD lists this under Open Questions.

One case to seed for the coverage check: a Decisions row whose Chosen cell has a part that no listed alternative differs on, with no spec for that part. The expected verdict is `uncovered` (AD-179's delivery review, where the first reader took that reading and a reviewer showed the prompt can be read the other way). If readers split, add a sentence to the coverage prompt's step 2 and to PROBE-COV-005.

A second case to seed: a row with a rejected alternative that every spec passes, because the difference would show only in something another component ships (for example, a value the component could have read from a place that a sibling's template renders). The expected verdict is `uncovered`, which the session then rejects with "the row needs no spec" (AD-179's delivery review). If readers split, or such rows prove common, decide whether one alternative can be set aside as `no behaviour` and how the All rows table shows it: that changes the prompt, the LLD's verdict table and PROBE-COV-005 to 007.

A third: a row whose Chosen cell has a part the LLD says another component ships, with no spec for that part in this component. The expected verdict is `covered`, with the part noted as `no behaviour` in the "Specs or reason" cell (AD-179's delivery review). If readers split, add a sentence to the prompt's part-by-part paragraph and to PROBE-COV-007. This case and the second differ in what the LLD says. Here the LLD itself states that another component ships the part, so the reader can set it aside from the LLD alone. In the second, the LLD says nothing about the other component, and the reader would have to judge a sibling it wasn't given, so the row stays `uncovered`. Seed the second case with an LLD that doesn't describe the sibling.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Each prompt has seeded cases and clean cases in the corpus, with the expected findings recorded
- [ ] #2 A run of the cases gives each prompt a recall and a clean false-alarm figure
<!-- AC:END -->
