---
id: AD-215
title: Design the process component's gates-and-hooks leaf
status: To Do
assignee: []
created_date: '2026-11-16'
updated_date: '2026-12-24T01:17:59Z'
labels:
  - open-question
milestone: m-6
dependencies:
  - AD-140
  - AD-142
  - AD-372
  - AD-483
references:
  - docs/high-level-design.md:220
  - docs/decisions/process-component.md
  - README.md#What's in this repo
  - docs/prior-art/2026-12-14-prose-rule-enforcement.md
  - docs/prior-art/2026-12-14-prose-rule-inventory.md
priority: medium
type: feature
performer: agent
agent_tier: strong
effort: L
priority_set_by: agent
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
docs/decisions/process-component.md (Question 1) places the process's hooks in the gates-and-hooks leaf under the `delivery-process` sub-HLD: the sandbox baseline for gate state, the hooks that record state into it, the advisory earned-stop hook, the commit and pull-request gates, the autonomy-rung policy and sealed commit messages, and how Claude Code hooks reach consumer repos, which covers the subagent notes hooks' delivery to APM-installed consumers (who today add settings by hand). Write that leaf's LLD through LID, with its design of hook delivery. The design holds the constraint the decision sets: the process degrades gracefully where an environment forbids a repo's own hooks. Every step and every check of the result still runs there, at hand-back and in CI, and what only a hook can supply (protected gate state, and sealed commit messages, so such a repo stays at commit rung 0) is stated as unavailable. Its options for hook delivery are what AD-152's ruling chooses between. Done when the leaf's LLD exists and the sub-HLD links it.

**Why it matters:** Gets hooks to consumers that install skills with APM, who currently get none.

**Why an agent:** agent drafts under LID; developer reviews at the stops
<!-- SECTION:DESCRIPTION:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
2026-12-23 (AD-412): docs/prior-art/2026-12-14-prose-rule-enforcement.md recommends a blend for the gates. Settled inputs for this design: Claude Code's native hooks, permissions and Bash sandbox as the runtime, with prompt and agent hooks for the rules a model must judge; Reconc's engine and hooks for the deterministic rules from one compiled lockfile, without its TASK lifecycle (the enforcement decision), with in-session Stop checks of process state advisory and gating left to prek and CI; in a fresh CI clone `reconc ci` gates path and file rules; its evidence rules (`require_read`, `require_command`, `require_command_success`, `require_claim`) fail there unless the CI step passes the evidence as flags, and `forbid_command` passes, so command rules hold in the session only; an advisory-delivery wrap (a native Stop and PreToolUse hook that calls `reconc done .` and returns its warnings as additionalContext); three upstream additions to Reconc (stdin scripts, interpreter one-liners, a configurable shell guard), as pull requests with a fork until merged; custom native command hooks for the inventory rows Reconc can't express (3, 14, 19, 21, 22, 39, 43, 49, 50, 59, 67, 77, 79, 80, 81); and the repo's own result checks, the missing ones listed in the note's Verdict item 3. Open questions routed here, as the note words them: Q1, where the repo's own checks run and how each Stop rule also runs at hand-back (Reconc require_script, pytest as today, prek hooks, a mise task); Q2, how Reconc reaches consumer repos, is pinned and is bootstrapped (its wrapper denies every call until the binary is installed); Q3, how the agent is kept from turning its own hooks off or editing the state they read: whether to adopt allowManagedHooksOnly (it blocks project, user and plugin hooks except force-enabled managed plugins), and whether Reconc's session-state root (~/.reconc/sessions/claude/, movable by RECONC_CLAUDE_STATE_DIR or RECONC_HOME) is a protected path, settled by the settings-tiers fixtures (AD-160). The note reads repo-level hooks as reaching cloud sessions started on a single repo, but not project cloud threads or multi-repo sessions; AD-539 brings the settings-tiers and process-component decisions into line with that reading. docs/prior-art/2026-12-14-prose-rule-inventory.md lists 88 prose rules with the kind of check each could take.

2026-12-23 (AD-412, wave 5 review): in the prior-art note, the advisory-delivery wrap (Verdict item 2, and the Gaps and routes row "Warn-mode rules tell the agent nothing, and there is no 'ask' decision") returns Reconc's warnings as `additionalContext` and supplies no "ask". The asks (rows 14's and 55's `gh` write verbs, row 14's messages to other sessions, and row 49) belong to custom piece (a), as item 4(a) says; item 2's "supplies it" refers to the warnings. A wrapper that turned a Reconc warning into `permissionDecision: "ask"` would be a design change, not the note's recommendation.
<!-- SECTION:NOTES:END -->

## Comments

<!-- COMMENTS:BEGIN -->
author: 287f2bdb-5703-44ca-bdb4-b7676be64e10
created: 2026-12-24T01:17:59Z

---

AD-539 brings the settings-tiers and process-component decisions into line with the cloud-session reading this task takes from the AD-412 note; consider listing it in dependencies.

---
<!-- COMMENTS:END -->
