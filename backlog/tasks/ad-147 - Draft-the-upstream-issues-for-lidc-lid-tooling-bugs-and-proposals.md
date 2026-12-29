---
id: AD-147
title: Draft the lid-tooling comments and issues for the feedback not yet raised
status: To Do
assignee: []
created_date: '2026-11-16'
updated_date: '2026-12-25T07:46:33Z'
labels:
  - tool-feedback
  - upstream
milestone: m-6
dependencies: []
references:
  - docs/tool-feedback/lid-tooling.md
priority: medium
type: upstream
performer: agent
agent_tier: moderate
effort: M
priority_set_by: agent
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The maintainer filed this repo's lidc bugs among EtaCassiopeia/lid-tooling issues #68 to #79 on 2026-12-07, most with a plan, so no issue is left to draft for bugs 1 to 6. What docs/tool-feedback/lid-tooling.md holds that upstream doesn't have yet, in the page's suggested order: issues for bugs 8 to 13, which v0.4.0 ships (the `lid-mcp` gaps, and aligning where the spec prefix is read with LID 1.4, which upstream documents as LID 1.2's specs-file placement; group them as upstream's style suggests), then one for enhancement (g) (a project's chosen checks in the editors and Orca), then (e) EARS lint, (d) impact query and (i) spec queries from the command line, then (c) lost-link guard. Optionally, a comment on #109 adding bug 7's `next:` key and parallel-worktree case to the limit the maintainer already recorded there (a deleted spec ID offered again as the next free one). Not here: (a) staleness by hash and (b) runner-proven coverage, which AD-189 proposes after AD-220; (f), held; and (h), which AD-391 offers upstream after its local check has run. Before drafting, re-check each against upstream's current issues and code, since the project now moves daily, and re-run this repo's own figures on the current tree (the page's (e) figures date from 2026-11-10). Each draft follows the maintainer's issue style (What's wrong / How to reproduce / Proposed fix). Done when the issues for bugs 8 to 13, (g), (e), (d), (i) and (c), and the #109 comment if drafted, are shown inline.

**Why it matters:** Upstream acts on feedback quickly, so well-evidenced proposals are the cheapest way to strengthen this repo's coverage gate.

**Why an agent:** text from recorded source reads
<!-- SECTION:DESCRIPTION:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
2026-12-25: lidc 0.5.0 (upstream #184) ships enhancements (d), the impact query, and (i), spec queries from the command line, and next-id, which bears on bug 7. Check bugs 7 to 13 and the enhancements against 0.5.0 and update docs/tool-feedback/lid-tooling.md before drafting anything.
<!-- SECTION:NOTES:END -->

## Comments

<!-- COMMENTS:BEGIN -->
author: claude-code 5d1f59d7-5eeb-45e6-86e1-b98e5b50a95e
created: 2026-12-25T07:46:33Z

---

lid-tooling v0.5.0 shipped enhancements (d) (`lidc impact`) and (i) (`lidc specs` and `lidc refs`), as docs/tool-feedback/lid-tooling.md now records, so neither needs an issue. Upstream's changelog, read on `main` on 2026-12-25, lists (i)'s `lid_list_specs` half under 0.5.0 too: a `line` field, a `status` filter and `include_text`. What is left for this task: the issues for bugs 8 to 13, (g), (e) and (c), and the #109 comment if drafted (AD-556).

---
<!-- COMMENTS:END -->
