---
id: AD-485
title: Test how rule files load around the cloud SessionStart hook
status: To Do
assignee: []
created_date: '2026-12-10T13:11:28Z'
labels: []
milestone: m-6
dependencies: []
priority: medium
type: spike
ordinal: 106000
references:
  - docs/decisions/process-component.md#open-questions
performer: human
effort: M
priority_set_by: agent
sessions:
  - agent: claude-code
    id: 55762320-b9ff-4b7d-9688-1e4c795eda1a
    role: created
    date: '2026-12-10'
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
- [ ] #1 Each of the four behaviours is recorded with the date and the Claude Code version, or as not testable with the reason
<!-- AC:END -->
