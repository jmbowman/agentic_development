---
id: AD-513
title: Make the interrupt test's stub runner signal readiness only inside its wait
status: Done
assignee: []
created_date: '2026-12-17T03:52:26Z'
updated_date: '2026-12-17T04:54:50Z'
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
  - agent: claude-code
    id: 512ecee3-2455-4dfa-bddf-f12bf30485b7
    role: finished
    date: '2026-12-16'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
tests/test_run_evals.py::test_interrupt_still_copies_results_back (SETUP-EVAL-013, repo-setup segment) failed once in CI (run 49969845812, 2026-12-17: assert 0 == 130) and passed on re-run and 8 of 8 local runs. Likely cause, not reproduced: the STUB_CLAUDE stub writes STUB_STARTED and then runs 'for _ in $(seq 400); do ...; sleep 0.05; done'. The test sends SIGINT to the process group as soon as it sees the started file, so the signal can land while bash is still in the $(seq 400) substitution: seq dies, the loop gets an empty list, and the stub falls through to 'exit ${STUB_EXIT:-0}', so run_evals.py reports the runner's 0. Fix the stub so it signals readiness only once it is in the wait and the wait doesn't depend on a substitution (for example a bash counter loop, 'for ((i=0; i<400; i++))', with the started file written before the first sleep), and check the other STUB_STARTED users in the file.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 The stub's wait loop uses no command substitution, and the started file is written only when the stub is ready to be interrupted
- [x] #2 test_interrupt_still_copies_results_back passes 200 consecutive local runs
- [x] #3 mise run check passes
<!-- AC:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
The STUB_CLAUDE stub in tests/test_run_evals.py now waits with a bash counter loop, for ((i = 0; i < 400; i++)), instead of looping over $(seq 400), and a comment above the stub says why. The cause differed from the guess in the description: stress runs that sent SIGINT 0-3 ms after the started file appeared (tmp/ad-513/stress_stub.py) failed 2 times in 1,800 on the old stub, and each failure exited 0 only after the full ~20 s wait. So the signal was lost during the substitution; the loop did not get an empty list. The counter-loop stub passed all 10,000 stress runs. Verified: the test passed 200 consecutive runs and mise run check passed. The other STUB_STARTED test sends no signal and is unaffected. Risk: the exact bash mechanism behind the lost signal was not pinned down; the fix removes the substitution from the window in which the signal can arrive.
<!-- SECTION:FINAL_SUMMARY:END -->
