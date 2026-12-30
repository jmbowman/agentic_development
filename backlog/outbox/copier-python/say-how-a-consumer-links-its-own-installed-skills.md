---
title: Make a consumer's skill links when its skills are installed, instead of committing them
status: To Do
assignee: []
created_date: '2026-12-30'
labels:
- surfaced
references:
- https://github.com/jmbowman/agentic_development/blob/main/docs/high-level-design.md
- https://github.com/jmbowman/agentic_development/blob/main/docs/intent/repo-setup/repo-setup-design.md
- https://github.com/jmbowman/agentic_development/blob/main/mise.toml
- github.com/jmbowman/agentic_development#AD-580
- github.com/jmbowman/agentic_development#AD-23
priority: medium
type: feature
performer: agent
agent_tier: strong
effort: M
priority_set_by: agent
sessions:
- agent: claude-code
  id: 74fedf90-fc50-4ed3-b207-4e56020ec31c
  role: created
  date: '2026-12-30'
target: github.com/jmbowman/copier-python
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The template commits a link in `.claude/skills/` and `.agents/skills/` for each skill it delivers, and each points into the gitignored `.config/copier-python/.claude/skills/`. That has three costs:
- **A rendered repo that is itself an APM package can't be installed.** APM (seen in 0.36.1 and 0.39.4) refuses a package that commits a link to something its commit doesn't hold. agentic_development, which is such a package, can't take the template until this changes (its AD-23).
- **A release of the skills package that adds, renames or removes a skill needs its links edited by hand** on the bump PR.
- **`copier update` never deletes a symlink,** so a removed skill leaves dangling links that a person deletes in every consumer.

agentic_development had the same problem with its links to LID's skills, and fixed it in v0.4.0 (AD-580): its `skills` task makes the links after `apm install --frozen`, removes the ones whose skill is gone, and leaves every other entry alone, and `.gitignore` ignores them. Its `mise.toml` and repo-setup LLD (Skills layout, Installing skills) are a working example.

The idea, which agentic_development's developer approved as a draft on 2026-12-30: the template's `skills` task makes the links in the consumer's root the same way. Design it through LID here. To settle:
- how the made links are ignored without the template taking over the repo-owned root `.gitignore`, while a repo's own skills and links in the same directories stay tracked;
- how existing consumers drop the committed links, since `copier update` won't delete them (a copier migration, or a step in the release notes);
- whether the rule links planned in the draft that loads the delivery-loop core are made the same way, so that they needn't be committed first;
- what happens to the template tests that require a committed link per locked skill, and to the `skill-links` check.

It also settles what a consumer does with a skill it installs from its own `apm.yml`. The README's Skills section, and the baseline-files LLD under "In a consumer", say to add the `.agents/skills/<name>` link by hand and don't say to ignore it, while agentic_development's HLD says the task that installs the skill makes the link, gitignored. The template's `skills` task installs only `.config/copier-python/`, so either it covers the repo's own `apm.yml` too, or both passages describe the task a consumer adds.

agentic_development's HLD ("Every repo lays out its skills the same way") says the template's links are committed, so report the outcome back there for that text to change. This needn't come before the bump to v0.4.0: that PR can add its links by hand, as the draft for the three new skills says.

Done when a rendered repo has no committed link to an installed skill, `setup` and the session hook leave every link in place, and the README and LLD say so.

**Why it matters:** any rendered repo can be an APM package, and skills releases reach consumers with no links to edit.

**Why an agent:** a design with a working example to follow.

**Filed by:** an agent session in agentic_development, 2026-12-30. The receiving repo sets its id and priority.
<!-- SECTION:DESCRIPTION:END -->
