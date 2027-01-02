---
id: AD-435
title: >-
  Move the skills package to APM's agent-skills target, and APM to 0.39.2 or
  later
status: To Do
assignee: []
created_date: '2026-12-06T04:26:41Z'
updated_date: '2027-01-02T00:44:55Z'
labels:
  - surfaced
milestone: m-2
dependencies:
  - AD-584
references:
  - docs/prior-art/2027-01-01-skill-package-managers.md
  - docs/intent/repo-setup/repo-setup-design.md
  - docs/high-level-design.md
  - .github/renovate.json
  - AD-585
  - https://github.com/jmbowman/agentic_development/pull/280
priority: low
type: chore
ordinal: 93000
performer: agent
agent_tier: strong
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
For the `claude` target, APM 0.37 and later install LID, a Claude Code plugin, whole as a native plugin, which APM's docs report not to load in `claude -p` runs. So this repo holds APM below 0.37 (repo-setup LLD, Installing skills), while the readme of Renovate's apm manager asks for 0.39.2 or later. The prior-art note (docs/prior-art/2027-01-01-skill-package-managers.md, AD-585) found a way past the cap that needs nothing from upstream: an apm.yml whose `targets` list holds `agent-skills` alone. APM then installs every skill loose into `.agents/skills/`, LID's included, from the string pins Renovate already reads (run with 0.35.1, 0.36.1 and 1.0.2; with 1.0.2 also through the command Renovate runs, and with a frozen install in a worktree).

Move the package and this repo to that target, drop the cap, and move APM to 0.39.2 or later. Start from the note's "What the verdict changes": it names the HLD passages to edit, and the four constraints on the order of the move. That order is this task's first design question. It has to allow for automerge: Renovate bumps this package in a consumer without touching `targets`, and the shared preset merges that PR once CI passes, a major version included. So a release that drops `claude` can reach a repo that still lists only `claude`, where APM skips the package and exits 0, unless one of the repo's own checks fails, as a template's link tests should (HLD, the skills layout).

What changes in this repo:
- The links to LID's skills reverse direction: real folders in `.agents/skills/`, links in `.claude/skills/`. `mise run skills` fails in an existing checkout until the old links are cleared, and the old folders stay behind.
- Specs: SETUP-APM-001, -004 and -005, SETUP-PKG-002, SETUP-LAYOUT-005 to -007 and -014, SETUP-TASK-005 to -007 and SETUP-IGNORE-002, with the specs file's definition of LID's skills. SETUP-APM-002 (the string form) stays.
- The repo-setup LLD: Installing skills, the decision rows on `.agents/skills/` and on how LID's skills are deployed, and Deferred item 4. The `.agents/skills/` row rejected this target as a second copy of every skill, which doesn't hold when it is the only target.
- The HLD's sentence on keeping the skills loose says that this package, like LID, is installed whole from 0.37. That is wrong: it has its own apm.yml, so 1.0.2 installs it loose even for `claude`, and only LID goes native (run).

A repo that installs the package from its own apm.yml, as the README describes, needs more than a new `targets` list. Claude Code doesn't read `.agents/skills/`, so it also needs a link to each skill in its `.claude/skills/`. And `agent-skills` deploys no hooks, so those APM merges into its `.claude/settings.json` today stop arriving, and reach it only through such a link, as the nested plugin of AD-584 (hence the dependency). Nothing reports either loss, since the install exits 0. The templates move in their own repos; for copier-python, the outbox draft hold-apm-below-0-37-or-keep-plugin-skills-loose covers it.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Under APM 0.39.2 or later, mise run skills installs LID's skills loose in .agents/skills/ and links each from .claude/skills/, in a worktree and in CI
- [ ] #2 mise run skills succeeds in a checkout that still holds the links and folders of the old layout
- [ ] #3 A Renovate extraction of apm.yml reports the LID dependency with its current ref, and a lock written by Renovate's own install command passes a frozen install with LID's skills loose
- [ ] #4 A project that installs the released package for the agent-skills target gets every own skill and every one of LID's skills
- [ ] #5 The README and the release notes say what a repo that installs the package from its own apm.yml must change
<!-- AC:END -->

## Comments

<!-- COMMENTS:BEGIN -->
author: 74fedf90-fc50-4ed3-b207-4e56020ec31c
created: 2027-01-01T14:12:06Z

---

The repo-setup LLD (Installing skills, and the decision row on how the skills of LID are deployed) gives two reasons against native plugins: they do not load in git worktrees, nor in `claude -p` runs. The docs of APM 1.0.2 (docs/src/content/docs/consumer/install-plugins.md, read 2027-01-01) keep the second and change the first: in a worktree the plugin loads, but when the main checkout also has it, Claude Code loads the copy of the main checkout (anthropics/claude-code#111812, open). The docs at 0.39.4 said flatly that it does not load. Not tested here. Correct the LLD when this task is taken up, or sooner if the cap is revisited.

---

author: 715eed7d-e010-4b57-bb86-aeb1c165922e
created: 2027-01-02T00:44:55Z

---

Why the object form cannot keep LID loose in a repo that also installs this package: APM merges the `skills:` selections of every declaration of a dependency, and one without a selection absorbs the others (microsoft/apm at c4c9fcd, src/apm_cli/models/dependency/subsets.py:6-10). This package declares LID as a plain string, so LID goes native whatever the consumer writes.

---
<!-- COMMENTS:END -->
