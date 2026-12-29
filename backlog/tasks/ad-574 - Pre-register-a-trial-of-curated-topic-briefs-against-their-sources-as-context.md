---
id: AD-574
title: Pre-register a trial of curated topic briefs against their sources as context
status: To Do
assignee: []
created_date: '2026-12-28T15:06:51Z'
updated_date: '2026-12-28T15:07:16Z'
labels: []
milestone: m-8
dependencies: []
references:
  - docs/prior-art/2026-12-25-coordination-practices-for-agents.md
  - docs/intent/knowledge-base/knowledge-base-design.md
  - docs/wiki/what-agents-follow.md
priority: medium
type: eval
ordinal: 145000
performer: agent
agent_tier: strong
effort: M
priority_set_by: agent
sessions:
  - agent: claude-code
    id: 5d1f59d7-5eeb-45e6-86e1-b98e5b50a95e
    role: created
    date: '2026-12-28'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
A fresh session shares only what it is handed, so the agent-side counterpart of a team's shared mental model is a written one: a curated page per topic that sums up what the repo's notes, cloned references and experiment results say, loaded as context when the topic comes up. This repo's wiki (`docs/wiki/`, one page per topic) has such a page already. The coordination-practices note's search ran no query for a comparison of a curated, topic-specific brief with its sources, and found none. The nearest comparisons it found are of a summary written within one task with the material it sums up, and they disagree: a model-written lesson showed no advantage over the transcript it summarises (an abstract), and handoff notes cut a successor's rediscovery less than the raw trace did, while subagents given a brief conformed as well as those shown the whole request. Written context of other kinds cut both ways too. For: a recorded team decision stopped a fresh session repeating a mistake, in a small pilot. Against: in the same paper, routing the one needed fact to an agent didn't improve accuracy over a long context, and its value was cost and fitting the window; generated context files that are always loaded added cost without a gain; agents followed a stale instruction file over the code (an abstract); and over half the managers surveyed said a lessons database's processes didn't let them retrieve the right lesson when they needed it. The note's papers table has each paper, under 2d, 6c, 7c or 7e.

Plan a controlled comparison here. Pick topics that have a wiki page and the notes it sums up (`docs/wiki/what-agents-follow.md` and its four notes, for one). Give matched research or planning tasks to sessions that get the brief, the source notes, or neither, and record the tokens each uses and whether its answer agrees with the sources on questions set in advance. A brief earns its place if it costs far fewer tokens than its sources for answers that agree with them as often.

**Why it matters:** a wiki page that sums up notes is worth writing and keeping current only if a session given it answers as well as one given the notes, for less. Nothing here or in the papers found has measured that.

**Why an agent:** it is design and case-building; the developer runs the paid runs from the commands the trial ends with.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 The trial's question, cases, metric, repetitions and keep-or-drop rule are written down before any run: tokens used, and agreement with the sources on set questions, for sessions given the brief, the source notes, or neither
- [ ] #2 The cases include one where the brief is stale against its sources and one where the task needs a detail the brief leaves out
- [ ] #3 The trial ends with the commands for the developer to run, and two tasks exist: one for the developer's runs, and one for their triage that depends on it
<!-- AC:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
2026-12-28: Before designing the trial, search for the comparison by name: a curated or topic summary, a wiki, a knowledge base or documentation given as context, against the material it sums up. The coordination-practices note's search was organised by seven failures and ran no such query, so its finding none is not a result. Read too Appendix B of Evaluating AGENTS.md (context files where the repository's other documentation was removed), which that note's read state doesn't cover.

2026-12-28: AD-167 writes the template a pre-registration follows, with the A/A run that gives the noise bar. Use it if it exists by then. Otherwise write this pre-registration to fit what AD-167 describes, a noise bar included: with a few runs per arm, "agree as often" can't be judged without one.

2026-12-28: Use more than one topic. In the preregistered handoff study the note cites, whether subagents did better with a brief or with the whole request varied across three task sets and no difference held, so a result from one topic's pages wouldn't show much.
<!-- SECTION:NOTES:END -->
