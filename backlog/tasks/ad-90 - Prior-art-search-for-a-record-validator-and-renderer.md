---
id: AD-90
title: Prior-art search for a record validator and renderer
status: To Do
assignee: []
created_date: '2026-11-16'
updated_date: '2026-12-24T03:30:56Z'
labels:
  - open-question
milestone: m-3
dependencies: []
references:
  - docs/intent/prior-art-search/prior-art-search-design.md:516
  - docs/intent/prior-art-search/prior-art-search-design.md:521
  - https://github.com/jmbowman/agentic_development/issues/157
  - docs/prior-art/2026-12-23-following-loaded-instructions.md
priority: medium
type: search
performer: agent
agent_tier: moderate
effort: M
priority_set_by: agent
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
#157 plans a record validator and renderer for the coverage ledger, the candidate matrix and the papers table. The design says it waits on its own prior-art search. Run the prior-art-search skill and save the note. Done when a dated note gives a verdict.

**Why it matters:** Makes notes' tables consistent and machine-checkable.

**Why an agent:** an agent runs the prior-art-search skill
<!-- SECTION:DESCRIPTION:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
2026-12-23 (AD-400): the need now includes checking a drafted quick-pass or findings report and naming each rule it breaks, not only validating records and rendering tables. The rules are listed in the notes of AD-66.
<!-- SECTION:NOTES:END -->

## Comments

<!-- COMMENTS:BEGIN -->
author: claude-code
created: 2026-12-05T05:34:18Z

---

From AD-47 and AD-46 (2026-12-05): the skill gained four shapes that a validator and renderer would cover, today filled in by hand from tables with fixed placeholders. (1) An addition-point evidence record: support `extensible`, the place as evidence, and a claim that gives the addition, its size (small, medium or large) and whether the point is a public extension point. (2) The note template section "Near-fits and gaps": the near-fit classes table, the gaps-and-routes table and the gap comparison table. (3) The upstream receptiveness record: five fields, each with a date, any part of which may be `unverified` with a reason (references/verification.md, "Upstream receptiveness"). (4) The seven questions that turn that record into a recommendation (unreceptive or not; proposed as a pull request or an issue): thresholds on counts, so they could be computed from a validated record instead of answered in prose. The developer asked at that slice's intent checkpoint that delivery weigh prose against code, suspecting that validating submitted data (Pydantic was the example) before it is rendered into output templates would make the procedure cheaper to follow and more reliably followed. That slice kept to prose and templates because this work waits on its own prior-art search; treat the four shapes above as requirements for it.

---
<!-- COMMENTS:END -->
