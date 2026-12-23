---
id: AD-531
title: >-
  Fix five inconsistencies in the session wrap-up design found by an edge-case
  probe
status: To Do
assignee: []
created_date: '2026-12-20T20:56:27Z'
updated_date: '2026-12-23T02:06:36Z'
labels: []
milestone: m-4
dependencies: []
references:
  - docs/intent/session-wrap-up/session-wrap-up-design.md
  - AD-119
priority: low
type: bug
ordinal: 133000
performer: agent
agent_tier: strong
effort: S
priority_set_by: agent
sessions:
  - agent: claude-code
    id: e2e1731d-b15d-4175-95c9-431107d67c7b
    role: created
    date: '2026-12-20'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
An edge-case probe of docs/intent/session-wrap-up/session-wrap-up-design.md, run for AD-119 on 2026-12-20, found passages outside that slice that disagree with each other. Each needs the design made to say one thing, then its specs and the skill text checked against it.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 The closing report either gives the subagent-notes counts or does not: step 1 ("The closing report repeats none of this") and step 10 (which lists the notes files read and the two counts) agree
- [ ] #2 The Decisions row "A task that already covers the work" says comment where step 6 and Tasks do, not note
- [ ] #3 Platform facts ("So the wrap-up searches task files as text") and Tasks (which allows `backlog search`) agree on how the backlog is searched when `remote_operations` is false
- [ ] #4 The design says what happens to an inference bound for the pending queue when the backlog exists but its settings would have the CLI fetch or commit
- [ ] #5 Step 0 says whether an exclusion of a shipped rule file counts only in the repo `.claude/settings.json` or in any settings layer
<!-- AC:END -->

## Comments

<!-- COMMENTS:BEGIN -->
author: claude-code e2e1731d-b15d-4175-95c9-431107d67c7b
created: 2026-12-20T21:16:26Z

---

Also from AD-119 (edge-case probe run 4, finding 17): the Testing section says the structure tests cover "the reference files holding the role table and the message shape", but the design no longer has a message shape (work for another repo is an outbox draft). Correct the sentence, and check tests/test_session_wrap_up_skill.py against it.

---

author: claude-code 78b68029-f30e-4205-8371-668704c9f16f
created: 2026-12-23T02:06:36Z

---

Also from AD-119 (edge-case probe run 7, finding 23): the Decisions row "Subagents not yet asked when the wrap-up starts" says the hooks ask them after the run and their notes reach the next run. It counts among them the agents "the main agent was told about but did not send to", but docs/intent/subagent-notes/subagent-notes-design.md says each agent is told about once, ever, and that such an agent is not listed again, so their notes never arrive. Limit the row to agents that finished during the run, and check the specs and SKILL.md for the same claim.

---
<!-- COMMENTS:END -->
