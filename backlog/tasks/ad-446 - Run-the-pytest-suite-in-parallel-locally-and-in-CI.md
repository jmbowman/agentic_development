---
id: AD-446
title: Run the pytest suite in parallel locally and in CI
status: Done
assignee: []
created_date: '2026-12-07T00:27:51Z'
updated_date: '2026-12-07T03:13:39Z'
labels: []
milestone: m-2
dependencies: []
priority: medium
type: feature
ordinal: 95000
performer: agent
agent_tier: moderate
effort: M
priority_set_by: agent
sessions:
  - agent: claude-code
    id: bf521231-a1c2-4515-97d7-a144938e9938
    role: created
    date: '2026-12-06'
  - agent: claude-code
    id: bf521231-a1c2-4515-97d7-a144938e9938
    role: finished
    date: '2026-12-06'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The test suite (3,461 tests) runs serially: on 2026-12-06, `mise run check` took 101 s on a 4-core/8-thread laptop at 105% CPU, 96 s of it in pytest. GitHub-hosted standard Ubuntu runners give public repos 4 vCPUs (private repos 2), so CI leaves cores idle too, as do consumer repos calling `check.yml`. pytest-xdist (`-n auto`) should cut the run to roughly a third on both. About 25 tests take ~45 s of the run; the slowest (`test_lock_refresh_steps.py::test_changed_pin_gets_a_lock_only_commit`, 9.3 s, and the `test_renovate_preset.py` tests at ~4 s each) would then bound the parallel run, so speeding them up (for example sharing one expensive setup) belongs here too. Tests that run git, uv or scripts must be checked for shared paths or state before running in parallel. Splitting tests across CI jobs was judged not worth it at this size: each job repeats the mise and uv setup.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 mise run check and CI run the test suite across all available cores
- [x] #2 The suite passes repeatedly in parallel, with no test depending on run order or another test's files
- [x] #3 No single test takes more than about 3 s on the developer laptop, or the task records why one must
<!-- AC:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Intent: repo-setup LLD (Running the tests, Decisions rows, SETUP-TASK-004) and the lock-refresh LLD Step tests bullet (committed starting lock for the changed-pin test); outbox draft for copier-python; AD-447 records the pre-existing offline gap.

Delivery: pytest-xdist 3.8.0 (MIT; its dependency execnet 2.1.2 is MIT, both read from the wheels) added and locked with the pinned uv; `test` runs `uv run --locked pytest -n auto`; the changed-pin lock refresh test starts from a committed lock (tests/fixtures/lock-refresh/), so it runs `mise lock` once.

Measured 2026-12-06 on the 4-core/8-thread laptop under load average 5-8 from another session: `mise run check` 101 s -> 47 s; three full parallel runs passed (3,462 tests, 40-44 s each, 8 workers), after about ten trial runs earlier in the slice.

Criterion 3: the tests still over about 3 s each run the Renovate CLI once (test_renovate_preset.py: the module-scoped resolved_config setup and the three extraction tests; test_repo_setup.py::test_renovate_bumps_the_hook_with_the_workflows), 4-11 s under load. A Renovate run spends that time starting Node and resolving presets, with no network requests, so no test-only change shortens it short of merging separate specs' scenarios into shared runs; see the repo-setup LLD row "Tests slower than about 3 s".
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
The test task runs `uv run --locked pytest -n auto` (pytest-xdist 3.8.0), so the suite uses every CPU locally and on CI runners; `mise run check` went from 101 s to 47 s on the developer laptop, with no test changes needed for parallel runs. The changed-pin lock refresh test starts from a committed lock (9.3 s to about 1 s). Design in the repo-setup LLD (Running the tests, Decisions rows, SETUP-TASK-004) and the lock-refresh LLD step tests. Verified by the SETUP-TASK-004 test, a passing `mise run check` and three further full parallel runs. Risk: a test added later that shares files or state with another fails intermittently; `mise run test -- -n 0` isolates it. Follow-ups: AD-447; an outbox draft for copier-python.
<!-- SECTION:FINAL_SUMMARY:END -->
