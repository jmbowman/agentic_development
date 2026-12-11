---
id: AD-492
title: >-
  Test locally how rule files load around a SessionStart hook and at clear and
  compaction
status: Done
assignee: []
created_date: '2026-12-11T04:57:35Z'
updated_date: '2026-12-11T05:32:54Z'
labels: []
milestone: m-6
dependencies: []
references:
  - AD-484
  - AD-485
priority: medium
type: spike
ordinal: 112000
performer: agent
agent_tier: moderate
effort: S
priority_set_by: agent
sessions:
  - agent: claude-code
    id: 90290d8e-7ecc-48d8-aec1-e8c2cd276ba1
    role: created
    date: '2026-12-10'
  - agent: claude-code
    id: 90290d8e-7ecc-48d8-aec1-e8c2cd276ba1
    role: finished
    date: '2026-12-11'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
docs/decisions/process-component.md (Question 3, Open question 2, cloud half) has the template's cloud SessionStart hook print the delivery-loop core when the core's link target did not exist as the hook started. Three of the cloud half's questions can be answered first on a local Claude Code, which runs the same CLI, using the pty driver from AD-484: whether rule files load before or after a synchronous SessionStart hook; whether the re-read at /clear or compaction picks up a rule whose link target appeared after launch; and whether an install-aside-and-swap reinstall keeps the target readable throughout. The local results let AD-485's cloud run confirm rather than explore.

**Why an agent:** a scripted test in a scratch repo, like AD-484.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Whether rule files load before or after a synchronous SessionStart hook that creates their link target is recorded with the Claude Code version and date
- [x] #2 Whether /clear and /compact pick up a rule whose link target appeared after launch is recorded, each separately
- [x] #3 Whether an atomic install-aside-and-swap keeps the link target readable to a polling reader is recorded
<!-- AC:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Scripts in tmp/ad-492/ (setup.sh with hook modes none/create/create-print and HOOK_SLEEP; drive.py takes a steps file; swap_test.py); screens, debug logs and swap-test.txt in tmp/ad-492/out/. Runs on 2.1.345, 2026-12-11: hook-create, nomem-create, nomem-create-print, early (prompt during a 20 s hook), clear, compact, swap test. Recorded in the decision doc (Question 3, Open question 2 cloud half, Evidence) and the copier-python outbox draft (atomic exchange). Cloud kit for AD-485 in tmp/ad-485/.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Answered three of Open question 2's cloud-half questions on local Claude Code 2.1.345 (Linux, 2026-12-11), with pty-driven sessions, debug logs and codeword probes. (1) The first prompt waits for a synchronous SessionStart hook, and its context holds a rule whose link target the hook created, so a hook print duplicates the core. (2) A target that appears mid-session is picked up after /clear and after /compact, not on a later turn without tool use. (3) Reinstall: one atomic exchange (renameat2 RENAME_EXCHANGE) failed no reads by a polling reader; two renames and delete-then-install failed many. Recorded in docs/decisions/process-component.md (Question 3 table and paragraph, Open question 2, Evidence) and the copier-python outbox draft (skip a matching tree; exchange where the platform has one, else two renames with a brief gap). Built the AD-485 cloud kit (tmp/ad-485/, also in the main clone). Risks: tool-using turns and the cloud container are untested; AD-485 confirms in the cloud. Review loop: 5 waves.
<!-- SECTION:FINAL_SUMMARY:END -->
