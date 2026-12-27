---
id: AD-42
title: Choose the prior-art-search stop rule and developer-stop verdict wording
status: To Do
assignee: []
created_date: '2026-11-16'
updated_date: '2026-12-27T22:08:47Z'
labels:
  - issue
milestone: m-3
dependencies: []
references:
  - https://github.com/jmbowman/agentic_development/issues/260
  - https://github.com/jmbowman/agentic_development/issues/159
  - skills/prior-art-search/SKILL.md:84
  - skills/prior-art-search/SKILL.md:172
priority: high
type: decision
performer: human
effort: S
priority_set_by: agent
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
SKILL.md step 6 stops when a round adds no new serious candidate, which never fires in crowded fields (issues #159, #260). Proposals on the table: (a) #260: stop when no find in two consecutive rounds changes the verdict or shortlist, reported separately from the cap with open leads listed; (b) #159: tag each find (could change verdict, could change shortlist, improves a custom piece, borrow ideas, variant) and apply the rule per route kind, software vs literature; (c) the #98 evidence: a find counts only if it has a new mechanism plus evidence of depth, and an untagged find must not end the search until the candidates it would displace were read in source; (d) allow seeding from novel candidates of any earlier round. Also decide how the verdict reads when the developer stops after convergence (keep the converged verdict, state the stop and open leads) versus before convergence (inconclusive). Done means the developer picks one reading of each so the build item can proceed.

**Why it matters:** Unblocks cheaper prior-art searches: the cross-repo search spent about 5.3M subagent tokens past convergence.

**Why the developer:** chooses between competing readings of the stop rule and verdict semantics
<!-- SECTION:DESCRIPTION:END -->

## Comments

<!-- COMMENTS:BEGIN -->
author: d6ba4099-5780-4c99-ab21-c552eb23e7fa
created: 2026-12-07T05:31:56Z

---

The AD-336 external-tracker-blockers search (2026-12-06) hit the same problem again. Rounds 3 to 5 each added serious candidates (more Jira and Linear CLIs, then agent orchestrators with built-in wait conditions), but none changed the leading result. The developer stopped the search after round 5, so the verdict became inconclusive. Each round cost about 170–190k subagent tokens. See docs/prior-art/2026-12-06-external-tracker-blockers.md, Snowball rounds.

---

author: claude-code 581f3e60-1a92-497f-a76b-e9b092bab173
created: 2026-12-27T22:08:47Z

---

The AD-90 search (2026-12-25, docs/prior-art/2026-12-25-report-and-record-validation.md, Snowball rounds) is more evidence. It took eight software rounds and found 50 serious candidates. The base of the verdict was known from round 1, and the last candidate to reach the top three came in round 5. Rounds 6 to 8 added 12 more serious candidates, and none changed the verdict. The definition of a serious candidate was narrowed twice during the run, from round 2 and again from round 7, to one that could change the verdict. The literature search stopped at round 7 on a rule close to proposal (a): the first round with no paper that would change the design.

---
<!-- COMMENTS:END -->
