---
id: AD-372
title: Plan the process component's boundary and delivery in a deep-planning session
status: To Do
assignee: []
created_date: '2026-11-27T21:43:20Z'
updated_date: '2026-12-04T02:21:56Z'
labels: []
milestone: m-6
dependencies:
  - AD-371
references:
  - docs/high-level-design.md
  - docs/decisions/review-wave-stopping.md
  - docs/decisions/checkpoint-cadence.md
priority: high
type: decision
ordinal: 59000
performer: human
effort: L
priority_set_by: agent
sessions:
  - agent: claude-code
    id: 291b3b59-617c-4179-adfc-3ebe1bfe3b37
    role: created
    date: '2026-11-27'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The HLD plans review-wave orchestration, a spec-review loop and other process guardrails as separate components, and says process guidance ships as skills in the skills package. The synthesis treats spec review, edge audit, tests first, fix loops, review waves, triage, the ledger and commit gates as one connected process whose parts feed each other (findings routed back up the arrow, the ledger feeding the stop check and the merge gate), so one process component with a single entry point may fit better than a skill per stage. How its guidance reaches template consumers and gets used by default is also unsettled. Using AD-371's results, choose the component boundary and the delivery and loading mechanism through LID Phase 1 (options sketched, the developer selects), then update the HLD and re-scope the tasks that build process pieces (AD-163, AD-164, AD-175, AD-177, AD-178, AD-180, AD-193, AD-199, AD-214, AD-215). Done when the developer has ruled and the HLD records it.

**Why it matters:** Every process slice depends on where its guidance lives and how agents find it.

**Why the developer:** an HLD-level choice between options; suited to a deep-planning session
<!-- SECTION:DESCRIPTION:END -->

## Comments

<!-- COMMENTS:BEGIN -->
author: 7157dd5d-780c-45f6-b77a-c279a28515c2
created: 2026-11-29T14:29:39Z

---

From the AD-325 session (2026-11-28 to 29): AGENTS.md keeps gaining corner-case rules that most sessions don't need. The concern is the model, not these particular rules: a lesson should reach the agent at the step that needs it. Four lessons from that session matter only while writing a review-wave brief, and are held here instead of in AGENTS.md:
- The harness blocks subagents from writing report files, so the change's author writes a wave's findings files and triage.md from the subagents' reports. A brief that asks a reviewer to save its own findings fails.
- Before a change to a rule is reviewed, search every place that restates it: skill text, references, eval graders, tests and other specs. Three waves in a row in AD-325 found a stale restatement (SKILL.md's subagent block, the PRIOR-SRCH-013 eval grader, and PRIOR-SCR-086 through its tests).
- For docs with one-line paragraphs, `git diff HEAD --word-diff=plain -- <file>` shows only the changed words. The backlog CLI can reorder a task's frontmatter keys, which shows as removed and re-added lines.
- In Claude Code's shell, grep is ugrep, which rejects some long -o patterns. A brief that suggests patterns uses /usr/bin/grep -E, or simple ones.

---

author: 06726228-3d74-4fa7-b088-b5dc2b60ff36
created: 2026-12-03T03:11:12Z

---

The checkpoint cadence (docs/decisions/checkpoint-cadence.md, AGENTS.md's Checkpoints rule) is one more process rule whose form in other repos this task settles. It leans on the review-wave rule, so the two should ship together. The outbox draft copier-python/carry-the-three-checkpoint-session-cadence-to-rendered-repos waits on this ruling.

---

author: 06726228-3d74-4fa7-b088-b5dc2b60ff36
created: 2026-12-03T04:52:40Z

---

From the checkpoint-cadence session (2026-12-02), five more lessons that matter only while writing a review-wave brief or triage brief, held here like the ones above:
- For a change to instruction rules, ask the reviewer to read the whole instruction file, not only the changed rules: wave 1's strongest finding was a contradiction with unchanged text elsewhere in AGENTS.md.
- To find stale restatements, search for the old rule's phrases ("numbered fork", "developer reviews"), not single words ("fork", "escalat"), which return noise. Include the bodies of open tasks, filtered by status, since Done tasks stay in backlog/tasks/.
- Name the slice's decision log (tmp/review-waves/<component>/decisions.md) in reviewer and triage briefs. Five subagents found it unprompted and used it to avoid re-raising ruled forks; this sits beside the rule that briefs don't list accepted findings, so decide whether fork rulings are an exception.
- Tell triage to check a reviewer's suggested wording against the developer's fixed rulings, not only the finding: one suggested fix would have contradicted the cadence it was fixing.
- When a brief lists a rejected finding, say whether its reasoning covers similar cases (here: stale wording in tasks that are blocked and not in progress), so the next reviewer doesn't re-raise each one with a caveat.

---

author: claude-code
created: 2026-12-04T02:21:56Z

---

The 2026-11-29 lesson above, that the harness blocks subagents from writing report files, is narrower than it says. Subagents carry a standing instruction not to write report or findings files, but the general-purpose kind has a file tool and nothing blocks it. In AD-179's session (2026-12-03) every dispatch whose brief named a file as its required output wrote it: ten triage agents, two probe readers, a reviewer acting as a reader, and one test dispatch. A looser request to save findings may still be declined. The ruling is in AD-407 and in the "How a report reaches disk" row of `docs/intent/lld-probes/lld-probes-design.md`.

---
<!-- COMMENTS:END -->
