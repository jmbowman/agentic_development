---
id: AD-64
title: Build the repo enricher for prior-art candidates
status: To Do
assignee: []
created_date: '2026-11-16'
updated_date: '2027-01-01T18:23:13Z'
labels:
  - issue
milestone: m-3
dependencies:
  - AD-88
references:
  - https://github.com/jmbowman/agentic_development/issues/157
  - skills/prior-art-search/scripts/harvest.py
  - docs/prior-art/2026-11-07-search-harvest-pipeline.md#Need and criteria
  - docs/intent/prior-art-search/prior-art-search-design.md:519
  - docs/prior-art/2026-12-14-prose-rule-enforcement-appendix.md
priority: medium
type: feature
performer: agent
agent_tier: moderate
effort: M
priority_set_by: agent
sessions:
  - agent: claude-code
    id: 5d4c3158-f113-46f4-8b12-5101015f6f21
    role: worked
    date: '2026-12-15'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Issue #157 item 3: a script (after a quick prior-art pass) that adds to each candidate its license at a SHA with a rider grep, last push and release, fork and lookalike flags, registry presence, and cheap hard-criterion pre-filters such as a README grep for sqlite or home-directory stores. Output to the run directory so the LLM sees a compact table. Use the GitHub contents API and raw.githubusercontent.com as the #260 comment advises. Done means a tested script under skills/prior-art-search/scripts/ and a reference doc.

**Why it matters:** Removes 3 or more lookups per candidate across about 150 candidates.

**Why an agent:** scripted tooling with written requirements
<!-- SECTION:DESCRIPTION:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
2026-12-17 (AD-88 session): the search note is docs/prior-art/2026-12-17-repo-enrichment-for-candidates.md. Its verdict is inconclusive (the developer stopped the search after round 5). Its provisional finding is a blend: GitHub GraphQL and REST APIs plus custom pieces, with deps.dev as a possible N4 source. Before designing, read its open leads under Verdict, and settle its six open design questions here: license normalisation and canonical texts, the registry-presence source, which lookalike cues to compute, whether requests go through the harvester transport, how each repo's README and license text are fetched in a batch, and whether the license comparison starts from a matcher's match offsets or byte ranges. AD-68 (the GitHub and registry harvester) is related design work: settle with it whether the enricher's GitHub and registry requests share its client. Also update the Open Questions sub-bullet on repo enrichment in docs/intent/prior-art-search/prior-art-search-design.md to link the note and give its state (search run, inconclusive, provisional blend; this task settles its open design questions).

2026-12-22 (AD-88 review, deferred finding): licenseclassifier (prior-art note, question 6): a word inserted in a pattern's required text drops the license's region. One inserted in an optional tail ends the match at the last accepting point, and the inserted word and the rest of the text fall outside the offsets (`_engine/matcher.py:313-317`, `357-358`). Apache-2.0's END OF TERMS line and APPENDIX are such a tail (`data/licenses/Apache-2.0.lre:295-322`). When sampling patterns for question 6, check which parts of each are optional; the note's "answered in source" states the required-text case.

2026-12-23 (AD-412): measured token costs of a full prior-art run (10 snowball rounds; the 40 subagents' totals, the main session excluded: about 607M cache reads, 21M cache writes, 4.5M output tokens, about 4,150 turns) are in the "Run cost" section of docs/prior-art/2026-12-14-prose-rule-enforcement-appendix.md. That section also says what cut a round from about 11M to about 8M subagent tokens (cache reads counted at a tenth): a license helper, README digests in place of whole reads, and smaller briefs, the kind of reading this task's enricher would take over.

2027-01-01 (from AD-477): ecosyste.ms publishes plans at https://ecosyste.ms/pricing. The free one, for small-scale projects, allows 300 requests an hour with no key; larger ones need a paid plan. The skill holds itself to 60 requests a run, so an enricher that needs more has to change that limit in the design, stay within 300 an hour across runs, and leave out searches for work (AD-587).
<!-- SECTION:NOTES:END -->

## Comments

<!-- COMMENTS:BEGIN -->
author: 287f2bdb-5703-44ca-bdb4-b7676be64e10
created: 2026-12-24T01:18:00Z

---

The AD-412 run's license helper (tmp/prior-art-search/ad-412/tools/lic_check.py in the main checkout) guessed MIT for MIT-0, Apache-2.0 for FSL-1.1-ALv2 and for an abridged Apache rewrite without the patent clause, GPL for AGPL, and ISC for 0BSD; each needed a manual word diff against gh api licenses/<id>. An enricher's license step should tell these apart.

---
<!-- COMMENTS:END -->
