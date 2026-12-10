---
id: AD-474
title: Script the review-wave snapshot step
status: To Do
assignee: []
created_date: '2026-12-09T13:04:36Z'
labels:
  - loose-end
milestone: m-6
dependencies: []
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
