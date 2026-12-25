---
id: AD-400
title: Search for proven ways to make agents follow skill instructions
status: Done
assignee: []
created_date: '2026-12-02T11:21:48Z'
updated_date: '2026-12-24T04:11:55Z'
labels: []
milestone: m-5
dependencies: []
references:
  - AD-78
  - docs/process-lessons.md
  - docs/prior-art/2026-11-10-agentic-development-process-synthesis.md
  - docs/review-log/2026-12-01-prior-art-search-literature.md
  - docs/prior-art/2026-12-23-following-loaded-instructions.md
  - docs/wiki/what-agents-follow.md
  - AD-545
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
  - agent: claude-code
    id: ba139fd8-fb05-4344-8583-4bee78c1f268
    role: finished
    date: '2026-12-23'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Eval runs of the prior-art-search skill (AD-78, review logs 2026-11-30 and 2026-12-01 prior-art-search-literature) kept breaking rules the skill text states plainly: a read state or class given once for a group of papers, papers listed as seen, untagged claims, a conditional two-verdict answer. Rewording the prose, a pre-send checklist and a literal report template (references/report-template.md, which five of six runs did fill in) each left quick-pass-approach and approach-only-findings failing. The developer wants to follow proven techniques and research rather than try fixes one by one, and a catalog would serve many eval failures across this repo's skills. Partial evidence already in the repo: docs/process-lessons.md ("Put an output rule in the output's template", from session-wrap-up) and principle 1 of docs/prior-art/2026-11-10-agentic-development-process-synthesis.md (prose doctrine does not enforce; a mechanism or one mandatory field does; helpful rules were negative constraints). No prior-art note covers instruction compliance for agent skills itself.
Run the prior-art-search skill on it, literature routes included: techniques for getting LLM agents to follow long skill or system instructions (output templates and schemas, structured output, checklists and self-verification, rule placement and repetition, negative versus positive phrasing, splitting work into subagents or steps, deterministic validators with feedback loops, model choice and effort), with what each was shown to change, for which kinds of rule, and at what cost.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 A prior-art note catalogs compliance techniques, each with its evidence (tagged by what was read), the kinds of rule it helps with, and its cost
- [x] #2 The note recommends which technique to try first for the quick-pass and findings report failures AD-78 recorded, with the reason
- [x] #3 The repo knows where the catalog lives (a wiki page or the note) so later eval triage can cite it
<!-- AC:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
2026-12-02 evidence from AD-78: with a literal report template, five of six runs filled it in, yet all failed; the re-judge, of one run per case, found that both had added a free-form prose section the template lacks, and the rule breaks (unlinked or unrowed papers, untagged claims) sat there. Prose rewording and a pre-send checklist before it were not enough either: with the checklist, quick-pass-approach passed 4 of 8 runs. Run traces are kept under ~/.cache/agentic-development/eval-tmp (developer's machine).

2026-12-23 evidence (review log 2026-12-23-prior-art-search.md, Evals 20-24): with the skill loaded, 0 of 9 quick passes switched up, although all nine reports state the facts that should have triggered it and one named the rule; subagent briefs dropped blocks the skill says to paste whole; ledger states were misused; late steps (gap comparison, scenario walk, receptiveness) were skipped. A description change did move triggering, from 0/9 to 7/9.

2026-12-23 evidence from AD-538 (review log 2026-12-23-prior-art-search.md, Evals 26): a short always-loaded rule naming the point moved triggering for a request that asks for a quick pass only from 0 of 3 to 3 of 3, with the four no-trigger cases still quiet in 12 of 12. Inside the skill, plainly stated rules were still broken: trigger-exists-question gave classes of its own ("Alternative", "building block") in two of three runs, and trigger-new-tool never stated its effort level before searching in one of three.

In those trigger-exists-question runs, the one that passed was the only one that read references/report-template.md (three runs, so a lead and not a finding).
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Searched the literature and the web (full method, ten snowball rounds, 95 papers with rows) for what makes an agent follow instructions it has already loaded, and read the nine quick-pass traces that failed to switch.

The note docs/prior-art/2026-12-23-following-loaded-instructions.md gives each technique with its evidence, tagged by what was read, and, for the techniques that rest on a paper read in full or in part, the kinds of rule it helps and its cost. The wiki page docs/wiki/what-agents-follow.md is the page eval triage cites: it sorts failures by kind and links the evidence; evals/README.md and docs/process-lessons.md point to it.

First repairs recommended. Skipped switch: a required step that writes, before the report, whether each candidate meets each criterion, then picks "report" or "switch to the full method" (AD-545). Report rules: a script that checks the draft and names each violation (AD-66, after the tool search in AD-90). More wording or emphasis is not worth trying next.

Verified by a review loop of five waves, the last with no findings, and by mise run check. Risks: neither repair has been tested on this skill, and the first is an inference from experiments on agents that should stop or escalate; the search stopped at the ten-round cap while still finding papers.
<!-- SECTION:FINAL_SUMMARY:END -->
