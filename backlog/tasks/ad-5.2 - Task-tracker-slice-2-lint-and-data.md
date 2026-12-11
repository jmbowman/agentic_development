---
id: AD-5.2
title: 'Task tracker slice 2: lint and data'
status: To Do
assignee: []
created_date: '2026-11-20T13:25:00Z'
updated_date: '2026-12-09T00:45:39Z'
labels: []
milestone: m-1
dependencies:
  - AD-5.1
  - AD-332
  - AD-336
  - AD-354
parent_task_id: AD-5
priority: high
type: feature
ordinal: 21000
performer: agent
agent_tier: strong
effort: L
priority_set_by: agent
sessions:
  - agent: claude-code
    id: febc0a58-71fe-4ef9-b3c7-3cc6205db7f4
    role: created
    date: '2026-11-20'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Second slice of AD-5: the specified data layer and lint, with each data fix landing in the same change as the rule that requires it, so check passes at the end of the slice. Unblocks AD-13 and AD-329, and the delivery of the copier-python scaffolding draft, since everything that can turn a consumer check red ships here. Scope: the TASK-LAYOUT and TASK-MS specs, TASK-FILE except 015 and 027, TASK-FOCUS except 009 and 012 (those four are AD-5.3's), TASK-LINT except 043 and 044, all in code with no schema files, TASK-REPO-002 and 004. Data fixes: milestone descriptions (the agent drafts Description; the developer writes each Importance), references to ignored tmp/ files (AD-7, AD-219), the AD-31 label and the AD-308 milestone, merging AD-230 into AD-270, and the `<repo>:<path>` entries in open tasks' `references` (AD-152, AD-22 twice, AD-308, AD-309, AD-71), which TASK-LINT-055 reads as undeclared schemes: rewrite each as a URL to the file in the other repo. Then, after AD-332, update the copier-python outbox draft that ships the backlog scaffolding.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 The specs in scope are covered by tests that cite them, and pass
- [ ] #2 mise run check passes over this repo backlog with the new lint
<!-- AC:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
2026-11-21, from the AD-5.1 code review: the pilot tool still loads completed/ as ordinary tasks and never reads archive/tasks/ (TASK-LAYOUT-007, TASK-LAYOUT-008), and requires `type` whenever config.yml lists types, which the format reference now states. Repo with no backlog directory: see the question raised at the AD-5.1 stop.

Edge audit for AD-336 (2026-11-24) left forks in specs this slice implements, to settle in this slice’s own edge audit before its tests: (1) TASK-LINT-042, whether priorities must be exactly high, medium, low (subset, order, missing key); (2) TASK-LINT-042, whether "sets" default_assignee, default_reporter or definition_of_done includes empty values ("", null, []); (3) TASK-LINT-001, whether "open tasks and drafts" means open tasks plus all drafts or open drafts only for the link rules, and whether a file TASK-LINT-005 drops is still "loaded" for other rules; (4) TASK-LINT-045, which pairs of TASK-LINT-006 to 033 describe the same defect (for example a decision task with no performer: a missing key and a performer that isn't human), and which finding is shown.

AD-336 (2026-11-25) added team support to specs this slice implements: assignee is now read (TASK-FILE-002, TASK-FILE-004, TASK-FILE-020), with TASK-FILE-023 to TASK-FILE-025 (names, who a task is for, no inheritance), a session record supervisor (TASK-FILE-017), and lint rules TASK-LINT-052 to TASK-LINT-054 (also TASK-LINT-001, TASK-LINT-023 and TASK-LINT-045, whose text changed). TASK-LINT-053 applies to Done tasks too, so a backlog with old bare-name assignees turns red.

AD-327 (2026-12-05) added an id_ledger key to the focus file: TASK-FOCUS-001 now lists five keys and TASK-LINT-035 reports an id_ledger that is not a boolean; both are this slice's. TASK-FOCUS-010 (the ledger script reading the key) belongs to AD-420.

AD-336 (2026-12-08) designed blockers in other trackers (LLD: Task files, The focus file, Blocker lookup, Lint). This slice's specs it changed or added: TASK-FILE-012 (four blocker forms), 026 (the scheme-reference grammar, which TASK-LINT-024, 027, 033 and 055 use); TASK-FOCUS-001, 002 and 011 (`blocker_schemes`); TASK-LINT-001 (range now to 056), 004, 023 (advice now names the issue's scheme reference), 024, 027, 033, 035, 055 (undeclared schemes) and 056 (a `:` in an outbox folder or draft file name). The focus key `github_cache_hours` is renamed `blocker_cache_hours`, and the cache file `.cache/github.json` becomes `.cache/blockers.json`: use the new names (the cache itself is AD-5.3's).

From AD-336 review wave 3: besides the six task entries in the description, 34 <repo>:<path> entries in the references of 22 outbox drafts (mostly copier-python ones) would be reported by TASK-LINT-055; they already failed TASK-LINT-033 at the time. Rewrite them as URLs to the files in the other repos too, and never silence them by declaring a repo name as a blocker scheme. List them by scanning the outbox drafts' references for entries TASK-FILE-026 reads as scheme references.
<!-- SECTION:NOTES:END -->

## Comments

<!-- COMMENTS:BEGIN -->
author: a20b213e-9cc5-4bd1-8407-62658bae5e42
created: 2026-11-26T13:02:34Z

---

AD-336's edge audit (2026-11-25) left one fork in a spec this slice implements, for its own edge audit: TASK-LINT-023, whether a blocker that names a draft in an outbox folder that isn't loaded (a private outbox without `--private`, say) is reported, or only one whose folder is loaded and lacks the slug.

---
<!-- COMMENTS:END -->
