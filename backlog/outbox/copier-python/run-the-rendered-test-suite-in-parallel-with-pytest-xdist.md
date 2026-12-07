---
title: Run the rendered test suite in parallel with pytest-xdist
status: To Do
assignee: []
created_date: '2026-12-06'
labels: []
references:
- copier-python:template/.config/copier-python/mise.toml:49
- copier-python:README.md:16
- https://github.com/jmbowman/agentic_development/blob/main/docs/intent/repo-setup/repo-setup-design.md
priority: medium
type: feature
performer: agent
agent_tier: moderate
effort: M
priority_set_by: agent
target: github.com/jmbowman/copier-python
sessions:
  - agent: claude-code
    id: bf521231-a1c2-4515-97d7-a144938e9938
    role: created
    date: '2026-12-06'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The rendered `test` task runs `uv run --locked pytest`, so a consumer's suite runs on one core, locally and in the shared check workflow alike. agentic_development now runs its own suite as `uv run --locked pytest -n auto` with pytest-xdist (MIT) as a dev dependency: about 3,500 tests dropped from about 100 s to about 35 s on a 4-core, 8-thread laptop, with no test changes needed. GitHub's standard Linux runners give public repositories 4 vCPUs and private ones 2, so consumers' CI gains too. Its repo-setup LLD (linked above, section "Running the tests" and its Decisions rows) records the choices: the flag in the task's command rather than `addopts`, so single-file runs start no workers; `auto` workers; xdist's default distribution; and why splitting the suite across CI jobs wasn't worth its repeated setup.

The template doesn't own consumers' dependencies: it renders no `pyproject.toml`, and its README lists pytest among what a consumer brings. So `-n auto` in the rendered `test` task would fail with "unrecognized arguments: -n" in any consumer without pytest-xdist, including existing consumers on their next template update. The receiving session decides how consumers get pytest-xdist (a documented requirement, a copier answer that adds the flag, or detection in the task), what a template update does to a consumer without it, and how a consumer whose tests aren't parallel-safe opts out.

**Why it matters:** Cuts every consumer's local and CI test time by roughly the runner's core count.

**Why an agent:** a template change with a clear precedent and measurements

**Filed by:** an agent session in agentic_development, 2026-12-06. The receiving repo sets its id and priority.
<!-- SECTION:DESCRIPTION:END -->
