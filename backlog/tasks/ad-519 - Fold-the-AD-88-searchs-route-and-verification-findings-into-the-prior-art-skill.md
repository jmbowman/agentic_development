---
id: AD-519
title: >-
  Fold the AD-88 search's route and verification findings into the prior-art
  skill
status: To Do
assignee: []
created_date: '2026-12-17T06:14:46Z'
updated_date: '2026-12-23T22:13:45Z'
labels:
  - prior-art
milestone: m-3
dependencies: []
references:
  - docs/prior-art/2026-12-17-repo-enrichment-for-candidates.md
  - skills/prior-art-search/references/sources.md
  - skills/prior-art-search/references/verification.md
priority: low
type: chore
ordinal: 113000
performer: agent
agent_tier: moderate
effort: S
priority_set_by: agent
sessions:
  - agent: claude-code
    id: 5d4c3158-f113-46f4-8b12-5101015f6f21
    role: created
    date: '2026-12-17'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The AD-88 search (docs/prior-art/2026-12-17-repo-enrichment-for-candidates.md) found facts that skills/prior-art-search/references/sources.md and verification.md leave out. The note's Limitations section records the first three and the npm 404s; the rest come from the search's run records and its subagents' notes, which weren't kept. The facts: a repo's pushed_at can run months ahead of its HEAD commit date (openteamsinc/spdx_matcher: default-branch HEAD 2025-06-13, pushed_at 2026-06-29 from another ref), so H2 (maintenance) judged by pushed_at alone overstates it, and the HEAD commit date should be read too; GitHub's /repos/<o>/<r>/license answered NOASSERTION for files it couldn't parse (a .toml chosen as the license, a Markdown Apache-2.0), so its license field can't stand in for reading the file; a README's install line (npm install -g X) isn't evidence of registry presence (nrtw and Jeremi-code/RepoVet both 404 on npm); GitHub code search for a short or unusual tool name in README.md returns mostly fuzzy matches (failurechecker for lurecheck), while a candidate's own repo topics and its owner org's repo list gave better leads; agent skills often undersell their scripts in the README (reuse-first's fork_of appears only in search.py), so read the scripts folder; a registry lookup by repository URL (ecosyste.ms packages/lookup) returns unrelated packages that claim the repo, so a back-link check needs a name filter. Also: a subagent sent 32 requests to a service that answered 403 to each, because its loop didn't check each status before the next request, which the subagent rules block already forbids; consider whether the rules block needs a stronger cue (for example, an example loop that stops at the first 401 or 403).
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 sources.md and verification.md state each of these facts, or the task says why one is left out
- [ ] #2 mise run check passes
<!-- AC:END -->

## Comments

<!-- COMMENTS:BEGIN -->
author: 5d4c3158-f113-46f4-8b12-5101015f6f21
created: 2026-12-23T22:13:45Z

---

From the AD-88 search's review loop: the subagent rules block in SKILL.md (Working in parallel) carries no record field names, so subagents used different ones (query vs queries, depth vs read_depth, value vs claim, status vs state), and every later reviewer and triage agent had to work out each file's shape before filtering. Subagents also saved source reads flat or renamed (scratch/github-r2/reads/<owner_repo>/src/<file>, scratch/r5/src/<prefix>-<file>), so a note's path:line citations could be matched to saved files only with find. Consider pasting the record shapes, field names included, into the block, and having subagents keep repo-relative paths for saved reads.

---
<!-- COMMENTS:END -->
