---
id: AD-400
title: Search for proven ways to make agents follow skill instructions
status: To Do
assignee: []
created_date: '2026-12-02T11:21:48Z'
updated_date: '2026-12-23T07:03:51Z'
labels: []
milestone: m-5
dependencies: []
references:
  - AD-78
  - docs/process-lessons.md
  - docs/prior-art/2026-11-10-agentic-development-process-synthesis.md
  - docs/review-log/2026-12-01-prior-art-search-literature.md
priority: high
type: search
ordinal: 74000
performer: agent
agent_tier: strong
effort: L
priority_set_by: agent
sessions:
  - agent: claude-code
    id: e201c047-04e0-4296-a1c0-00c6cc32e127
    role: created
    date: '2026-12-02'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Eval runs of the prior-art-search skill (AD-78, review logs 2026-11-30 and 2026-12-01 prior-art-search-literature) kept breaking rules the skill text states plainly: a read state or class given once for a group of papers, papers listed as seen, untagged claims, a conditional two-verdict answer. Rewording the prose, a pre-send checklist and a literal report template (references/report-template.md, which five of six runs did fill in) each left quick-pass-approach and approach-only-findings failing. The developer wants to follow proven techniques and research rather than try fixes one by one, and a catalog would serve many eval failures across this repo's skills. Partial evidence already in the repo: docs/process-lessons.md ("Put an output rule in the output's template", from session-wrap-up) and principle 1 of docs/prior-art/2026-11-10-agentic-development-process-synthesis.md (prose doctrine does not enforce; a mechanism or one mandatory field does; helpful rules were negative constraints). No prior-art note covers instruction compliance for agent skills itself.
Run the prior-art-search skill on it, literature routes included: techniques for getting LLM agents to follow long skill or system instructions (output templates and schemas, structured output, checklists and self-verification, rule placement and repetition, negative versus positive phrasing, splitting work into subagents or steps, deterministic validators with feedback loops, model choice and effort), with what each was shown to change, for which kinds of rule, and at what cost.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 A prior-art note catalogs compliance techniques, each with its evidence (tagged by what was read), the kinds of rule it helps with, and its cost
- [ ] #2 The note recommends which technique to try first for the quick-pass and findings report failures AD-78 recorded, with the reason
- [ ] #3 The repo knows where the catalog lives (a wiki page or the note) so later eval triage can cite it
<!-- AC:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
2026-12-02 evidence from AD-78: with a literal report template, five of six runs filled it in, yet all failed; the re-judge found each run added a free-form prose section the template lacks, and the rule breaks (unlinked or unrowed papers, untagged claims) sat there. Prose rewording and a pre-send checklist before it did not move the 1-in-3 pass rate either. Run traces are kept under ~/.cache/agentic-development/eval-tmp (developer's machine).

2026-12-23 evidence (review log 2026-12-23-prior-art-search.md, Evals 20-24): with the skill loaded, 0 of 9 quick passes switched up although several named the condition; subagent briefs dropped blocks the skill says to paste whole; ledger states were misused; late steps (gap comparison, scenario walk, receptiveness) were skipped. A description change did move triggering, from 0/9 to 7/9.
<!-- SECTION:NOTES:END -->
