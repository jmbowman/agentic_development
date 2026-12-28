---
id: AD-474
title: Script the review-wave snapshot step
status: To Do
assignee: []
created_date: '2026-12-09T13:04:36Z'
updated_date: '2026-12-27T23:45:40Z'
labels:
  - loose-end
milestone: m-6
dependencies:
  - AD-486
references:
  - docs/decisions/review-wave-stopping.md
priority: low
type: feature
ordinal: 102000
performer: agent
agent_tier: moderate
effort: S
priority_set_by: agent
sessions:
  - agent: claude-code
    id: 28c5b8f7-3f76-44ae-a330-56f12f652b5e
    role: created
    date: '2026-12-09'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Review-wave step 1 (AGENTS.md, Review waves) copies the files a change touches, from `git diff HEAD --name-only --diff-filter=d` plus the untracked files, into tmp/review-waves/<component>/wave-<n>/ with their repo-relative paths. Agents run it by hand every wave, and it is quoting-sensitive because task file names contain spaces; one session on 2026-12-08 and 09 ran it eight times. A mise task such as `mise run review-snapshot -- <component> <n>` would do it in one call and could also write the file list the next wave's brief needs. Done through LID, with a test against names with spaces.

**Why it matters:** One call instead of a quoting-sensitive shell pipeline in every review wave.

**Why an agent:** a small script with tests
<!-- SECTION:DESCRIPTION:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
The wave snapshot this task scripts is specified through the delivery-loop leaf (docs/intent/delivery-process/delivery-loop/delivery-loop-design.md, Open Questions, Deferred, *Scripts*) and ships in the delivery-loop skill's scripts/, not as a repo-only mise task; the step it replaces is in the skill's references/review-loop.md once AD-486's first slice lands (AGENTS.md's Review waves step 1 moves there).

AD-486 moved AGENTS.md's Review waves step 1 (the snapshot) into skills/delivery-loop/references/review-loop.md (A wave, step 2); the script replaces that manual step there.
<!-- SECTION:NOTES:END -->

## Comments

<!-- COMMENTS:BEGIN -->
author: 9b745ed2-f99b-4caa-b066-3b4d75ba4f0a
created: 2026-12-17T01:14:16Z

---

From AD-486's delivery loop (2026-12-15): copy only regular files into a wave snapshot. Waves 19–21 copied the `.claude/rules/delivery-loop` link with `cp -P --parents`; inside the snapshot its relative target resolved to the snapshot's own copy of the core, and Claude Code loaded that copy as rules whenever an agent read or wrote a file in the folder. The links also made `cmp -s` comparisons fail on directories. Waves 22–24 left the three links out of files.txt.

---

author: claude-code 619befc2-5358-407d-90e6-101eef663a4d
created: 2026-12-27T23:45:40Z

---

It happened again in waves 44 and 45 of AD-544 (2026-12-23): opening a file in the snapshot folder made Claude Code load its copy of skills/prior-art-search/rules/trigger.md as project instructions, so a reader can get a stale rule. Put the warning to copy only regular files, and leave out the .claude/rules/ links, in the Snapshot step of review-loop.md now, without waiting for the script.

---
<!-- COMMENTS:END -->
