---
id: AD-101
title: Run the prior-art search for Rust in agent skills
status: Done
assignee: []
created_date: '2026-11-16'
updated_date: '2026-12-06T17:48:31Z'
labels:
  - prior-art
milestone: m-3
dependencies: []
references:
  - >-
    docs/prior-art/2026-11-05-leads-from-source-calibration.md#Rust in agent
    skills
  - docs/prior-art/2026-12-06-rust-in-agent-skills.md
priority: low
type: search
performer: agent
agent_tier: strong
effort: M
priority_set_by: agent
sessions:
  - agent: claude-code
    id: 508d2c98-c8ba-47b8-ace4-f22694e7f70f
    role: finished
    date: '2026-12-06'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Seeds for a search on shipping Rust (compiled helpers) with agent skills: microsoft/wassette, symposium, agent-sh/agnix, daixudk96-max/agent-skill-gate, and papers Agent Skills for LLMs (2602.12430), SWE-Skills-Bench (2603.15401), MVVM, Names Are Not Objects, Hidden Licensing Risks in the LLMware Ecosystem. The note found no paper on shipping compiled helpers with skills. Run the prior-art-search skill and save a dated note. Done when a verdict is recorded.

**Why it matters:** Informs whether skills in this repo may ship compiled helpers.

**Why an agent:** Runs the search skill
<!-- SECTION:DESCRIPTION:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Ran the full-method prior-art search and saved docs/prior-art/2026-12-06-rust-in-agent-skills.md. Recommended verdict, for the developer's ruling (decision task AD-442): a blend. Publish each Rust helper as a maturin bindings=bin wheel on PyPI; skill text and plugin hooks call it with a pinned uvx --from (about 31 ms, within the start-up threshold), and CI and pre-commit checks pin the same package in a repo with mise's pipx: backend, run from CI or a prek language: system hook. Python standard-library scripts stay the default: Rust pays where a crate, its types, or reuse outside skills justify it. Verified in source: maturin's bin_binding.rs, mise's pipx.rs, pipx/lock.rs and lockfile sidecars, the pinned Renovate's mise manager, this repo's mise.lock; hooks docs read verbatim. Open risks: a uvx call fails where uv has no configured mirror; mise pipx: pins take their index from mise's pypi.registry_url and install a recorded uv graph, untested through a mirror ; the agent's sandboxed Bash tool may not be able to write uv's cache (AD-440 tests all of these now with an existing wheel); the first helper's remaining work is AD-441. The search's broken route tactics are in AD-439.
<!-- SECTION:FINAL_SUMMARY:END -->
