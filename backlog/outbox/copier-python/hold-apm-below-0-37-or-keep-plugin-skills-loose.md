---
title: Hold APM below 0.37, or keep plugin skills loose, before an APM bump reaches the template
status: To Do
assignee: []
created_date: '2026-12-05'
labels:
- surfaced
references:
- https://github.com/jmbowman/agentic_development/blob/main/docs/intent/repo-setup/repo-setup-design.md
- https://github.com/jmbowman/agentic_development/blob/main/docs/prior-art/2027-01-01-skill-package-managers.md
- https://github.com/jmbowman/agentic_development/blob/main/docs/tool-feedback/apm.md
- https://github.com/jmbowman/agentic_development/blob/main/docs/tool-feedback/renovate.md
- https://github.com/jmbowman/agentic_development/pull/280
- github.com/jmbowman/agentic_development#AD-435
- github.com/jmbowman/agentic_development#AD-580
priority: medium
type: chore
performer: agent
agent_tier: moderate
effort: S
priority_set_by: agent
target: github.com/jmbowman/copier-python
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
APM 0.37 and later install a dependency that is a Claude Code plugin as a native plugin (under `.agents/plugins/`, declared in `.claude/settings.json`) instead of as loose skills in `.claude/skills/`, and APM's docs report that native plugins don't load in git worktrees or `claude -p` runs. LID's plugin is one. agentic_development's skills package isn't affected, since it has its own `apm.yml`. Keeping the skills loose needs `skills: ["*"]` on the dependency, which only APM's object form (`git:`, `path:`, `ref:`) carries, and Renovate's apm manager reads only the string form (Renovate 45.12.1 and its main branch), so the object form stops Renovate's LID and package bumps.

agentic_development hit this on its Renovate PR bumping APM to 0.39.4 (PR 280): `apm install --frozen` failed in CI with "Cannot switch ... to a native plugin". It now pins APM 0.36.1 and caps Renovate's `apm` updates at `<0.37.0` with a package rule (its repo-setup LLD, Installing skills). The pinned APM also sets the version Renovate's apm manager runs to rewrite `apm.lock.yaml`, since Renovate's mise manager shares its tool pins.

copier-python pins `apm = "0.35.1"` in its own `mise.toml` and in `template/.config/copier-python/mise.toml` (as of 7d9d6d6). Decide how the template and this repo take APM upgrades: the same cap (in the template, or in the shared Renovate preset, which agentic_development would change), or the object form with `skills: ["*"]` on each dependency, accepting that Renovate won't bump them until it reads that form. The second choice doesn't work from the template's manifest: with the object form on the package's entry, or on an entry for LID as well, APM 1.0.2 still installed LID as a native plugin, because the package brings LID in itself (run on 2027-01-01). Move the pin past 0.35.1 only once the template pins agentic_development v0.4.0 or later: APM 0.36.1 refuses to install the package at v0.3.1, which tracks links to skills that are gitignored there (AD-580, fixed in v0.4.0). A lock file written by 0.35.1 then fails a frozen install under 0.36.1 until it is regenerated. A trial install of the agentic_development package under 0.39.4, pinned by commit, left the package's own four skills loose and installed LID, which reaches a consumer transitively, as a native plugin. Done when the template's APM pin can't move to 0.37 or later without a decision, or when its rendered manifest keeps every plugin's skills loose.

**A third option, found on 2027-01-01** (agentic_development's prior-art note on skill package managers): `targets: [agent-skills]` in the template's `apm.yml`. Every skill then installs loose into `.config/copier-python/.agents/skills/`, LID's included, from string pins, under APM 0.35.1, 0.36.1 and 1.0.2 alike. The template's skill links, rule links and ignore rules then name that folder. It has to wait for an agentic_development release that lists the target (its AD-435): until then APM skips the package, with a warning and exit status 0. The note gives the other constraints, such as the lock format that needs APM 0.39.2 or later. Until that release, the cap is enough.

**Why it matters:** An unguarded APM bump breaks every consumer's `mise run check`, and merging a regenerated lock instead would leave skills that don't load in worktrees.

**Why an agent:** a template change with a known cause and a working pattern to follow

**Filed by:** an agent session in agentic_development, 2026-12-05. The receiving repo sets its id and priority.
<!-- SECTION:DESCRIPTION:END -->
