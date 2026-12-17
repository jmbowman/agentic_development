---
id: AD-145
title: Draft the upstream issues for LID feedback
status: To Do
assignee: []
created_date: '2026-11-16'
updated_date: '2026-12-15T05:26:01Z'
labels:
  - tool-feedback
  - upstream
milestone: m-6
dependencies:
  - AD-265
references:
  - docs/tool-feedback/lid.md
  - docs/prior-art/2026-11-06-decision-records-and-lid.md
priority: medium
type: upstream
performer: agent
agent_tier: strong
effort: M
priority_set_by: agent
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Draft the LID (jszmajda/lid) items from docs/tool-feedback/lid.md in its stated order: one discussion pairing item 1 (decision citations checked like @spec) with Discussion #33 and issue #105; later items 2 (tie decisions to EARS), 3 (decision-doc structure check); hold item 5 (reopening conditions); item 4 (deliver decisions) after local builds; item 6 (evidence for #79); item 7 (setup docs at docs/setup.md:59 overstate enforcement). The first discussion depends on the local builds of items 1 and 4. Done when the first discussion text and the item 7 docs issue are shown inline.

**Why it matters:** Aligns LID's decision-doc handling with what this repo already needs.

**Why an agent:** text from recorded evidence
<!-- SECTION:DESCRIPTION:END -->

## Comments

<!-- COMMENTS:BEGIN -->
author: e0dd7666-ec60-4d8b-8f57-a1be7081cb09
created: 2026-12-15T04:35:46Z

---

docs/tool-feedback/lid.md now has item 8 (project-declared frontmatter keys in LID's doc templates), added by AD-251's design: the knowledge base needs a type and description on every docs/ page, LID-written ones included. Draft it with the others.

---

author: e0dd7666-ec60-4d8b-8f57-a1be7081cb09
created: 2026-12-15T05:26:01Z

---

Before filing item 8 (docs/tool-feedback/lid.md), add to its Where the LID files that land in docs/ without templates: update-lid's vendored workflow doc (references/workflow-doc.md, copied to docs/lid/workflow.md) with its re-sync rule (the version walk re-copies the file only when it is unmodified from its stamped version, .claude/skills/update-lid/SKILL.md:84, so adding type and description by hand turns that mechanical re-sync into a manual one), and the per-segment arrow-overlay docs update-lid manages under docs/arrows/ (SKILL.md:148). Both are bundle pages under the knowledge-base pages design, so the site check fails on them without the keys. This repo has no docs/lid/ and only docs/arrows/index.yaml today, so nothing fails here yet. When item 8 is widened, widen the pages design's bullet in How pages gain their keys (docs/intent/knowledge-base/pages/pages-design.md) from "LID's own templates" to "LID's own templates and vendored docs".

---
<!-- COMMENTS:END -->
