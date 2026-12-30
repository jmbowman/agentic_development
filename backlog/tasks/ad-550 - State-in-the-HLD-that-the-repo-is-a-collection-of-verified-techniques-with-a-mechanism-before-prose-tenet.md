---
id: AD-550
title: >-
  State in the HLD that the repo is a collection of verified techniques, with a
  mechanism-before-prose tenet
status: To Do
assignee: []
created_date: '2026-12-25T05:33:35Z'
updated_date: '2026-12-29T23:46:29Z'
labels: []
milestone: m-6
dependencies: []
references:
  - docs/high-level-design.md
  - docs/wiki/what-agents-follow.md
  - docs/prior-art/2026-12-23-following-loaded-instructions.md
  - docs/prior-art/2026-12-25-skill-authoring-methods.md
priority: high
type: docs
ordinal: 145000
performer: agent
agent_tier: strong
effort: S
priority_set_by: agent
sessions:
  - agent: claude-code
    id: 619befc2-5358-407d-90e6-101eef663a4d
    role: created
    date: '2026-12-25'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The developer set the aim on 2026-12-25: this repo is not only a collection of skills for agentic software development, but a collection of verified techniques for better agentic software and skill development, applied to itself, and used while a skill is written rather than to repair it afterwards. The HLD does not say so: its problem, approach, goals and success metrics are about shared templates, config, skills and guardrails. Skills have also grown by prose: SKILL.md of prior-art-search went from 2,371 words (2026-10-20) to 14,620 (2026-12-25), and of session-wrap-up from 1,195 to 8,554, while AD-400 found good evidence that fewer rules at once are followed better. Wording for the purpose, a goal, the tenet, the evidence levels and a success metric was drafted for the developer in session 619befc2 on 2026-12-25; start from their reaction to it, recorded in the notes here.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 The HLD states the purpose, a goal for authoring techniques, and a tenet on choosing a mechanism before prose, in wording the developer approved
- [ ] #2 The HLD defines levels of evidence for a technique, so that verified means tested here
- [ ] #3 A success metric can show the aim failing, with its baseline recorded
- [ ] #4 docs/wiki/what-agents-follow.md labels its techniques with those levels
<!-- AC:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Draft wording, shown to the developer on 2026-12-25 and not yet approved. Problem, a new last paragraph: "Skills fail the same way. Agents follow a skill written as prose unreliably, and repairing it one failed eval at a time adds rules until fewer of them are followed. What does work is known in pieces, scattered over papers and projects and mostly tested on other agents, so it rarely reaches a skill while it is being written." AD-551 may find methods that already gather it, which would change this sentence.

Approach, first paragraph: this repo holds three things, the third being "a collection of techniques for developing software and skills with agents, each with the evidence that it works. This repo builds its own skills and process with them, which is where they are tested."

Goal: "A skill is designed from the techniques before its text is written, so that it does what it is for after a few rounds of evals and review."

Tenet 12: "Mechanism before prose. Where a script, a check of the result or a required step can hold a requirement, use it, even though a sentence is cheaper to write. Prose is for judgment." It goes last so that no tenet is renumbered and self-contained (7) and portable (8) skills win over it.

Glossary, levels of evidence: an idea (reasoned or borrowed, untested on agents); supported elsewhere (tested on agents, not here); tried here (better in evals here, in too few runs to be sure); verified here (better than its baseline here by a margin chance rarely gives, with the opposite case tested too).

Success metric: "Skills right sooner. Falsified by a new skill, written with the method, that takes more than five rounds of evals and repair to meet its basic intent, or whose text passes its budget." Baseline: prior-art-search had 26 numbered eval runs by 2026-12-23, and in the latest results that day 10 of its 34 cases with counted runs had no failure.

Open for the developer: the bar for verified here, and the number of rounds in the metric. With a two-sided Fisher exact test at 0.05, the always-loaded rule (0 of 3 to 3 of 3, p = 0.1) is only tried here, while the description change (0 of 9 to 7 of 9, p = 0.002) is verified.

2026-12-25 rulings: the developer keeps the strict bar for verified here, since promising techniques will be used often and gather runs, and accepts the rest of the draft wording for now, five rounds and the last rank for the tenet included.

Also asked for: the aim should cover speed as well as reliability, that is, faster to learn from prior art, to write a skill that works fairly reliably, to review it (through a diagram or a data model instead of long specs that say the same), and to run evals and feed their findings back. Word this in the problem and goal.

Baselines measured that day. Review: the design and specs of prior-art-search are 75,753 words with 445 specs, for 37,152 words of shipped skill text. Agent work in the dated review-log files since 2026-11-22, as each row reports it: probes and the waves over HLD, LLD and specs took 66.6M tokens and 1,059 minutes; code waves 31.9M and 529 minutes; 47 eval runs $179 and 759 minutes. The log does not record the time the developer spends.

2026-12-29: AD-551 is done (docs/prior-art/2026-12-25-skill-authoring-methods.md), and the drafted problem sentence can stand. Many methods gather advice on writing skills, but none found chooses among a script, a checked record, a named action, an always-loaded rule and prose for each requirement. Nor was a test found that shows either method in the verdict makes better skills than another way of writing them.
<!-- SECTION:NOTES:END -->
