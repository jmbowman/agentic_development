---
id: AD-513
title: Make the interrupt test's stub runner signal readiness only inside its wait
status: To Do
assignee: []
created_date: '2026-12-17T03:52:26Z'
labels:
  - loose-end
milestone: m-5
dependencies: []
priority: medium
type: bug
ordinal: 121000
performer: agent
agent_tier: fast
effort: S
priority_set_by: agent
sessions:
  - agent: claude-code
    id: e0dd7666-ec60-4d8b-8f57-a1be7081cb09
    role: created
    date: '2026-12-16'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
tests/test_run_evals.py::test_interrupt_still_copies_results_back (SETUP-EVAL-013, repo-setup segment) failed once in CI (run 49969845812, 2026-12-17: assert 0 == 130) and passed on re-run and 8 of 8 local runs. Likely cause, not reproduced: the STUB_CLAUDE stub writes STUB_STARTED and then runs 'for _ in $(seq 400); do ...; sleep 0.05; done'. The test sends SIGINT to the process group as soon as it sees the started file, so the signal can land while bash is still in the $(seq 400) substitution: seq dies, the loop gets an empty list, and the stub falls through to 'exit ${STUB_EXIT:-0}', so run_evals.py reports the runner's 0. Fix the stub so it signals readiness only once it is in the wait and the wait doesn't depend on a substitution (for example a bash counter loop, 'for ((i=0; i<400; i++))', with the started file written before the first sleep), and check the other STUB_STARTED users in the file.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 The stub's wait loop uses no command substitution, and the started file is written only when the stub is ready to be interrupted
- [ ] #2 test_interrupt_still_copies_results_back passes 200 consecutive local runs
- [ ] #3 mise run check passes
<!-- AC:END -->
