---
id: AD-580
title: >-
  Let APM 0.36 and later install the skills package: drop its links to
  gitignored skills
status: Done
assignee: []
created_date: '2026-12-30T12:27:12Z'
updated_date: '2026-12-30T18:15:00Z'
labels: []
milestone: m-2
dependencies: []
references:
  - docs/intent/repo-setup/repo-setup-specs.md
  - docs/intent/repo-setup/repo-setup-design.md
  - AD-435
priority: high
type: bug
ordinal: 159000
performer: agent
agent_tier: moderate
effort: S
priority_set_by: agent
sessions:
  - agent: claude-code
    id: 74fedf90-fc50-4ed3-b207-4e56020ec31c
    role: created
    date: '2026-12-30'
  - agent: claude-code
    id: 74fedf90-fc50-4ed3-b207-4e56020ec31c
    role: finished
    date: '2026-12-30'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
APM 0.36.1 and 0.39.4 refuse to install this package: "Symlink .agents/skills/lid-coach targets ../../.claude/skills/lid-coach, which is not a tracked file or directory in the checked-out commit; repair its target in the package repository." The three links in .agents/skills/ to the LID skills that APM installs here (lid-coach, linked-intent-dev, update-lid) point into the gitignored part of .claude/skills/, so their targets are never in a commit. APM 0.35.1 installs the package. Found on 2026-12-30 by installing main (3111147) and v0.3.1 in scratch directories: both install under 0.35.1 and both fail under 0.36.1, and main also fails under 0.39.4. copier-python pins 0.35.1, so it is unaffected until its APM pin moves; a new template layer that starts from 0.36 or later would fail at once. SETUP-LAYOUT-005 requires these links, so the fix walks LID from the repo-setup LLD. Options: drop them (other agents then lose LID skills in this repo and use the workflow summary in AGENTS.md), or have mise run skills create them as ignored files after the install. CI never installs the package as a consumer does, which is why this went unnoticed.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 A scratch project that depends on this repo at the fixed commit installs all of its skills under APM 0.36.1
- [x] #2 A test in this repo fails when a tracked symlink targets a path that is not tracked
<!-- AC:END -->

## Implementation Plan

<!-- SECTION:PLAN:BEGIN -->
Option chosen by the developer on 2026-12-30: stop committing the links, and have mise run skills make them as gitignored links after the install. Specs: SETUP-LAYOUT-008 and -014, SETUP-IGNORE-002 to -005, SETUP-PKG-001 and -002, SETUP-TASK-005 to -009.

The developer must also take the three links out of git's index, which agents here can't do: `git rm --cached .agents/skills/lid-coach .agents/skills/linked-intent-dev .agents/skills/update-lid`. Deleting them from the working tree isn't enough: `mise run skills` makes the same links again, git then sees the tracked paths as unchanged, and `.gitignore` has no effect on a tracked path. Until they are untracked, SETUP-PKG-001 and SETUP-PKG-002 fail in this worktree, and a commit would still hold the links. Ask for it at the intent checkpoint. Before handing the slice back, check that `git ls-files .agents/skills` lists only the links to this repo's own skills.
<!-- SECTION:PLAN:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
mise run skills now makes the .agents/skills/ links to the skills of LID after the install, and .gitignore ignores them, so the package no longer commits a link to something outside the commit. The developer took the three links out of the index. Designed in the repo-setup LLD (Skills layout, Installing skills) with one HLD line. Verified by tests/test_repo_setup.py: the pinned APM 0.36.1 installs a commit of the package and deploys all seven skills, every link in the package resolves inside it, and the script of the task is run against a stub apm for each case its specs name. Risk: APM 0.37 and later still deploy LID as a native plugin (AD-435). Repos made from copier-python still commit links of the refused form; a draft for that repo covers it.
<!-- SECTION:FINAL_SUMMARY:END -->
