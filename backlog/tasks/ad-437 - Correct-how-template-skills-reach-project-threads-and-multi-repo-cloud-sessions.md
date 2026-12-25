---
id: AD-437
title: >-
  Correct how template skills reach project threads and multi-repo cloud
  sessions
status: To Do
assignee: []
created_date: '2026-12-06T12:38:09Z'
updated_date: '2026-12-24T02:57:43Z'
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

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Requirement from AD-372's ruling (docs/decisions/process-component.md, Question 3 and Open question 1): the `delivery-loop` skill's always-loaded core reaches repos through a directory link under .claude/rules/ to the installed skill, so where template skills are absent the link dangles. Whatever route this task gives template skills in project threads and multi-repository sessions must also make the core's rule link resolve there and keep the repo's claudeMdExcludes effective there (for example by leaving out the excluded files), or state that the core stays absent or that overrides don't hold there. If project threads come into use in these repos before this task is done, Question 3 goes back to the developer.

The same holds for every skill that ships a rules/ folder, not only delivery-loop: prior-art-search has one too (AD-544).
<!-- SECTION:NOTES:END -->
