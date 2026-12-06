---
id: AD-427
title: Show who is behind the outside merges in a prior-art receptiveness record
status: To Do
assignee: []
created_date: '2026-12-05T06:16:55Z'
labels: []
milestone: m-3
dependencies: []
references:
  - skills/prior-art-search/references/verification.md
  - PRIOR-CLS-041
  - PRIOR-CLS-054
priority: low
type: bug
ordinal: 87000
performer: agent
agent_tier: moderate
effort: S
priority_set_by: agent
sessions:
  - agent: claude-code
    id: 304e2af8-69e1-4b52-8443-a9128726558d
    role: created
    date: '2026-12-05'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The upstream receptiveness record of the prior-art-search skill (`skills/prior-art-search/references/verification.md`, "Upstream receptiveness") counts a pull request or issue as from outside when its author's `author_association` is not OWNER, MEMBER or COLLABORATOR and the account is not a bot (PRIOR-CLS-041). GitHub reports a member of the owning organisation as CONTRIBUTOR to a caller outside it when the membership is private, which is the default. A review of the AD-46 delivery (third wave, 2026-12-05) ran the "Outside merges" command on a large company-backed repository: 13 of the 20 merges it counted as outside came from two accounts that are not on the organisation's public member list and whose public profiles name the company. For a project that merges only its staff's pull requests, questions 4 and 5 of that section then answer "no", and the skill recommends contributing as a pull request where the rule intends an issue or a fork alone. The error leans toward the cheaper outcome, since a fork carries the change either way, but the counts the report shows are wrong with nothing to say so. The API alone cannot settle who is staff. Done means: the recipe prints the distinct logins behind the outside merges with their counts; the text says a private organisation member shows as outside, and has the record say when a few logins account for most outside merges; the same leak is weighed for the "Outside requests" and "Open backlog" commands, which use the same helper; and the changed commands are run as written against a public repository.

**Why it matters:** The record's counts decide whether the skill tells a developer to send a pull request to a project that takes none from outside.

**Why an agent:** a recipe change with a written test, in one reference file
<!-- SECTION:DESCRIPTION:END -->
