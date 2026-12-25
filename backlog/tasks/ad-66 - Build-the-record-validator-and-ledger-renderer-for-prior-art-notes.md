---
id: AD-66
title: Build the record validator and ledger renderer for prior-art notes
status: To Do
assignee: []
created_date: '2026-11-16'
updated_date: '2026-12-24T03:30:56Z'
labels:
  - issue
milestone: m-3
dependencies:
  - AD-90
references:
  - https://github.com/jmbowman/agentic_development/issues/157
  - https://github.com/jmbowman/agentic_development/issues/156
  - skills/prior-art-search/references/verification.md
  - docs/prior-art/2026-11-07-search-harvest-pipeline.md#Need and criteria
  - docs/intent/prior-art-search/prior-art-search-design.md:521
  - docs/prior-art/2026-12-23-following-loaded-instructions.md
priority: medium
type: feature
performer: agent
agent_tier: moderate
effort: M
priority_set_by: agent
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Issue #157 item 5: a script that checks subagent records, renders the ledger, matrix and papers table, and provides the link and SHA checks before a note is saved (see the #156 item on checking links and SHAs). Done means a tested script under skills/prior-art-search/scripts/ wired into the skill's Save the note step and into the step that sends a quick-pass or findings report in the conversation.

**Why it matters:** Records and note rendering stop depending on the LLM's memory.

**Why an agent:** scripted tooling with written requirements
<!-- SECTION:DESCRIPTION:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
2026-12-21 (from AD-99): the coverage ledger now has a Setup column (references/note-template.md and report-template.md; PRIOR-PKG-036, PRIOR-ACC-020, PRIOR-ACC-025): per route, its undecided settings with what each enables and where to register, its declined set-ups with what the route would need, "settings file not read: <why>", or "—". In AD-99's eval runs agents often put these lines elsewhere (a list above the table, a "Limitations" section) or named settings of routes the run didn't search; the pypi-routes-offline and settings-required-missing graders failed on it (docs/review-log/2026-12-20 and 2026-12-21-prior-art-search.md, Evals rows 12-17). Rendering the ledger from records should include this column, fed from the settings states of the routes the run searched, so these specs move from eval graders to tests.

2026-12-23 (AD-400): docs/prior-art/2026-12-23-following-loaded-instructions.md recommends a script that checks a drafted report and names each violation as the first thing to try on the report rules that quick-pass-approach and approach-only-findings keep breaking. It should catch a paper with no row or link, a value given once for a group, a claim with no tag, a section the template does not have, and a second verdict. The agent fixes what it names and runs it again. A quick-pass report goes to the conversation, so the draft needs a file or records for the script to read; the note leaves that choice to this design.
<!-- SECTION:NOTES:END -->

## Comments

<!-- COMMENTS:BEGIN -->
author: claude-code
created: 2026-12-05T05:34:17Z

---

From AD-47 and AD-46 (2026-12-05): the skill gained four shapes that a validator and renderer would cover, today filled in by hand from tables with fixed placeholders. (1) An addition-point evidence record: support `extensible`, the place as evidence, and a claim that gives the addition, its size (small, medium or large) and whether the point is a public extension point. (2) The note template section "Near-fits and gaps": the near-fit classes table, the gaps-and-routes table and the gap comparison table. (3) The upstream receptiveness record: five fields, each with a date, any part of which may be `unverified` with a reason (references/verification.md, "Upstream receptiveness"). (4) The seven questions that turn that record into a recommendation (unreceptive or not; proposed as a pull request or an issue): thresholds on counts, so they could be computed from a validated record instead of answered in prose. The developer asked at that slice's intent checkpoint that delivery weigh prose against code, suspecting that validating submitted data (Pydantic was the example) before it is rendered into output templates would make the procedure cheaper to follow and more reliably followed. That slice kept to prose and templates because this work waits on its own prior-art search; treat the four shapes above as requirements for it.

---

author: claude-code
created: 2026-12-05T06:17:00Z

---

This task depends on AD-90, the prior-art search for a validator and renderer. A delivery review on 2026-12-05 found the dependency unrecorded, and it was added the same day.

---
<!-- COMMENTS:END -->
