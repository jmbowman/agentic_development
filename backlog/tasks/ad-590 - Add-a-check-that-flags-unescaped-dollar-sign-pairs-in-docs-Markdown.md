---
id: AD-590
title: Add a check that flags unescaped dollar-sign pairs in docs Markdown
status: To Do
assignee: []
created_date: '2027-01-02T00:04:14Z'
labels:
  - loose-end
milestone: m-8
dependencies: []
priority: low
priority_set_by: agent
type: feature
performer: agent
agent_tier: moderate
effort: S
sessions:
  - agent: claude-code
    id: 31e70ce8-b2e2-446c-837e-a23f48c40d1a
    role: created
    date: '2027-01-01'
ordinal: 169000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Markdown renderers with math support (GitHub among them) read two unescaped dollar signs on a line as a math span, so prices such as "\$30 to \$40" render as italics or math. docs/wiki/paywalled-papers.md was written that way, in a table, and was fixed at hand-back; docs/wiki/success-stories/*.md already escape every dollar sign as \$. No check catches an unescaped pair today.

**Why an agent:** a small test over docs/**/*.md, with the fixed page and the success-stories pages as cases.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 mise run check fails on a docs Markdown file with two unescaped dollar signs on one line outside code spans and fenced blocks
- [ ] #2 It passes on escaped dollar signs and on dollar signs inside code
- [ ] #3 It passes on the repo's current docs
<!-- AC:END -->
