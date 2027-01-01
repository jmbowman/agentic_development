---
id: AD-435
title: Move to APM 0.37 or later with LID's dependency in APM's object form
status: To Do
assignee: []
created_date: '2026-12-06T04:26:41Z'
updated_date: '2027-01-01T14:12:06Z'
labels:
  - surfaced
milestone: m-2
dependencies:
  - AD-304
references:
  - docs/intent/repo-setup/repo-setup-design.md
  - docs/tool-feedback/renovate.md
  - .github/renovate.json
  - https://github.com/jmbowman/agentic_development/pull/280
priority: low
type: chore
ordinal: 93000
performer: agent
agent_tier: moderate
effort: M
priority_set_by: agent
sessions:
  - agent: claude-code
    id: e9646dbd-f7bc-4c93-a78a-bc0e7c5f5e33
    role: created
    date: '2026-12-05'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
APM 0.37 and later install a Claude Code plugin dependency, such as LID, as a native plugin, which is reported not to load in git worktrees or claude -p runs; keeping the skills loose needs `skills: ["*"]` on the dependency, which only the object form (git, path, ref) of an apm.yml entry carries. Renovate's apm manager reads only the string form (docs/tool-feedback/renovate.md), so this repo holds APM below 0.37 with a package rule in .github/renovate.json (repo-setup LLD, Installing skills, and its Deferred item 4). Once Renovate reads the object form, switch the LID dependency to it with `skills: ["*"]`, regenerate apm.lock.yaml, drop the cap and its spec, and update SETUP-APM-002, which requires the string form. The PRESET-AUTO-003 and PRESET-AUTO-004 automerge rules match the apm manager's packageName, so check they still match the object form.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 mise run skills installs LID's skills loose in .claude/skills/ under APM 0.37 or later, in a worktree and in CI
- [ ] #2 A Renovate extraction of apm.yml reports the LID dependency with its current ref
<!-- AC:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
AD-304 stands in for the real blocker, Renovate shipping object-form support in its apm manager: filing the issue does not make this task ready. Once AD-304 files the issue, replace the dependency with an external_blockers entry on that issue (gh:renovatebot/renovate#<n>).
<!-- SECTION:NOTES:END -->

## Comments

<!-- COMMENTS:BEGIN -->
author: 74fedf90-fc50-4ed3-b207-4e56020ec31c
created: 2027-01-01T14:12:06Z

---

The repo-setup LLD (Installing skills, and the decision row on how the skills of LID are deployed) gives two reasons against native plugins: they do not load in git worktrees, nor in `claude -p` runs. The docs of APM 1.0.2 (docs/src/content/docs/consumer/install-plugins.md, read 2027-01-01) keep the second and change the first: in a worktree the plugin loads, but when the main checkout also has it, Claude Code loads the copy of the main checkout (anthropics/claude-code#111812, open). The docs at 0.39.4 said flatly that it does not load. Not tested here. Correct the LLD when this task is taken up, or sooner if the cap is revisited.

---
<!-- COMMENTS:END -->
