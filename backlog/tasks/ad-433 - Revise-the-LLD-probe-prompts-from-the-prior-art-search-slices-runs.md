---
id: AD-433
title: Revise the LLD probe prompts from the prior-art-search slice's runs
status: To Do
assignee: []
created_date: '2026-12-06T00:44:56Z'
updated_date: '2027-01-01T19:14:20Z'
labels:
  - loose-end
milestone: m-6
dependencies: []
references:
  - tools/lld-probes/decision-coverage.md
  - tools/lld-probes/edge-case-probe.md
  - docs/intent/lld-probes/lld-probes-design.md
priority: low
type: chore
ordinal: 92000
performer: agent
agent_tier: strong
effort: M
priority_set_by: agent
sessions:
  - agent: claude-code
    id: 304e2af8-69e1-4b52-8443-a9128726558d
    role: created
    date: '2026-12-05'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Fifteen probe runs on the prior-art-search LLD (AD-47, AD-46) left the same notes several times. Decision coverage: its test ("each rejected alternative would fail a spec") marks a row uncovered when the row records a permission, since a "may" gives a spec nothing to fail (four runs); the Decisions table's rows are unnumbered, so each reader derived row numbers from file line numbers; and a cell named in a brief can be a prefix of another row's cell. Edge-case probe: a brief that names whole sections as changed puts nearly the whole LLD in scope; its coverage counts are estimates, not tallies; and the rule for opening other files is hard to apply. Check each against the probes' design before changing a prompt, since some may be intended.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 The decision-coverage prompt says how to rule on a row that records a permission.
- [ ] #2 Each note above is either answered in a prompt or rejected with a reason in the task's final summary.
<!-- AC:END -->

## Comments

<!-- COMMENTS:BEGIN -->
author: cc1fc8c8-2334-4a49-9d67-52b351f46104
created: 2026-12-09T01:03:51Z

---

From AD-438 (2026-12-08): AD-467 restructures the edge-case probe into a core method with use-specific wrappers, and takes over this task's notes on the edge-case probe (whole sections in a brief putting nearly the whole LLD in scope; coverage counts as estimates; the rule for opening other files). This task keeps the decision-coverage notes.

---

author: cc1fc8c8-2334-4a49-9d67-52b351f46104
created: 2026-12-12T03:14:59Z

---

From AD-438's six decision-coverage runs (2026-12-08): (1) a row whose Decision or Choice wording lags behind its specs (here the Gaps row, missing the unsettled state) fits neither `covered` nor `contradicted`, and the reader had to pick one; (2) every run reads the whole LLD and specs file, about 175k tokens, even when the brief names one row; (3) a rejected alternative can be ruled out only indirectly, through structure specs that force a standing into several sections (row 95, via PRIOR-PKG-010, PRIOR-PKG-027, PRIOR-RPT-004 and PRIOR-RPT-012), so a later change to those specs could leave the row uncovered without any run noticing.

---

author: claude-code e2e1731d-b15d-4175-95c9-431107d67c7b
created: 2026-12-21T04:14:30Z

---

Probe-prompt lessons from AD-119 (edge-case runs 3 and 4 on the session-wrap-up LLD, 2026-12-20), from the readers' process notes:
- Report path: the prompts forbid opening anything under `tmp/` yet treat an existing file at the report path as a failed write; allow listing the report folder to check the path is free.
- Contradictions: the report layout has no place for two passages of the LLD that contradict each other; readers filed them as falsified claims.
- Coverage counts: the per-section path counts are estimates, not tallies; say so in the layout or drop them.
- Scope: naming a whole section such as Steps as changed excludes little, and the run then repeats earlier runs' findings on untouched steps; have the brief name the steps or subsections the batch changed.

---

author: claude-code df49d0d2-8fbf-44bb-a91e-55f0ab7e26a8
created: 2026-12-21T21:16:34Z

---

Two lessons from AD-119's probe runs (session-wrap-up slice 4): (1) the probe prompts say not to replace a file at the report path but also not to open tmp/, so two readers listed tmp/ to check; say plainly that checking whether the report path exists is allowed. (2) CLAUDE.md lets a probe brief name only headings, but an LLD's steps are list items under one "Steps" heading, so a brief naming "Steps" sent edge-case run 5 over about 125 lines instead of the one step that changed; let a brief name a step inside a section.

---

author: claude-code 5d9e0a83-28f1-4b14-8c64-73f40c02fd09
created: 2026-12-25T05:07:29Z

---

Two coverage runs (AD-533, runs 27 and 28) could not tell whether a spec that gives a fixed ordered list rules out an alternative it never names, such as an extra lookup in CORE. Both chose `covered`. The prompt should say how to rule.

---

author: claude-code 619befc2-5358-407d-90e6-101eef663a4d
created: 2026-12-27T23:45:40Z

---

Two cases from AD-544 (2026-12-23). Coverage (run 24): the prompt does not settle a row where part of the choice has no spec but no rejected alternative turns on that part; the test against the alternatives gives covered, while the wording of uncovered also fits. Edge-case (run 14, for AD-467): naming the whole Decisions table for a two-row change put about 110 rows in scope, so let a brief name the changed rows.

---

author: 74fedf90-fc50-4ed3-b207-4e56020ec31c
created: 2026-12-31T00:16:41Z

---

Decision-coverage run 6 on the repo-setup LLD (AD-580, 2026-12-30) met two verdicts the prompt leaves unclear: a row whose choice is which tests exist, when specs state what those tests check; and whether the `no behaviour` example "which tool it is built on" covers a choice of shell over Python, when the LLD limits what the task may run.

---

author: claude-code ac64b383-1890-476b-ac16-8ce8f64bea31
created: 2027-01-01T19:14:20Z

---

From the five decision-coverage runs of AD-477 (prior-art-search LLD, runs 29 to 33, 2027-01-01):
- Cost: 208k to 212k tokens a run, about 1.05M in all, for one to four named rows each, since every run reads the whole LLD and specs file. They reported five findings, a repeat left out, and two led to a fix.
- A gap deferred on purpose: the prompt has no rule for a row whose spec is marked [D] with a task, so it is reported as uncovered like any other.
- An alternative that adds: the prompt does not say how to judge a rejected alternative that would be used beside the choice and not in place of it (an extra service, here). Two runs read it as an addition and reported the row uncovered.
- Repeats: the second of those runs reported the finding again after the session had rejected it, since the reader is not given earlier rulings.
- Text defects: the report has no place for a broken sentence. Two readers, one of them running the edge-case probe (for AD-467), saw the same one and could mention it only in their process notes.

---
<!-- COMMENTS:END -->
