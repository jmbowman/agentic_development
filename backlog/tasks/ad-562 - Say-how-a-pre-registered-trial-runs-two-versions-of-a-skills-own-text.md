---
id: AD-562
title: Say how a pre-registered trial runs two versions of a skill's own text
status: To Do
assignee: []
created_date: '2026-12-25T08:20:35Z'
labels: []
milestone: m-6
dependencies:
  - AD-167
  - AD-557
references:
  - docs/wiki/pre-registered-trials.md
  - docs/trials/template.md
  - evals/README.md#Experiments
priority: medium
type: docs
ordinal: 149000
performer: agent
agent_tier: moderate
effort: S
priority_set_by: agent
sessions:
  - agent: claude-code
    id: 5d1f59d7-5eeb-45e6-86e1-b98e5b50a95e
    role: created
    date: '2026-12-25'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
docs/wiki/pre-registered-trials.md names a change to a skill among what a trial is for, and its *Arms* bullet and the template's *Arms* prompt list "the commit of the skill and the cases" among what is held fixed. When the change is to the skill's own text (its description, a step, a reference), the arms are two versions of the skill, and nothing says how they are run. The eval task copies the plugin from the checkout it runs in, and evals/README.md says under Experiments that an experiment's arms differ in one thing the scaffold builds, with the plugin loaded in every arm alike. The first trial didn't meet this: its change is a rule that a case appends to the system prompt.

Choose a way, and say it in the guide's *Arms* bullet, the template's *Arms* prompt and the README's Experiments section. The ways seen so far:

1. Two commits that differ only in the skill's text, each arm's batches run from a checkout of its own commit. The eval lock is shared across checkouts, so the batches still run one after another. Each checkout keeps its own results folder and logs, and something has to show that the cases and graders are the same files in both.
2. An experiment whose own files carry the variant text, so that both arms run at one commit, if the runner can be made to load it in place of the plugin's copy.
3. A runner option that names the plugin to load.

Whichever is chosen, say what "the commit" means, in *Arms* and where the guide's steps record it before each batch, for a trial whose arms differ in the skill's text. Do this after AD-557, which changes the README's sentence on what an experiment's arms share.

**Why it matters:** Skill text is what this repo changes most often, so a trial of such a change is a likely second trial, and its writer would otherwise choose the harness while writing the pre-registration.

**Why an agent:** a choice among harness designs with a small docs change; the developer rules where the options differ in cost
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 The guide's Arms bullet and the template's Arms prompt say how the arms are built and run when the change is to a skill's own text, and what is held fixed between them
- [ ] #2 evals/README.md's Experiments section agrees with the guide on what an experiment's arms can differ in
- [ ] #3 Whatever the chosen way needs from the runner or the tests exists, or has a task of its own
<!-- AC:END -->
