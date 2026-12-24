---
id: AD-440
title: Settle how a skill's Rust helper reaches hooks before the first one ships
status: To Do
assignee: []
created_date: '2026-12-06T15:56:54Z'
labels: []
milestone: m-6
dependencies: []
priority: low
type: spike
ordinal: 94000
references:
  - docs/prior-art/2026-12-06-rust-in-agent-skills.md
performer: agent
agent_tier: strong
effort: M
priority_set_by: agent
sessions:
  - agent: claude-code
    id: 508d2c98-c8ba-47b8-ace4-f22694e7f70f
    role: created
    date: '2026-12-06'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The AD-101 search (docs/prior-art/2026-12-06-rust-in-agent-skills.md) recommends, for the developer's ruling, that a skill's Rust helper ship as a maturin bin wheel on PyPI: skill text and plugin hooks call it with `uvx --from <package>==<version>`, and CI and pre-commit checks pin the same package in a repo with mise's pipx: backend. Six delivery questions can be tested now, with an existing maturin bin wheel such as prek or blockwatch-cli, before any helper is written; their results decide whether the recommendation holds or falls back to mise's github: backend for checks, and feed the developer's ruling (AD-442) and AD-441.

- In a repo whose mise.lock is at revision 2 or later (this repo's is 3, though it has no pipx: pin yet), mise records a pipx: tool's uv dependency graph in a sidecar under .mise/locks/, and both CI's `mise install --locked` (mise-action adds the flag when a mise.lock exists: HLD, check-workflow LLD Lock files row) and a developer's or the template session-start hook's plain `mise install` installs from it with `uv sync --frozen --no-build` and --no-config, taking the index from the tool's registry_url option or the pypi.registry_url setting, so a mirror in the user's uv.toml doesn't apply. A failed graph install is an error, with no fallback. (Without a graph, as in a consumer that hasn't committed a mise.lock, which the template recommends but doesn't ship, mise uses `uv tool install` and sets UV_INDEX from pypi.registry_url, defaulting to pypi.org, which, by inference from uv's docs, uv ranks above a uv.toml index; so on both paths the mirror is set through mise.) Whether a graph recorded against pypi.org installs on a machine that reaches only a mirror is untested; a uv lock file beside a PEP 723 script fails on work machines (task-tracker LLD, How the tool is run). A local index standing in for the mirror is enough to test it.
- A hook's start-up depends on its form: `uvx --from` (measured at 31-35 ms for a cached ruff), `mise x --` (about 21 ms), or the binary by name, which works only when Claude Code was started with mise's paths, since hooks inherit Claude Code's environment and CLAUDE_ENV_FILE reaches only the Bash tool.
- What a uvx call does when no index is reachable, so AD-441 can tell the agent what to do instead.
- Whether a uvx call runs through the agent's Bash tool under Claude Code's sandbox, which the HLD turns on: there uv's cache under ~/.cache isn't writable, and whether the sandbox's network rules must also allow the index is untested. The prior-art-search skill's harvester sets UV_CACHE_DIR to a gitignored directory in the repo for the cache (prior-art-search LLD, In a sandboxed shell).
- Whether a Renovate bump of a pipx: pin records the new version's uv graph: Renovate 45.12.1's mise manager installs only mise for its lock refresh (artifacts.js:71-76, safe mode), and mise skips the graph with a warning when no uv is available (src/lockfile/generate.rs:776-785), after which CI's `mise install --locked` stops on the entry (src/backend/pipx.rs:590-606). Template consumers' locks are refreshed instead by .github/workflows/lock-refresh.yml, which runs `mise lock` with `install: false` and MISE_SAFE=1, so the same skip may happen there unless uv is on the runner's PATH. Renovate commits that write npm sidecars (such as 09a440c in this repo) are a control.
- Whether mise's github: backend can serve skill text and hooks as well as checks: machines that reach package indexes only through a mirror can still install GitHub release assets through mise, so `mise x github:<owner>/<repo>@<version> -- <binary>` might stand where `uvx --from` does, with no PyPI project. The note ranks it level with the blend if it works. An existing cargo-dist release, such as blockwatch's, is enough to test it.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Both `mise install --locked` (as CI runs it through mise-action) and a plain `mise install` of a pipx: pin whose graph was locked against pypi.org succeed, with pypi.registry_url set to a mirror, on a machine that reaches only that mirror; or each failure is recorded, with whether a missing or unusable graph errors in each form, and the note's fallback for checks (mise's github: backend) is named. The same install is also tried with a uv proxy index for pypi.org set through UV_PROXY_INDEX environment variables (a uv preview feature; the pinned uv's support is part of the test), and an install without a recorded graph, with pypi.registry_url set to the mirror, is recorded as a third case
- [ ] #2 A plugin hook runs an existing bin-wheel binary in each form (uvx --from with a pinned version, mise x, by name), with each form's start-up time measured, including a run where Claude Code was started without mise's paths (as in a cloud session, where the SessionStart hook adds them only to CLAUDE_ENV_FILE)
- [ ] #3 The output of a pinned uvx call with no reachable index is recorded
- [ ] #4 A pinned uvx call runs through Claude Code's sandboxed Bash tool, with the UV_CACHE_DIR and network settings it needs recorded, or its failure recorded
- [ ] #5 Renovate's mise manager, run on a bump of a pipx: pin, is recorded writing (or not writing) the new version's uv graph, and the result passes (or fails) `mise install --locked`; if it fails, the consequence is named for AD-442 (a uv tool constraint for the refresh, or mise's github: backend for checks; any remedy that runs through the lock-refresh workflow needs uv in its `mise lock` step, which would change that LLD's no-tool-installs safety row), each of which would change the HLD and the lock-refresh LLD. The lock-refresh workflow's `mise lock` step, run on a pipx: pin change, is recorded the same way, with whether uv is on its PATH
- [ ] #6 `mise x github:<owner>/<repo>@<version> -- <binary>`, for a tool not in the repo's mise.toml, is recorded installing and running a pinned cargo-dist release on first use (or failing), from a plugin hook and from the agent's Bash tool, including under the sandbox, with its start-up time once installed and whether it checks the asset's checksum or attestation without a mise.lock entry
<!-- AC:END -->
