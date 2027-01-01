---
id: AD-587
title: Ask ecosyste.ms whether its free plan covers occasional API use at work
status: To Do
assignee: []
created_date: '2027-01-01T15:44:43Z'
updated_date: '2027-01-01T19:14:21Z'
labels: []
milestone: m-3
dependencies: []
references:
  - https://ecosyste.ms/terms
  - https://ecosyste.ms/pricing
  - AD-520
priority: low
type: chore
ordinal: 166000
performer: human
effort: S
priority_set_by: agent
sessions:
  - agent: claude-code
    id: ac64b383-1890-476b-ac16-8ce8f64bea31
    role: created
    date: '2027-01-01'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
ecosyste.ms's pricing page offers a free plan for small-scale projects and hobbyists: 300 requests an hour through the pools for clients with no key. It doesn't say whether use at work is covered, and the commercial page points "Using ecosyste.ms at work" to paid plans. The prior-art-search skill stays within the free plan (at most 60 requests a run) and leaves ecosyste.ms out of searches for work or a commercial product unless the organisation has an agreement (the prior-art-search design, Decisions row "ecosyste.ms by script"). Ask the operator (support@ecosyste.ms, or an issue on github.com/ecosyste-ms/home) whether a developer at work may use the free plan for a few dozen requests in an occasional search. The same message can mention that the terms of service (section 9's bar on scripts without written consent, section 11(c)'s personal use only) read as ruling out what the plan offers.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 The operator has answered, or has been asked with no answer after a month
- [ ] #2 The Decisions row and the ecosyste.ms route in sources.md match the answer
<!-- AC:END -->

## Comments

<!-- COMMENTS:BEGIN -->
author: claude-code ac64b383-1890-476b-ac16-8ce8f64bea31
created: 2027-01-01T19:14:21Z

---

Draft of the message (2027-01-01), for support@ecosyste.ms or an issue on github.com/ecosyste-ms/home:

Does the free plan cover occasional API use at work?

I maintain an open-source agent skill that looks for existing software before someone builds something new. It uses your Packages, Search and Awesome APIs without a key, at most 60 requests per search, and credits ecosyste.ms.

Your pricing page offers 300 requests an hour for small-scale projects and hobbyists, while the commercial page points use at work to paid plans. May a developer at work use the free plan for an occasional search like this? For now, the skill leaves ecosyste.ms out of searches done for work.

Also, sections 9 and 11(c) of the terms seem to rule out scripts like the ones the free plan allows. You may want to reconcile them.

Thank you for running the service.

---
<!-- COMMENTS:END -->
