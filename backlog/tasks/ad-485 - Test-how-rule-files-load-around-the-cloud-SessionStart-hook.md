---
id: AD-485
title: Test how rule files load around the cloud SessionStart hook
status: Done
assignee: []
created_date: '2026-12-10T13:11:28Z'
updated_date: '2026-12-11T14:01:59Z'
labels: []
milestone: m-6
dependencies: []
references:
  - docs/decisions/process-component.md#open-questions
priority: medium
type: spike
ordinal: 106000
performer: human
effort: M
priority_set_by: agent
sessions:
  - agent: claude-code
    id: 55762320-b9ff-4b7d-9688-1e4c795eda1a
    role: created
    date: '2026-12-10'
  - agent: claude-code
    id: 90290d8e-7ecc-48d8-aec1-e8c2cd276ba1
    role: finished
    date: '2026-12-11'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
docs/decisions/process-component.md (Question 3, Open question 2) has the template's cloud SessionStart hook print the `delivery-loop` core as context when the core's link target did not exist as the hook started, since the hook is what installs the skills in a fresh container. The docs leave open what sets how the hook prints. Test in a single-repository cloud session, and in a project thread where one is available:
- whether rule files load before or after a synchronous SessionStart hook (if after, the print is dropped);
- whether the re-read at compaction or after `/clear` picks up a rule whose link target appeared after launch (if not, the hook also prints on `compact` and `clear`; if so, printing then would duplicate the core);
- whether a compaction re-read can run while the reinstall in the template's `skills` task is running, and whether a reinstall that skips a matching tree, or installs aside and swaps, keeps the target readable throughout;
- whether a project thread applies a repo's `claudeMdExcludes`.
Record the results in the decision doc's Open question 2 and the `delivery-loop` leaf's design. A poor result is a stated cloud gap, not a reason to reverse the route.

**Why it matters:** it sets the session sources the hook prints on, which the copier-python draft needs.

**Why the developer:** cloud sessions and project threads are started from the developer's account
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Each of the four behaviours is recorded with the date and the Claude Code version, or as not testable with the reason
<!-- AC:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Cloud run 2026-12-11 by the developer on a throwaway private repo from the kit in tmp/ad-485/; answers saved as tmp/ad-485/answer-*.txt in the main clone. All three local results confirmed on 2.1.345 in a fresh container; project-thread question recorded as not testable (no threads in use), by the developer's ruling.
<!-- SECTION:NOTES:END -->

## Comments

<!-- COMMENTS:BEGIN -->
author: claude-code 90290d8e-7ecc-48d8-aec1-e8c2cd276ba1
created: 2026-12-11T04:57:45Z

---

The three questions a local Claude Code can answer (rule load order around a synchronous SessionStart hook, the re-read at /clear and compaction, and whether a swap-style reinstall keeps the target readable) moved to AD-492, so this task's cloud run confirms its results in a fresh container and covers the project-thread question.

---

author: claude-code 90290d8e-7ecc-48d8-aec1-e8c2cd276ba1
created: 2026-12-11T05:20:26Z

---

Kit for the cloud run, from AD-492: tmp/ad-485/ in the worktree of branch AD-484-dangling-rule-link-test (gitignored; also copied to the main clone's tmp/ad-485/). cloud-prompts.md lists the prompts with the expected answers. kit/ is a git repo to push as a throwaway private repo. Branch main has a SessionStart hook that creates the core's target and prints a codeword (AD-492's setup.sh in create-print mode), and add-rule.sh, which adds rules without showing their codewords. Branch excludes adds claudeMdExcludes for own.md, for the project-thread question. If the kit is gone, rebuild it with tmp/ad-492/setup.sh <dir> create-print. The swap question is left only as whether one atomic exchange (AD-492's swap_test.py) behaves the same in a cloud container.

---
<!-- COMMENTS:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Confirmed in a single-repository cloud container (Claude Code 2.1.345, Linux 6.18, 2026-12-11) that the core loads from disk once a synchronous SessionStart hook installs its target, at the first prompt and after /clear and /compact, so a hook print is a second copy; that a rule added mid-session is absent on a later turn without tool use; and that one atomic exchange keeps the target readable during a reinstall while two renames and delete-then-install do not. Whether a project thread applies claudeMdExcludes is recorded as not testable while no threads are in use. Recorded in docs/decisions/process-component.md (Question 3, Open question 2, Evidence) and the copier-python outbox draft; AD-486 commented so the leaf records it. Caveat: the session made one file-listing tool call before its first reply, so a re-read in that turn is not ruled out.
<!-- SECTION:FINAL_SUMMARY:END -->
