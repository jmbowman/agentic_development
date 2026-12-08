---
id: AD-454
title: >-
  Run the relayed-routes manual scripts and eval case, and mark the PRIOR-RLY
  specs
status: To Do
assignee: []
created_date: '2026-12-07T03:22:52Z'
updated_date: '2026-12-08T06:09:47Z'
labels: []
milestone: m-3
dependencies: []
references:
  - docs/intent/prior-art-search/prior-art-search-design.md
  - PRIOR-RLY-001
  - AD-136
priority: medium
type: chore
ordinal: 97000
performer: human
effort: M
priority_set_by: agent
sessions:
  - agent: claude-code
    id: 1a433699-d43c-4800-84e8-4156f690bdf6
    role: created
    date: '2026-12-06'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The prior-art skill's relayed routes (LLD Relayed routes; PRIOR-RLY-001 to PRIOR-RLY-029) are verified by manual scripts in evals/prior-art-search/manual.md and the 'Out of reach without a relay' eval case (LLD Testing). Once the skill text, the scripts and the case exist, run them, triage the results into the review log, and mark each spec the runs show met. Map each script to the specs it marks, and name any spec no script reaches, with the reason. When the interactive harness is pinned (AD-136), the scripts become interactive scenarios and the markers change from manual to interactive. Wave 2 of the relayed-routes slice's review found that nothing tracked this.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Each PRIOR-RLY spec is marked from a recorded run, or listed as unreached with a reason
- [ ] #2 The review log has a row for each run
<!-- AC:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
No manual script yet exercises declining a replacement return (PRIOR-RLY-026's decline path); add one, or name it as unreached.
<!-- SECTION:NOTES:END -->

## Comments

<!-- COMMENTS:BEGIN -->
author: claude-code:1a433699-d43c-4800-84e8-4156f690bdf6
created: 2026-12-08T06:09:47Z

---

Unverified: whether Claude Code still lists a tool that a bare-name deny rule blocks, or removes it. PRIOR-RLY-001 handles both (one probe call up front), but which branch the manual scripts exercise depends on it. Note which you saw when you run them.

---
<!-- COMMENTS:END -->
