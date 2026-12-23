---
id: AD-540
title: Teach delivery-loop triage to check claims about code against the code itself
status: To Do
assignee: []
created_date: '2026-12-23T22:13:17Z'
labels:
  - loose-end
milestone: m-6
dependencies: []
references:
  - skills/delivery-loop/references/review-loop.md
  - skills/delivery-loop/references/briefs.md
  - docs/review-log/2026-12-17-prior-art-repo-enrichment.md
  - docs/review-log/2026-12-22-prior-art-repo-enrichment.md
priority: medium
type: chore
ordinal: 138000
performer: agent
agent_tier: moderate
effort: S
priority_set_by: agent
sessions:
  - agent: claude-code
    id: 5d4c3158-f113-46f4-8b12-5101015f6f21
    role: created
    date: '2026-12-23'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
In AD-88's review loop (docs/review-log/2026-12-17-prior-art-repo-enrichment.md and 2026-12-22-prior-art-repo-enrichment.md), one claim about how licenseclassifier handles inserted words was corrected in waves 3, 4, 5 and 6. Each time, triage built the fix from a subagent record's paraphrase or from the post-processing lines the note cited, not from the matcher's core; the code that settled it was the matcher function and a second input pattern (Apache-2.0's optional tail beside MIT's). After one correction, summaries of the same claim that were literally true still contradicted it by omission, and triage left them in place. skills/delivery-loop/references/review-loop.md's Triage lessons say to check each fact against the evidence, but not what the evidence is for a claim about code. Also: briefs.md's snapshot comparison uses git diff --no-index, which exits 1 whenever files differ, so reviewers read the loop's status as an error unless the brief adds || true. Under LID, the delivery-loop design doc changes before the skill text.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 review-loop.md's Triage lessons say that for a finding about what code does, triage and the fix read the code on the claim's path (its core function, not only post-processing) and test the claim on more than one input, not a record's summary
- [ ] #2 review-loop.md says that after a claim is corrected, every summary of it is checked for agreement with the correction, not only for literal truth
- [ ] #3 briefs.md's snapshot-comparison instruction tolerates git diff --no-index's exit status 1
- [ ] #4 mise run check passes
<!-- AC:END -->
