---
id: AD-325
title: >-
  Fold the 2026-11-17 search's route and harvester findings into sources.md and
  harvester.md
status: Done
assignee: []
created_date: '2026-11-18T12:43:00Z'
updated_date: '2026-11-29T03:57:03Z'
labels: []
milestone: m-3
dependencies: []
references:
  - docs/prior-art/2026-11-17-in-repo-architecture-maps.md
  - AD-55
priority: low
type: feature
ordinal: 12000
performer: agent
agent_tier: moderate
effort: S
priority_set_by: agent
sessions:
  - agent: claude-code
    id: 7157dd5d-780c-45f6-b77a-c279a28515c2
    role: worked
    date: '2026-11-28'
  - agent: claude-code
    id: 7157dd5d-780c-45f6-b77a-c279a28515c2
    role: finished
    date: '2026-11-28'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The architecture-maps search (docs/prior-art/2026-11-17-in-repo-architecture-maps.md) found route and harvester behaviour the skill's references don't record. Fold it into skills/prior-art-search/references/sources.md and harvester.md, and decide whether the harvester's quoting should change:
- The harvester sends an unquoted multi-word arXiv query as an exact phrase, and it returns empty with no error. Quoted terms joined by AND work.
- Semantic Scholar recommendations from arXiv seeds were the most productive snowball. OpenAlex citations and references from broad seeds were mostly unrelated.
- npm search for "map" or "repo map" returns unrelated packages. libraries.io sorted by latest release found tools npm missed.
- GitHub's license API reports NOASSERTION both for standard MIT or Apache texts with a trailing note and for non-OSI licenses, and reports only one license of a dual license.
- LibHunt's `/r/<owner>/<repo>` pages often return 404, and owner-less URLs can land on a different project.
- ACM returned 403 to a scripted fetch of a PDF that OpenAlex lists as open access. The institution's repository copy and arXiv's HTML worked.
- Shallow clones carry no tags. `git ls-remote --tags` lists releases without spending GitHub API calls.

The parallel-sessions search (docs/prior-art/2026-11-18-parallel-session-and-worktree-management.md) hit the same exact-phrase behaviour again: 11 of its 23 arXiv phrase queries, all of four or more words, came back empty with no warning, and it was found only by reading a raw feed. That makes a harvester fix (or at least a warning on an empty multi-word arXiv query) more pressing than a references note alone. The same run also found that the harvester prints `harvest.log` as an output path but never wrote that file in the run directory.

Related: AD-55. Done when the references record these and checks pass.

**Why it matters:** The next search avoids the same silent empties and misleading license labels.

**Why an agent:** the findings are stated; it's a references edit, with a harvester fix if one is chosen
<!-- SECTION:DESCRIPTION:END -->

## Implementation Plan

<!-- SECTION:PLAN:BEGIN -->
Rulings 2026-11-28: 1b (warn on an empty plain multi-word arXiv search, showing the query sent), 2a (create an empty harvest.log in every run), 3a (two slices under this task).

Slice 1: fold the description's and both comments' route findings into sources.md (and harvester.md where they concern the harvester); review waves; commit message.

Slice 2: harvester warning and harvest.log under LID: LLD, EARS (developer stops), edge audit, failing tests, code; review waves; commit message.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
2026-11-28 slice 1 (references): route findings from the description and both comments folded into sources.md, verification.md and harvester.md. Review fixes also carried a pace-precedence and retry-wait rule (GitHub's 6-second pace, a minute after its secondary limit) through the LLD, PRIOR-SRCH-013 (developer-approved), SKILL.md and the PRIOR-SRCH-013 eval grader. Five review waves; wave 5 accepted nothing. Deferred: AD-374, AD-375, AD-376. Review log: docs/review-log/2026-11-28-prior-art-search.md.

2026-11-28 slice 2 (harvester), under LID: LLD paragraphs and two Decisions rows; new PRIOR-SCR-147 (run files created empty at setup) and PRIOR-SCR-148 (phrase note on an empty arXiv search), narrowed after a blind divergence probe; PRIOR-SCR-086's get clause updated; tests first, then code; harvester.md updated. Two review waves; wave 2 found nothing.
<!-- SECTION:NOTES:END -->

## Comments

<!-- COMMENTS:BEGIN -->
author: d7b6ac42-ae0a-43d4-910b-471bd3b28ac7
created: 2026-11-22T00:15:00Z

---

The 2026-11-18 parallel-session search (docs/prior-art/2026-11-18-parallel-session-and-worktree-management.md) found more route behaviour for sources.md:
- the agent's web search tool ignored `site:`, so `site:codeberg.org` and `site:pypi.org` queries returned nothing from those sites;
- GitHub topic lookups for broad terms (claude-code, jujutsu) returned mostly spam topics, while lookups by a candidate's name (herdr, orca) found its plugin topics;
- jsDelivr's `resolved?specifier=main` returned `version: null` for GitHub repos, and the first tag it lists can lag the latest release;
- proxy.golang.org resolves a Go module's bare path to its v1 line, so a module now at `/v3` looks stale;
- libraries.io can list npm packages that have no published versions;
- npm searches on generic words (concurrency limit, monitor, dashboard) return unrelated SDKs, while naming the agent or Claude works;
- Hugging Face paper search results carry a `githubRepo` field, the quickest source of a paper's code link.

---

author: a83d57b3-ccde-4032-8a68-b0d049aa9a66
created: 2026-11-23T00:03:00Z

---

Route findings from the generated-views search (docs/prior-art/2026-11-19-generated-views-over-markdown.md): GitHub answered HTTP 403 "secondary rate limit" after about 15 repository searches sent 3 s apart, with primary quota still left; 6 s spacing with a back-off on "rate limit" ran clean for about 100 more. `gh search code` queries with several terms returned no hits even where the terms appear together; single names worked. libraries.io's `licenses` field holds whole license texts, so trim it with jq before reading the output.

---
<!-- COMMENTS:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Slice 1 (commit #351): the route findings from the description and both comments are in skills/prior-art-search/references (sources.md, verification.md, harvester.md); GitHub's secondary limit also changed the rate-limit precedence and retry-wait rules through the LLD, PRIOR-SRCH-013, SKILL.md and the eval grader. Slice 2: the harvester now creates queries.jsonl, records.jsonl, ledger.jsonl and harvest.log empty at run-directory setup (PRIOR-SCR-147), so every path its summary prints exists; and an arXiv search the connector sent as one exact phrase that comes back empty ends its summary line with the phrase sent and the form for separate terms (PRIOR-SCR-148). The quoting stays the connector's, per the 2026-11-28 ruling (LLD Decisions rows). Verified by tests in tests/test_harvester.py (failing first, then passing), mise run check (3201 passed) and lidc (no findings); each slice's review loop ended on a wave with nothing accepted (docs/review-log/2026-11-28-prior-art-search.md). Deferred from review: AD-374, AD-375, AD-376. Risk: the phrase note relies on the connector's quoting being visible in the recorded URL; if the fork stops quoting, the note stops appearing, which is the intended fallback.
<!-- SECTION:FINAL_SUMMARY:END -->
