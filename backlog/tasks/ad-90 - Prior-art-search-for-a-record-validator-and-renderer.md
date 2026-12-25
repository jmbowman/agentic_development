---
id: AD-90
title: Prior-art search for a record validator and renderer
status: To Do
assignee: []
created_date: '2026-11-16'
updated_date: '2026-12-24T04:50:21Z'
labels:
  - open-question
milestone: m-3
dependencies: []
references:
  - docs/intent/prior-art-search/prior-art-search-design.md:516
  - docs/intent/prior-art-search/prior-art-search-design.md:521
  - https://github.com/jmbowman/agentic_development/issues/157
  - docs/prior-art/2026-12-23-following-loaded-instructions.md
priority: high
type: search
performer: agent
agent_tier: moderate
effort: M
priority_set_by: human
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

2026-12-23: the developer again suggested validating the output (a Pydantic-backed validator, for example) in place of an example template. The triaged eval failures (docs/review-log/2026-12-23-prior-art-search.md, Evals 20-26) support it: most of them are in quick-pass reports given in the conversation. Search for a tool that serves both those reports and saved notes.

What a validator could catch there. (1) Shape: classes of the run's own, two projects in one row, missing or local-folder links, no effort level, a missing settings line. (2) Rules that follow from recorded fields: 0 of 9 quick passes switched to the full method, although all nine reports state the facts that should have triggered it; a record that holds the unmet criteria and the size of the addition would let the script reject the verdict. AD-545 tries a written step in the skill first for this one, with a script as the fallback. (3) Only in part: a partial read recorded as full, or a route called unavailable that was never tried, which need evidence in the record (line ranges, the command and its output). Not at all: a possible copy nobody noticed.

Questions for the search. How is the validator made hard to skip or write around? In AD-78 five of six runs filled in the template and all six failed; the two re-judged had broken the rules in prose they added outside it, which suggests rendering the report from the records. Do required fields get filled with invented values? Leave the library open (Pydantic, JSON Schema, the standard library). Read AD-400's note first: it has the evidence on checkers and their feedback.

2026-12-24: the developer raised this task and AD-66 to high because, if it works out, validating output can be a general technique for writing reliable skills, not only a repair for this skill's evals. So the search also asks how easily another skill could state its own report rules with each candidate. prior-art-search stays the first user and the test of whether it works.
<!-- SECTION:NOTES:END -->

## Comments

<!-- COMMENTS:BEGIN -->
author: claude-code
created: 2026-12-05T05:34:18Z

---

From AD-47 and AD-46 (2026-12-05): the skill gained four shapes that a validator and renderer would cover, today filled in by hand from tables with fixed placeholders. (1) An addition-point evidence record: support `extensible`, the place as evidence, and a claim that gives the addition, its size (small, medium or large) and whether the point is a public extension point. (2) The note template section "Near-fits and gaps": the near-fit classes table, the gaps-and-routes table and the gap comparison table. (3) The upstream receptiveness record: five fields, each with a date, any part of which may be `unverified` with a reason (references/verification.md, "Upstream receptiveness"). (4) The seven questions that turn that record into a recommendation (unreceptive or not; proposed as a pull request or an issue): thresholds on counts, so they could be computed from a validated record instead of answered in prose. The developer asked at that slice's intent checkpoint that delivery weigh prose against code, suspecting that validating submitted data (Pydantic was the example) before it is rendered into output templates would make the procedure cheaper to follow and more reliably followed. That slice kept to prose and templates because this work waits on its own prior-art search; treat the four shapes above as requirements for it.

---
<!-- COMMENTS:END -->
