---
id: AD-437
title: >-
  Correct how template skills reach project threads and multi-repo cloud
  sessions
status: To Do
assignee: []
created_date: '2026-12-06T12:38:09Z'
labels: []
milestone: m-6
dependencies: []
references:
  - docs/prior-art/2026-12-06-shared-guidance-delivery.md
  - docs/high-level-design.md
  - docs/intent/repo-setup/repo-setup-design.md
priority: medium
type: bug
ordinal: 93000
performer: agent
agent_tier: strong
effort: M
priority_set_by: agent
sessions:
  - agent: claude-code
    id: c742aa7d-7a9e-4b95-aaaa-74df85e50e84
    role: created
    date: '2026-12-06'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The HLD (docs/high-level-design.md, the skills install paragraph and the components row that present the committed SessionStart hook as what gives cloud sessions their skills) and docs/intent/repo-setup/repo-setup-design.md (line 69, which says project threads load no project skills) disagree with Claude Code's current docs. claude-projects.md ("What threads pick up") says project threads load committed skills, root CLAUDE.md and .claude/rules/ from every repository but run no repo hooks, so skills installed by the hook (gitignored under .config/<template>/) are absent there. settings.md says multi-repo sessions outside a project start above the clones and run no repo hooks. Found in the AD-371 review (wave 3, W3-4) while weighing whether an always-loaded rule file can point to template skills. Walk the arrow from the HLD: correct both docs against the current Claude Code docs, and decide how, or whether, template skills reach those session types.

**Why it matters:** this informs AD-372's ruling on what the always-loaded guidance says, which turns on which skills a session can reach. AD-372 need not wait for it: the AD-371 note's Verdict already states those facts, and the planning session can itself rule how template skills reach these sessions.

**Why an agent:** a design correction from cited docs; the developer rules on any choice it raises.
<!-- SECTION:DESCRIPTION:END -->
