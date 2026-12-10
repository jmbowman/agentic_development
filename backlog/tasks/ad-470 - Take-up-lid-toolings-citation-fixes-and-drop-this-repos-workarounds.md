---
id: AD-470
title: Take up lid-tooling's citation fixes and drop this repo's workarounds
status: To Do
assignee: []
created_date: '2026-12-09T01:10:22Z'
labels:
  - tool-feedback
milestone: m-6
dependencies: []
references:
  - docs/tool-feedback/lid-tooling.md
  - tests/test_prior_art_skill.py
  - tests/test_session_wrap_up_skill.py
  - tests/test_task_tracker_skill.py
  - tests/test_interactive_scenarios.py
priority: low
type: chore
ordinal: 99000
performer: agent
agent_tier: moderate
effort: M
priority_set_by: agent
sessions:
  - agent: claude-code
    id: 28c5b8f7-3f76-44ae-a330-56f12f652b5e
    role: created
    date: '2026-12-08'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
lid-tooling v0.4.0 (released 2026-12-09) fixes bugs 1 to 6 in docs/tool-feedback/lid-tooling.md, among them #71 (citations in string literals), #76 (script file types) and #77 (YAML eval cases under an `evals` directory count as tests, and arrow docs can list test and code paths). This repo works around them: comment blocks in tests/test_prior_art_skill.py, tests/test_session_wrap_up_skill.py and tests/test_task_tracker_skill.py repeat every eval-checked spec so `coverage` sees a Test citation (bug 4), tests/test_interactive_scenarios.py assembles fixture annotations from "# @" + "spec" (bug 5), and the hook script's and tools/parallel-sessions/orca-launch's citations go unchecked (bug 2). A Renovate bump of the lidc pin alone removes none of that. Bump the lidc pin to 0.4.0 (or take Renovate's bump), remove the three mirror blocks and the string-assembly workaround, and check `mise run lid` still passes with the eval cases counted as tests. v0.4.0 also runs `misplaced-ears` by default and stops reading `@spec` inside JSON (no JSON file here cites that way). orca-launch has no extension, so it stays unchecked until an arrow doc lists it under `### Code`, which needs this repo's arrow docs (AD-170).
**Why it matters:** Retires two workarounds and puts the eval cases' own citations under the coverage gate.

**Why an agent:** a pin bump, a small config and test edits
<!-- SECTION:DESCRIPTION:END -->
