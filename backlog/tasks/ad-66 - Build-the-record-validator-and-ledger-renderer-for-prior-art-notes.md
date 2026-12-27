---
id: AD-66
title: Render prior-art-search's quick-pass and findings reports from checked records
status: To Do
assignee: []
created_date: '2026-11-16'
updated_date: '2026-12-25T13:07:12Z'
labels:
  - issue
milestone: m-3
dependencies:
  - AD-90
  - AD-566
references:
  - https://github.com/jmbowman/agentic_development/issues/157
  - https://github.com/jmbowman/agentic_development/issues/156
  - skills/prior-art-search/references/verification.md
  - docs/prior-art/2026-11-07-search-harvest-pipeline.md#Need and criteria
  - docs/intent/prior-art-search/prior-art-search-design.md:521
  - docs/prior-art/2026-12-23-following-loaded-instructions.md
  - docs/prior-art/2026-12-25-report-and-record-validation.md
priority: high
type: feature
performer: agent
agent_tier: moderate
effort: M
priority_set_by: human
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The first use of the general record tool (AD-566), and the first half of issue #157 item 5: prior-art-search gives its quick-pass and findings reports by adding checked records and sending what the tool renders, instead of filling in references/report-template.md. These are the reports whose eval cases keep failing on form (quick-pass-approach and approach-only-findings, AD-78), so they show soonest whether agents use the tool and send its output unchanged. The saved note, its subagents' records and the link and SHA checks follow in AD-567, once that is known.

**Why it matters:** The form of a report stops depending on the LLM's memory, and the general tool is tried on a real skill before more is built on it.

**Why an agent:** scripted tooling with written requirements
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 The skill supplies the record types, rules and layout of a quick-pass and a findings report, and every rule of references/report-template.md is a type, a rule, part of the layout, or named as a judgment that stays prose
- [ ] #2 The fill-in template and the prose that describes its format are gone from the skill, and the words removed are counted
- [ ] #3 When the tool can't run, the skill tells the agent to stop, say why and give the command, not to write the report by hand
- [ ] #4 Three runs each of quick-pass-approach and approach-only-findings, made by the developer or with their go-ahead, are in the review log: how many used the tool, how many sent its output unchanged, how many passed, the tokens used, and how many papers and claims the reports held, the last three compared with runs of the skill as it was before this task, on the same model
<!-- AC:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
2026-12-21 (from AD-99): the coverage ledger now has a Setup column (references/note-template.md and report-template.md; PRIOR-PKG-036, PRIOR-ACC-020, PRIOR-ACC-025): per route, its undecided settings with what each enables and where to register, its declined set-ups with what the route would need, "settings file not read: <why>", or "—". In AD-99's eval runs agents often put these lines elsewhere (a list above the table, a "Limitations" section) or named settings of routes the run didn't search; the pypi-routes-offline and settings-required-missing graders failed on it (docs/review-log/2026-12-20 and 2026-12-21-prior-art-search.md, Evals rows 12-17). Rendering the ledger from records should include this column, fed from the settings states of the routes the run searched, so these specs move from eval graders to tests.

2026-12-23 (AD-400): docs/prior-art/2026-12-23-following-loaded-instructions.md recommends a script that checks a drafted report and names each violation as the first thing to try on the report rules that quick-pass-approach and approach-only-findings keep breaking. It should catch a paper with no row or link, a value given once for a group, a claim with no tag, a section the template does not have, and a second verdict. The agent fixes what it names and runs it again. A quick-pass report goes to the conversation, so the draft needs a file or records for the script to read; the note leaves that choice to this design.

2026-12-25 (AD-90): the search is done. Verdict: a blend of Pydantic, for the records and their rules, and one custom piece of medium size that loads the records, prints every violation, and renders the Markdown or reads a drafted report's tables. Where it renders, it also fails when the saved file differs from a fresh rendering. CUE is the closest alternative: it leaves less code of our own, but it is a new language and program, and nothing found measures how well agents write it, or Pydantic models either. What the note asks of the design, and the traps it found in source, are in the notes of AD-566, which builds the general part.

2026-12-27: the developer accepted a starting design in which the checker reads records and the tool renders the report (AD-566), so this task is now that tool's first use, and the saved note moved to AD-567. The report checked as a draft, which the 2026-12-23 note above asks for, is the fallback if the trial shows that agents don't send the rendered text unchanged; the note names MDS (sommelo1/mds) as the first tool to try for it. The rules that note lists hold either way: a paper with no row or link, a value given once for a group, a claim with no tag, a section the template does not have, a second verdict. The Setup column applies to these reports' ledger too. The four record shapes in the comments below belong to a full-method note, so AD-567 takes them. In these reports, no list of papers has a minimum length, but a searched route still needs the queries the skill requires. Leave the rule that switches a quick pass to the full method as prose, and don't make it a check: its repair is AD-545's, which tries a written step first, and a script only if that fails.

The evidence on rendering against writing comes from prompted models, not agents, so the trial here is what tests the choice. In one study, numbers became steadier mostly because code fixed each claim before the report was written; rendering the claims by code then added 10 to 13 points. A template whose values the model picked did no better than free writing on the direction of an effect. In another, a model's draft written from values code had corrected, and sent back by a checker, had no error in 94-98% of reports, against 98-100% when code wrote the sentences with numbers.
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
