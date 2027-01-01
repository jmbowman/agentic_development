---
id: AD-439
title: Correct the prior-art search's OpenAIRE and GitHub repository-search tactics
status: Done
assignee: []
created_date: '2026-12-06T15:56:41Z'
updated_date: '2027-01-01T18:49:28Z'
labels: []
milestone: m-3
dependencies: []
references:
  - docs/prior-art/2026-12-06-rust-in-agent-skills.md
  - skills/prior-art-search/references/sources.md
priority: medium
type: bug
ordinal: 93000
performer: agent
agent_tier: moderate
effort: S
priority_set_by: agent
sessions:
  - agent: claude-code
    id: 508d2c98-c8ba-47b8-ace4-f22694e7f70f
    role: created
    date: '2026-12-06'
  - agent: claude-code
    id: ac64b383-1890-476b-ac16-8ce8f64bea31
    role: finished
    date: '2027-01-01'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The AD-101 search (docs/prior-art/2026-12-06-rust-in-agent-skills.md) found two route tactics in skills/prior-art-search/references/sources.md that no longer work as written. OpenAIRE's graph endpoint (api.openaire.eu/graph/v1/researchProducts) answered HTTP 405 'No static resource' to every form tried on 2026-12-06, in two rounds, while the legacy api.openaire.eu/search/publications?keywords=...&format=json endpoint answered (its JSON nests values under "$" keys). GitHub repository search through `gh search repos` returned empty or short pages while exiting 0 (e.g. 0 hits for 'claude hooks rust' where `gh api search/repositories` reported 224), so subagents following the tactic verbatim would under-search silently. Check the services' own docs and changelogs first, then correct the tactics; a gh bug belongs in docs/tool-feedback/.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 sources.md gives an OpenAIRE request form that answers on the date the task is done, with how to read its JSON
- [x] #2 sources.md's GitHub repository search tactic uses a form whose result count matches the REST API's total_count, or names the gh behaviour and its workaround
- [x] #3 SKILL.md says whether an open-access paper left at *abstract only* belongs on "Worth retrieving manually" (the AD-101 note read the list as covering only papers with no legal copy)
<!-- AC:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
2026-12-24: AD-533 answered criterion #3: the skill reads an open copy that a script can download, and lists a paper whose legal copy refused a script, with the link to that copy (SKILL.md, Papers and approach needs; references/papers.md). Criteria #1 and #2 are still open.
<!-- SECTION:NOTES:END -->

## Comments

<!-- COMMENTS:BEGIN -->
author: 5d1f59d7-5eeb-45e6-86e1-b98e5b50a95e
created: 2026-12-29T19:11:17Z

---

On 2026-12-25 the graph endpoint's v2 path (/graph/v2/researchProducts) answered with the same fields where v1 still returned HTTP 405; its descriptions field carries abstracts (AD-554).

---

author: claude-code 45004644-dea7-446b-aef6-ab7f3231680d
created: 2026-12-30T00:22:29Z

---

A likely cause of the empty pages: `gh search repos "<several words>"` sends the words as one exact phrase, and that is the form references/sources.md gives. On 2026-12-29, "prune agent instructions" in quotes returned nothing, while the same words as separate arguments returned results (the API counts 7). Round 5 of the AD-551 search lost four of its five queries this way.

---
<!-- COMMENTS:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
OpenAIRE's row uses /graph/v2/researchProducts, which answered on 2027-01-01, and says where its JSON holds the title, abstract, access label and links. GitHub searches go through gh api, whose total the command prints; gh search was sending several words as one exact phrase (see the GitHub search section of sources.md and the design's Decisions row GitHub search command).
<!-- SECTION:FINAL_SUMMARY:END -->
