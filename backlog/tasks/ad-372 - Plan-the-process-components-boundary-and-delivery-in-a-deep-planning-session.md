---
id: AD-372
title: Plan the process component's boundary and delivery in a deep-planning session
status: Done
assignee: []
created_date: '2026-11-27T21:43:20Z'
updated_date: '2026-12-10T13:15:13Z'
labels: []
milestone: m-6
dependencies:
  - AD-371
references:
  - docs/high-level-design.md
  - docs/decisions/review-wave-stopping.md
  - docs/decisions/checkpoint-cadence.md
  - docs/prior-art/2026-12-06-shared-guidance-delivery.md
  - docs/decisions/process-component.md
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
  - agent: claude-code
    id: 55762320-b9ff-4b7d-9688-1e4c795eda1a
    role: finished
    date: '2026-12-10'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The HLD plans review-wave orchestration, a spec-review loop and other process guardrails as separate components, and says process guidance ships as skills in the skills package. The synthesis treats spec review, edge audit, tests first, fix loops, review waves, triage, the ledger and commit gates as one connected process whose parts feed each other (findings routed back up the arrow, the ledger feeding the stop check and the merge gate), so one process component with a single entry point may fit better than a skill per stage. How its guidance reaches template consumers and gets used by default is also unsettled. Using AD-371's results, choose the component boundary and the delivery and loading mechanism through LID Phase 1 (options sketched, the developer selects), then update the HLD and re-scope the tasks that build process pieces (AD-163, AD-164, AD-175, AD-177, AD-178, AD-180, AD-193, AD-199, AD-214, AD-215). Done when the developer has ruled and the HLD records it.

**Why it matters:** Every process slice depends on where its guidance lives and how agents find it.

**Why the developer:** an HLD-level choice between options; suited to a deep-planning session
<!-- SECTION:DESCRIPTION:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
AD-437 (template skills absent from project cloud threads and multi-repo sessions, which run no repo hooks) bears on what the always-loaded guidance can point to; see the AD-371 note's Verdict.

From the AD-371 review (wave 4, deferred W4-10): whichever authoring route is ruled (guidance authored in the skills package with the sync piece, or in the template), its recurring hand edit on update PRs (a switch added or renamed in copier.yml; or the guidance edit on an apm bump PR) is not among the HLD's "Zero hand edits per release" exceptions. The ruling should add it there, or count it against the 1-in-10 bar, and compare the routes in that unit. The template route can carry the guidance edit on the apm bump PR itself, one PR rather than two. Holding tenet 9 with APM compile also waits on reading whether the package's .apm/instructions/ reaches consumers' apm_modules/ (see the note's Verdict).

From the AD-371 review (wave 5, deferred W5-10), for the build that follows the ruling: under the blend (guidance authored in the skills package as a Jinja source and synced into the template), that source must sit outside every path APM deploys: not a *.instructions.md under .apm/instructions/ (apm install globs those: src/apm_cli/integration/instruction_integrator.py:98-110 at APM 787a97c) and not under the plugin's skills/. Otherwise consumers get an unrendered second copy. Under the APM-install route the reverse holds: the guidance is the deployed instruction files themselves.

From the AD-371 review (wave 7, deferred W7-7): under the blend, the sync step in each template repo pushes onto Renovate's apm bump branches, so each template repo needs a workflow on those PRs that pushes with the GitHub App installation token, the App's private key as a repository secret, and the App's commit author in the shared preset's gitIgnoredAuthors (as for lock-refresh: HLD, "Lock files are committed, and refreshed on update PRs"). copier-python has only ci.yml today. The step copies text and runs no delivered config, so it needs no safe-mode split.

From the AD-371 review (wave 8, deferred W8-5): if the ruling takes APM install to .claude/rules/, lock-refresh with its GitHub App and key becomes required onboarding in every consumer. Today copier-python renders that workflow only when lock_refresh_app_client_id is set (copier.yml:37-43), and its steps run only when a mise lock is tracked. The workflow would need an APM path that runs either way, and the template's .config/copier-python/.gitignore (which ignores /.claude/) must stop ignoring the deployed rules. Without the App, sessions that run no hooks silently lack the guidance.

From the AD-371 review (wave 8, deferred W8-8): when designing the blend's template-repo sync step, weigh running apm install in the template repo and committing the per-rule files it deploys, against reading the guidance file at the locked commit. Its preconditions: the unread package-type question (whether the package's .apm/instructions/ survives install), how copier update treats a newly _excluded file in existing consumers, and per-rule _exclude switches for overrides.
<!-- SECTION:NOTES:END -->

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

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
The developer ruled on all five questions (docs/decisions/process-component.md, status accepted): a delivery-process sub-HLD with a leaf per mechanism; one delivery-loop skill with an always-loaded core of rule files; the core installed with the skill and loaded through a directory link under .claude/rules/, with the cloud SessionStart hook printing it as a best effort; tenet 9 clarified rather than given an exception; overrides by claudeMdExcludes in the repo's own settings. The HLD records the ruling (Process guardrails, the Process row, the key design decision on process guidance, tenet 9, Versioning, the zero-hand-edits exceptions), as do the checkpoint and review-wave decisions and the review log README. The obligated tasks were created (AD-483 to AD-490) or re-scoped, and the copier-python draft load-the-delivery-loop-core-and-offer-the-checkpoint-cadence was written. The brief-writing lessons in this task's comments move into the skill with AD-486. Reviewed in a review loop; see docs/review-log/.
<!-- SECTION:FINAL_SUMMARY:END -->
