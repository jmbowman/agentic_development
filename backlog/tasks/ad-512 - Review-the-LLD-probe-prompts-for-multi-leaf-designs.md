---
id: AD-512
title: Review the LLD probe prompts for multi-leaf designs
status: To Do
assignee: []
created_date: '2026-12-17T03:37:54Z'
labels:
  - loose-end
milestone: m-6
dependencies: []
references:
  - AD-251
priority: medium
type: chore
ordinal: 120000
performer: agent
agent_tier: moderate
effort: M
priority_set_by: agent
sessions:
  - agent: claude-code
    id: e0dd7666-ec60-4d8b-8f57-a1be7081cb09
    role: created
    date: '2026-12-16'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
AD-251 ran tools/lld-probes/edge-case-probe.md and decision-coverage.md on three leaf LLDs under one sub-HLD. Three problems recurred:
- The prompts let a reader open only the LLD (and its specs). Several findings were already settled in a sibling leaf or the sub-HLD, and readers listed them as possible false positives.
- The coverage check has no rule for definitions in a specs file's preamble, which readers had to decide whether to count as specs, or for a choice that only the consuming project's configuration enforces, such as a preprocessor's place in mdBook's order.
- Findings that rested on a reader's general knowledge of a third-party tool, unchecked, came back as path findings, though the edge-case prompt says to leave out tool claims no repo file decides.

Decide what each prompt should do about these, and change the prompts and the lld-probes design and specs to match, walking LID.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 The lld-probes design says how a probe on a leaf with siblings treats text the sub-HLD or a sibling settles, how the coverage check treats preamble definitions and consumer-config choices, and how a finding that rests on unchecked tool knowledge is marked
- [ ] #2 The two prompts carry those rules
- [ ] #3 mise run check passes
<!-- AC:END -->
