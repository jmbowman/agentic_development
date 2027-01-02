---
id: AD-577
title: >-
  Fold the lessons of the AD-554, AD-556 and AD-167 review loops into the
  delivery-loop references
status: To Do
assignee: []
created_date: '2026-12-29T19:11:05Z'
updated_date: '2027-01-02T00:44:54Z'
labels:
  - loose-end
milestone: m-6
dependencies: []
references:
  - AD-554
  - AD-556
priority: medium
type: docs
ordinal: 156000
performer: agent
agent_tier: moderate
effort: M
priority_set_by: agent
sessions:
  - agent: claude-code
    id: 5d1f59d7-5eeb-45e6-86e1-b98e5b50a95e
    role: created
    date: '2026-12-29'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Three slices were delivered in one session through eleven review waves, and the reviewers, triage agents and fix appliers left process notes that the delivery-loop references do not yet carry. Walk them into skills/delivery-loop/references/ (review-loop.md and briefs.md) through the delivery-loop design and specs.

Snapshots: a wave's snapshot taken before the wave's review-log rows are written makes the next wave see those rows as part of the batch; take it after. Briefs described the snapshot paths wrongly once; a brief names one real path.

Triage: its quotations of a record twice dropped the clause that mattered, and the fix built on the quotation repeated the omission, so a later wave re-runs the lookup and reads the whole record. Its lists of other places a fix must land named a place as changing under another finding when that finding changed a different sentence, so the applier checks each listed place against the applied diff. A fix that states something about a set (only, one, none) is checked against the whole set.

Briefs: finding IDs repeat across waves (A1 in two waves) unless the brief prefixes them with the wave. A reviewer told to change nothing needs a test command that writes no cache, and its scratch folder has to be created before a redirect into it. Search terms for related tasks work when taken from the task's own wording and fail on generic words. A lens that scopes a check by a label misses records filed under another label. Comparing a summary cell with the table row behind it finds overstatements faster than going to the record.

Records: a review-log row written before deferred tasks exist cannot name their IDs; create the tasks first.

**Why it matters:** each of these cost a finding, a wrong fix or a repeated wave in this session.

**Why an agent:** edits to skill references and their design, from recorded notes.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Each lesson above is stated in the reference that owns it, or dropped with the reason
- [ ] #2 The delivery-loop design and specs are changed before the references, where a lesson changes a rule
<!-- AC:END -->

## Comments

<!-- COMMENTS:BEGIN -->
author: claude-code 45004644-dea7-446b-aef6-ab7f3231680d
created: 2026-12-30T00:22:31Z

---

From the review loops of AD-551 and AD-548 (2026-12-25), three lessons for briefs and triage. (1) Check the replacement text a reviewer suggests against the whole source, passages that point the other way included: it was partly false or one-sided in all five AD-551 waves that had findings before delivery. (2) Give parallel reviewers separate output folders: one printed the finished report of the other while checking that the shared folder was empty. (3) Take the shape of a test mutation from the docs of the tool, not from the test: a mutation that put `model` where the test looked was caught, while the documented place, under `execution:`, went unchecked.

---

author: 74fedf90-fc50-4ed3-b207-4e56020ec31c
created: 2026-12-31T00:16:40Z

---

From the review loops of AD-580 (2026-12-30), four lessons for briefs and triage. (1) Check a claim about what an install does by installing, in an empty project and again in a fresh clone: the README and the release notes agreed with each other on a false claim about hooks, and a clone without one of the written files got its hook entries twice. (2) Have a reviewer read release notes as each kind of upgrader. (3) Run a shipped shell script under other implementations of its utilities too: a race in `rm -f` showed with busybox and uutils, not with GNU. (4) Check that a test a reviewer suggests covers what it claims, not only that it kills the named mutations.

---

author: 715eed7d-e010-4b57-bb86-aeb1c165922e
created: 2027-01-02T00:44:54Z

---

From the review loop of AD-585 (2027-01-01), one lesson for briefs: search for affected tasks by the words of the subject as well as by task ID. AD-303 named AD-435 only as "the task that moves this repo to APM 0.37 or later", so a search for the ID missed it, and `why` lists only dependents declared in frontmatter.

---
<!-- COMMENTS:END -->
