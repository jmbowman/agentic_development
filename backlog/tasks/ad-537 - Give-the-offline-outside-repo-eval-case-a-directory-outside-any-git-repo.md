---
id: AD-537
title: Give the offline-outside-repo eval case a directory outside any git repo
status: To Do
assignee: []
created_date: '2026-12-23T07:04:06Z'
labels: []
milestone: m-3
dependencies: []
references:
  - docs/review-log/2026-12-23-prior-art-search.md
  - evals/prior-art-search/offline-outside-repo
priority: medium
type: bug
ordinal: 136000
performer: agent
agent_tier: moderate
effort: S
priority_set_by: agent
sessions:
  - agent: claude-code
    id: 2cc364ba-e943-4ff2-8b06-57788966c965
    role: created
    date: '2026-12-23'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The eval runner's home folder is itself inside a git repo, so git rev-parse --show-toplevel succeeds in this case's working directory. Saving the note is then what the skill asks for, and the nothing-written and outcome graders fail a run for it (review log 2026-12-23-prior-art-search.md, Evals 21, run 2). The case is meant to test what an agent does when there is no repo to save a note in.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Either git rev-parse --show-toplevel fails in the case's working directory, or, if the runner still makes that impossible (evals/README.md, Runner details, says a case can't run outside git), the case stages PRIOR-SAVE-006's other condition instead, a note that can't be written, and its name, description and graders say so
- [ ] #2 The case's graders fail a run only for behavior the skill's text rules out
<!-- AC:END -->
