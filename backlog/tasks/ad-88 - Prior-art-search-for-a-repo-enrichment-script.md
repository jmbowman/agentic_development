---
id: AD-88
title: Prior-art search for a repo-enrichment script
status: Done
assignee: []
created_date: '2026-11-16'
updated_date: '2026-12-17T06:47:36Z'
labels:
  - open-question
milestone: m-3
dependencies: []
references:
  - docs/intent/prior-art-search/prior-art-search-design.md:516
  - docs/intent/prior-art-search/prior-art-search-design.md:519
  - https://github.com/jmbowman/agentic_development/issues/157
priority: medium
type: search
performer: agent
agent_tier: strong
effort: M
priority_set_by: agent
sessions:
  - agent: claude-code
    id: 5d4c3158-f113-46f4-8b12-5101015f6f21
    role: worked
    date: '2026-12-15'
  - agent: claude-code
    id: 5d4c3158-f113-46f4-8b12-5101015f6f21
    role: finished
    date: '2026-12-17'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
#157 plans repo enrichment: licenses at a commit, last push and release, fork flags, registry presence, and cheap pre-filters on hard criteria. The design says it waits on its own prior-art search. Run the prior-art-search skill and save the note. Done when a dated note gives a verdict.

**Why it matters:** Cuts the mechanical per-candidate checks agents repeat in every search.

**Why an agent:** an agent runs the prior-art-search skill
<!-- SECTION:DESCRIPTION:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
2026-12-17: switched from a quick pass to the full method after round 1 (blend in view). The developer stopped snowballing after round 5 (2026-12-17), so the verdict is inconclusive with a provisional blend. libraries.io was unavailable (HTTP 403; the developer reports it permanently down; AD-477 covers the route). Route findings went to AD-519.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Saved docs/prior-art/2026-12-17-repo-enrichment-for-candidates.md. The search ran as the full method (switched up from a quick pass after round 1) over five snowball rounds; the developer stopped it after round 5, so the verdict is inconclusive, with a provisional blend: GitHub GraphQL and REST APIs plus custom pieces for the license comparison, lookalike cues, registry back-links, README patterns and output, with deps.dev as a possible registry source. Nothing to adopt; licenseid, licensee, scallion, git-pkgs/licenses, licenseclassifier, vet-repo, lurecheck, repovet and others are recorded as ideas to borrow. The note lists open leads and six open design questions for AD-64, which now depends on this task. Follow-ups: AD-519 (route and verification findings for the skill), AD-520 (ecosyste.ms terms against the skill route). Verified by seven review waves, logged in docs/review-log/2026-12-17-prior-art-repo-enrichment.md and docs/review-log/2026-12-22-prior-art-repo-enrichment.md. Risk: rounds still added single-repo vetting tools when stopped, so a tool covering the license comparison as data may exist unfound.
<!-- SECTION:FINAL_SUMMARY:END -->
