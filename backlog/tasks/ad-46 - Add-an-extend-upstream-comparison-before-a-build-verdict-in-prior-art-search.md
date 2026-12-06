---
id: AD-46
title: Add an extend-upstream comparison before a build verdict in prior-art-search
status: Done
assignee: []
created_date: '2026-11-16'
updated_date: '2026-12-05T06:17:44Z'
labels:
  - issue
milestone: m-3
dependencies: []
references:
  - https://github.com/jmbowman/agentic_development/issues/202
  - skills/prior-art-search/SKILL.md
  - docs/prior-art/2026-10-30-change-presentation.md
priority: medium
type: feature
performer: agent
agent_tier: strong
effort: M
priority_set_by: agent
sessions:
  - agent: claude-code
    id: 304e2af8-69e1-4b52-8443-a9128726558d
    role: worked
    date: '2026-12-03'
  - agent: claude-code
    id: 304e2af8-69e1-4b52-8443-a9128726558d
    role: finished
    date: '2026-12-05'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Issue #202: step 10 (Evaluate blends) never asks whether finalists' gaps could be closed by extending them, which conflicts with HLD tenet 2. Before a build verdict or a custom piece larger than small, for each verified finalist and each missed requirement, classify the gap as additive (extension point exists; cite path:line and size S/M/L) or fundamental (with evidence); for additive gaps record upstream receptiveness (outside PRs among recent merges, median time to merge, open-PR backlog, whether the gap's issue exists and the maintainer's stance, AI-contribution policy). Prefer build on (extend upstream) with a fork as fallback. Needs a LID pass: design in docs/intent/prior-art-search/, EARS specs, tests and an eval case.

**Why it matters:** Keeps searches from recommending new tools whose gaps are small missing features upstream.

**Why an agent:** skill, spec and test edits following a written proposal
<!-- SECTION:DESCRIPTION:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Delivered with AD-47 as one slice. Before a verdict that nothing fits, or a blend with a medium or large custom piece, the skill now compares building with extending what it found (the gap comparison, step 10): it reads on in any class of near-fits with no verified member, classifies each finalist's gaps additive or fundamental, records routes and what the build would duplicate, and keeps the build only with a stated reason against each finalist that has an additive gap. Routes are recommended in the order wrap or extend, contribute upstream with a fork, fork alone. An upstream receptiveness record (five fields, read with gh api commands in references/verification.md) decides between contributing and forking through seven questions; a ban on AI-assisted code, or a rule that a person writes the text, is passed on as a condition, and a contribution can be proposed as an issue. The skill never writes to a candidate's project. Design and specs: docs/intent/prior-art-search/ (PRIOR-CLS-028 to PRIOR-CLS-044, PRIOR-CLS-046, PRIOR-CLS-047, PRIOR-CLS-052 to PRIOR-CLS-054, PRIOR-RPT-011, PRIOR-RPT-013, PRIOR-RPT-014). Verified by: mise run check (3459 tests), the forge commands run read-only against public repositories, an intent review loop and a delivery review loop that each stopped with nothing accepted. Not yet verified: the behavior evals. The offline case gap-comparison has never been run (AD-423, AD-424), and the rules that need a live forge are graded only when an online run meets them (AD-76, AD-77). Known limits, each with a task: a reason by reference between finalists (AD-413), a case that stages a careless build verdict (AD-414), the no-writes-upstream grader (AD-426), and organisation staff with private membership counted as outside contributors (AD-427).
<!-- SECTION:FINAL_SUMMARY:END -->
