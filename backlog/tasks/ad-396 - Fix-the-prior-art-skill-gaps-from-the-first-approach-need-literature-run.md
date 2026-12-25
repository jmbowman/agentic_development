---
id: AD-396
title: Fix the prior-art skill gaps from the first approach-need-literature run
status: To Do
assignee: []
created_date: '2026-11-30T19:30:51Z'
updated_date: '2026-12-24T03:22:51Z'
labels: []
milestone: m-3
dependencies: []
references:
  - AD-78
  - AD-367
  - skills/prior-art-search/SKILL.md
  - skills/prior-art-search/references/note-template.md
  - skills/prior-art-search/references/sources.md
priority: medium
type: bug
ordinal: 72000
performer: agent
agent_tier: strong
effort: M
priority_set_by: agent
sessions:
  - agent: claude-code
    id: e201c047-04e0-4296-a1c0-00c6cc32e127
    role: created
    date: '2026-11-30'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The first run of the approach-need-literature eval case (2026-11-30, Sonnet 5.5, one run, kept trace claude-eval-4Epeth, triaged against the full trace and the saved note; review-log row of that date) showed skill-text gaps beyond the ones AD-78 fixed:
- the snowball order (PRIOR-LIT-009) broke because the main agent split the literature services between two parallel subagents, so neither could follow an order that runs across services, and the subagent paste block does not carry the order;
- links (PRIOR-RPT-008, PRIOR-RPT-009): the note named papers by author ("Spadini et al.") and left software candidates unlinked in matrix rows and later sections, with nine names carrying neither a link nor "no link found"; the pre-send checklist covers papers only;
- claim tags (PRIOR-LIT-003, PRIOR-LIT-005): prose sections stated abstract-only and preprint claims as established; the checklist checks tags only in the papers table;
- the note template's Papers table has no License column, so no paper recorded "n/a" (PRIOR-LIT-002/SAVE-009);
- rate limits (PRIOR-SRCH-013, PRIOR-SRCH-015): crates.io API used for known crate names; one curl without the user agent; references/sources.md does not say whether GitHub search, the REST core API and git or raw hosts count as one service, or that other requests to a service pause after its rate-limit response.
The developer ruled in the AD-78 session that a full-method run's saved note is the report and the reply summarises it (PRIOR-RPT-010), so the reply-only graders claim-tags and papers-table are at fault, not the skill. Making them judge the note belongs to AD-367, as does the graders' visibility problem (judges see the first and last 12 messages of a 319-message trace).
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 A full-method run's subagent briefs carry the snowball order, and the literature services go to one subagent
- [ ] #2 The pre-send checklist covers links for software candidates and matrix rows, and claim tags in every section
- [ ] #3 The note template's Papers table records a license of n/a
- [ ] #4 references/sources.md says which GitHub hosts share pacing and that other requests to a service wait after its rate-limit response
- [ ] #5 When the verdict is findings, the note template's Papers table has an Approach column first with rows sorted by approach, and its Verdict placeholder puts the papers in that table rather than a list of approaches
<!-- AC:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
2026-12-23 (from AD-533, edge-case probe run 14): no evidence_strength value fits a survey, systematic review or meta-analysis, though the design puts surveys in scope and each paper must record one listed value. Decide whether to add a value (such as "review of studies") to PRIOR-LIT-004, the design, SKILL.md, references/verification.md, the report and note templates and the relay reference, or to say which existing value a survey takes.
<!-- SECTION:NOTES:END -->
