---
id: AD-442
title: Rule on how skills may ship Rust helpers
status: To Do
assignee: []
created_date: '2026-12-06T17:11:47Z'
labels: []
milestone: m-6
dependencies:
  - AD-440
  - AD-445
priority: low
type: decision
ordinal: 96000
references:
  - docs/prior-art/2026-12-06-rust-in-agent-skills.md
performer: human
effort: S
priority_set_by: agent
sessions:
  - agent: claude-code
    id: 508d2c98-c8ba-47b8-ace4-f22694e7f70f
    role: created
    date: '2026-12-06'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The AD-101 search (docs/prior-art/2026-12-06-rust-in-agent-skills.md) recommends a delivery form for Rust helpers in skills: each helper published as a maturin bindings=bin wheel on PyPI; skill text and plugin hooks call it with a pinned `uvx --from <package>==<version>`; CI and pre-commit checks pin the same package in a repo with mise's pipx: backend and run it from CI or a prek language: system hook. It ranks mise's github: backend level with that blend if `mise x github:` can serve skill text and hooks. Python standard-library scripts stay the default until AD-445 answers whether Rust is worth choosing for skill code: whether skills that use Rust well exist, and whether Rust gives code as correct or more so, and safer, for less agent effort than Python checked by a type checker. That answer decides whether skills may ship Rust helpers at all; the delivery form matters only if they may. AD-440's results (whether mise's uv graph installs through the work mirror, each hook form's start-up, uvx's behaviour without an index, whether a uvx call runs under Claude Code's sandbox, whether a Renovate bump of a pipx: pin, or a template consumer's lock-refresh run, keeps CI's locked install working, which may need uv in the lock-refresh step and so a change to the lock-refresh LLD's no-tool-installs safety row) bear on whether the recommendation holds or checks fall back to mise's github: backend, and whether `mise x github:` works for skill text and hooks. Rule on it once AD-440's and AD-445's results are in, and record the ruling and its date in the note's Verdict section. AD-441 carries out an accepted form when a skill first needs a Rust helper; the task tool has no field for that trigger, so the ruling also says whether AD-441 starts now or waits. To wait, the session recording the ruling creates a decision task (performer human) to name the first skill that needs a Rust helper, and adds it to AD-441's dependencies.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 The note's Verdict section records the ruling and its date
- [ ] #2 The ruling says whether AD-441 starts now or waits for a skill that needs a Rust helper; a wait is a decision task in AD-441's dependencies
<!-- AC:END -->
