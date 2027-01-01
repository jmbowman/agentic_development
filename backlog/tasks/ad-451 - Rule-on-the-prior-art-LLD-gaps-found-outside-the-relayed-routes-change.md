---
id: AD-451
title: Rule on the prior-art LLD gaps found outside the relayed-routes change
status: To Do
assignee: []
created_date: '2026-12-07T03:13:56Z'
updated_date: '2027-01-01T15:52:09Z'
labels: []
milestone: m-3
dependencies: []
references:
  - docs/intent/prior-art-search/prior-art-search-design.md
priority: low
type: chore
ordinal: 96000
performer: agent
agent_tier: moderate
effort: M
priority_set_by: agent
sessions:
  - agent: claude-code
    id: 1a433699-d43c-4800-84e8-4156f690bdf6
    role: created
    date: '2026-12-06'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The edge-case probe's second run on the prior-art-search LLD (2026-12-06, relayed-routes slice; report kept in that session's tmp/review-waves/prior-art-search/probes/edge-case-2.md) traced whole sections that the slice touched in one sentence, and found gaps in text the slice didn't change. Each needs a ruling (fix the LLD, an EARS line, or reject): (1) the agent's own read of a malformed or non-string settings file, which the harvester treats as a setup error (Access configuration); (2) a settings file that is already tracked, or a host that isn't a git repo, where adding the ignore line fixes nothing; (3) whether a yes to adding the ignore line makes the run read the file; (4) output of the agent's own keyed commands that echoes the value (error bodies, redirects to another host); (5) license evidence for a hosted service or closed-source tool, which has terms of service and no license file, yet may be built on; (6) where clones and registry archives go in a sandboxed shell that can write only inside the host repo (Verification > Source; relevant where the agent reaches only a forge); (7) the Report section's 'a quick pass, which saves no note' against 'saving a note is optional'; (8) which note sections a findings note leaves out; (9) what an unaudited report recommends and contains; (10) the claim that the agent and the harvester always agree on keyed access, when the harvester finds the settings file from its working directory and may run outside the host repo.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Each gap listed here, those in the notes included, has a ruling recorded, and the ones ruled for a fix are fixed in the LLD and specs
<!-- AC:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Also: (11) no spec states the 'only' in the Gaps in the search row: an unavailable route or a reached cap blocks only build and leaves any other verdict standing (decision-coverage run 3 of the relayed-routes slice). The relay's own case is in PRIOR-RLY-027.

2027-01-01 (edge-case probe run 18, during AD-477), more gaps to rule on: (12) a uv that is installed but fails (an unwritable cache in a sandboxed shell, or no network) leaves the agent with no settings file while the harvester, rerun with its own cache, reads it (Access configuration); (13) after "set it up now", a message that is a question rather than "done" has no rule, where the paper request says to answer and keep waiting; (14) nothing says whether a setting state read at the start holds when the file changes during the run; (15) Testing says the trigger cases run with the plugin only, while evals/README.md says the offline and online commands also run them in both arms; (16) the Open Questions bullet on sharing services says OpenAlex and Semantic Scholar get every request through the harvester, which fails while the fallback to the agent's own requests stands (AD-95). Run 18 also met gaps 1 to 4 again.

2027-01-01 (wave 57, during AD-477): (17) PRIOR-SRCH-008, step 5 and SKILL.md's step 5 need two differently worded queries for *searched* and exempt only Semantic Scholar, so a route selected only to look up one known candidate (LibHunt's alternatives page, or ecosyste.ms's dependents) can't honestly end as searched. Suggested fix, in all three: "or, for a route selected only to look up known candidates (LibHunt, or ecosyste.ms when only a serious candidate published as a package triggers it), with a lookup of each candidate it was selected for, up to the route's request limit, each recorded in place of a query". references/relay.md (the rules block and the return check) and the design's two Relayed routes passages state the two-query rule too, with no exemption.

2027-01-01 (edge-case probe run 19, during AD-477), claims in Decisions rows to correct: (18) "Harvester base" says that the fork's limiter is also proposed upstream, while Harvester, Base says it is to be proposed once the harvester works; (19) "How a quick-pass report's rules reach the agent" says that output rules held once moved into the template, while the process lesson it cites says they mostly held in another skill and broke again in this one; (20) "What lets a failed query run again" says only a later round, while Harvester lets a query that ended `invalid input` or `client error` be corrected at once; (21) "Private content" says that a note in a private repo is read only by people who can see its sources, while Report lets it cite other private repositories; (22) "How the note's sections are kept consistent" gives about half a million tokens a wave, while one of its two notes ran from 93k to 514k.
<!-- SECTION:NOTES:END -->
