---
id: AD-467
title: >-
  Separate a core edge-case enumeration method from its uses, and run it on
  prior-art notes
status: To Do
assignee: []
created_date: '2026-12-09T00:35:33Z'
updated_date: '2026-12-12T03:22:01Z'
labels: []
milestone: m-6
dependencies: []
references:
  - tools/lld-probes/edge-case-probe.md
  - docs/intent/lld-probes/lld-probes-design.md
  - docs/review-log/2026-12-06-prior-art-guidance-delivery.md
priority: medium
type: feature
ordinal: 99000
performer: agent
agent_tier: strong
effort: L
priority_set_by: agent
sessions:
  - agent: claude-code
    id: cc1fc8c8-2334-4a49-9d67-52b351f46104
    role: created
    date: '2026-12-08'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The edge-case probe (tools/lld-probes/edge-case-probe.md, a reimplementation of BMAD's edge-case hunter from AD-179) is written for one use: an LLD, read whole, with specs, tests and tmp/ off limits. AD-438 lesson 2 asks for the same lens on a prior-art note's verdict and its strongest alternative before the note's first review wave: the AD-371 note took ten waves and three escalations, and several accepted findings were unexamined paths through the verdict's reasoning (an onboarding step dropped from a cost, a route that didn't compose with another) of the kind the probe traces (docs/review-log/2026-12-06-prior-art-guidance-delivery.md). Other uses are likely: code review, plans, rule changes. The developer's direction (2026-12-08): rather than copying the probe into a note version, work out which parts of the method are general (tracing branch points and boundaries, fixed sets, falsifying the author's claims, reporting only unhandled paths, handled-path rules) and which belong to one use (what the reader is given, what it may open, what counts as handled, the report's parts, how findings are ruled on), so the general parts live in one place (a core skill or prompt, say) and each use is a thin wrapper that adds its own instructions. Check first how BMAD and other prior art split the method from its uses (a prior-art search if the core becomes a new skill), and fold in AD-433's notes on the probe prompts. Then add the prior-art-note use, and the rule in AGENTS.md that runs it before a note's first review wave.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 The general method is stated in one place, and the LLD probe and the prior-art-note probe each reuse it rather than restating it
- [ ] #2 A prior-art note gets an edge-case run over its verdict and its strongest alternative before its first review wave, under a rule in AGENTS.md
<!-- AC:END -->

## Comments

<!-- COMMENTS:BEGIN -->
author: cc1fc8c8-2334-4a49-9d67-52b351f46104
created: 2026-12-12T03:22:00Z

---

From AD-438's three edge-case probe runs (2026-12-08): each reader ran `git diff HEAD --word-diff=plain` on the LLD to find the changed passages inside the sections its brief named (Steps, Report), since those sections made up most of an 860-line LLD. The probe prompt neither allows nor forbids reading a diff, and has no place to record that one was read. The probes design says the edge-case reader gets "the LLD only, plus the changed sections' headings for a revision", and rejects checking removed text because it "needs the diff, which the reader isn't given" (docs/intent/lld-probes/lld-probes-design.md, Decisions & Alternatives), so the readers stepped outside the design. When the core method is split from its uses, settle whether a reader may see the diff, and whether a brief names the changed passages or rows as well as their sections.

---
<!-- COMMENTS:END -->
