---
id: AD-584
title: >-
  Ship the subagent-notes hooks in the session-wrap-up skill folder as a
  skills-folder plugin, for v0.5.0
status: To Do
assignee: []
created_date: '2027-01-01T14:11:15Z'
updated_date: '2027-01-01T19:59:17Z'
labels: []
milestone: m-4
dependencies: []
references:
  - AD-152
  - AD-215
  - docs/high-level-design.md
  - docs/intent/subagent-notes/subagent-notes-design.md
  - skills/session-wrap-up/references/subagent-notes-hooks.md
  - https://code.claude.com/docs/en/plugins/loading
priority: high
type: feature
ordinal: 163000
performer: agent
agent_tier: strong
effort: M
priority_set_by: agent
sessions:
  - agent: claude-code
    id: 74fedf90-fc50-4ed3-b207-4e56020ec31c
    role: created
    date: '2027-01-01'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Repos that get the skills from a template get no subagent-notes hooks: APM merges them into the .claude/settings.json beside its manifest, which is .config/<template>/, where Claude Code does not look. Claude Code loads a folder in the .claude/skills/ of a project that holds .claude-plugin/plugin.json as a plugin named <name>@skills-dir, hooks included, so the link a template already makes to the skill would bring its hooks, with no settings file to share.

The developer ruled on 2027-01-01: (1) use this route for hooks that belong to a skill, if a live session saves subagent notes this way and /session-wrap-up keeps its name and still triggers from its description; (2) that settles AD-152 for skill hooks only, and commit gates stay open with AD-215; (3) if testing confirms cloud sessions do not load such a plugin, state it as a known gap and add no settings entries for them; (4) move the hooks of the agentic-development plugin from hooks/hooks.json into its plugin.json, if tests show that its users still get them and that a root APM install then writes nothing outside .claude/skills/; (5) release it as v0.5.0, since template repos start paying a housekeeping turn and a permission prompt per subagent.

Known so far. A copier-python session tried it on scratch copies of v0.4.0 (Claude Code 2.1.358, APM 0.35.1, a local-path install): with a manifest and a hooks file added to the skill folder, `claude plugin details` listed all five hook events through a linked skill folder in a trusted folder; an untrusted folder was skipped with a notice; a dangling link gave no error; and with the root hooks/hooks.json removed, a root install wrote only .claude/skills/. It reported "Skills (0)" for the plugin. It did not test a live session, APM 0.36.1 or an install from a git tag. From the docs, not tested: such a plugin loads only from the primary working directory of the session, only once that folder itself is trusted, and not where managed settings block it, in which case SKILL.md still loads as a plain skill unless skills are locked too; the hooks field of a manifest loads together with hooks/hooks.json; and ${CLAUDE_PLUGIN_ROOT} differs between the two plugins, so they cannot share one hooks file.

Test first, since a failure on ruling 1 or 4 changes the design. Also check: a new git worktree of a trusted repo; this repo, which links the skill and registers the hooks in .claude/settings.json too (NOTES-LIVE-003 is still open); the marketplace plugin beside the skills-folder one; a repo whose committed settings hold the entries v0.4.0 wrote, after it upgrades; and that `claude plugin validate` and the evals accept a plugin nested in the package. A live session needs the developer to trust a scratch folder. Report the results and the tag to the copier-python session, whose backlog design waits on the root-install answer.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 A rendered template repo with its skills installed asks a finished subagent for notes and saves them, with no hook entry in .claude/settings.json
- [ ] #2 /session-wrap-up runs under that name and triggers from its description in the same repo
- [ ] #3 Users of the agentic-development plugin still get the hooks, and each subagent is asked once however many ways they are registered
- [ ] #4 The HLD, the subagent-notes design and specs, the hooks reference and the README say how each kind of install gets the hooks, and where they do not load
- [ ] #5 The design records what a root APM install writes outside .claude/skills/, from a run with the pinned APM
<!-- AC:END -->

## Comments

<!-- COMMENTS:BEGIN -->
author: 715eed7d-e010-4b57-bb86-aeb1c165922e
created: 2027-01-01T19:59:17Z

---

Results from AD-585 that bear on the tests listed here (Claude Code 2.1.358, claude plugin list, details and validate with an isolated configuration, no live session). APM 0.36.1 and 1.0.2 both deliver a nested .claude-plugin/plugin.json and hooks/hooks.json in the skill folder, from a git tag, and with the root hooks/hooks.json removed the package adds no hook entries beside the manifest. Claude Code lists session-wrap-up@skills-dir through the link, with its five hook events. In a linked worktree it lists the copy of the worktree once the main checkout is trusted; trust recorded for the path of the worktree alone is not enough. From the docs, not tested: in a worktree session started from the desktop app, the plugin may load from the main checkout instead. claude plugin validate accepts the nested plugin, but names its skill session-wrap-up:session-wrap-up while details reports no skills, so ruling 1 (the skill keeps its name) still needs the live session. The hook commands in the fixture kept the old ${CLAUDE_PLUGIN_ROOT}/skills/session-wrap-up/ path, which has to lose its prefix in the nested plugin.

---
<!-- COMMENTS:END -->
