---
id: AD-445
title: >-
  Search for skills that use Rust well, and for evidence on whether Rust beats
  Python for skill code
status: To Do
assignee: []
created_date: '2026-12-07T00:01:57Z'
labels:
  - prior-art
milestone: m-3
dependencies: []
references:
  - docs/prior-art/2026-12-06-rust-in-agent-skills.md
  - AD-101
priority: medium
type: search
ordinal: 97000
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
The developer expects to move a lot (though far from all) of skill functionality from prose into code, and wants to choose the language that code is built on. The AD-101 search (docs/prior-art/2026-12-06-rust-in-agent-skills.md) answered only how a compiled Rust helper reaches the machine a skill runs on; it read every candidate for delivery, not for quality or benefit. This search answers the question AD-101 was meant to: are there good examples of Rust used well to enhance skills (skill prose and Rust code dividing the work well), and does Rust give significant advantages over Python for such code? The main advantage in question is correctness for less agent effort: the Rust compiler catches whole categories of errors that in Python need a much more thorough test suite or very thorough agentic review. The fair baseline is Python checked by a strict type checker (this repo runs ty), not untyped Python. Also weigh: security (whether Rust packages have fewer vulnerabilities on average than Python ones, against the supply-chain surface of a crate's transitive dependencies, build.rs and proc macros, and today's standard-library-only Python default, which has no dependencies); token and compile-time costs in an agent's loop; how agents read a compiled helper's source when it isn't beside the skill; and the limit that claude.ai uploads and the API's network-less container can run only Python. Leads from AD-101's records (read for delivery only): blockwatch, flowmark-rs (a Rust port beside its Python original under one SKILL.md), portkit and claude-guard (parity fixtures and differential tests for Python-to-Rust ports), Loutiria/rust-first (small evals of Python-to-Rust ports), pabal and rightkit-hooks (typed hook payloads), agnix, destructive_command_guard and doctrine (license-rejected for redistribution, readable for ideas), vsdd-factory, and the tools seen only by description in AD-101's GitHub records (squeez, vibeguard, cc-audit, lean-ctx, cxpak, hcom, typemux-cc). The papers in AD-101's Papers section on agents writing Rust are a starting set; none compares Rust with typed Python. Delivery is AD-101's subject: check candidates against it, don't rank by it. The result feeds the developer's ruling in AD-442.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 The note names exemplars of skills whose Rust code is used well, each read in source for how its skill text and code divide the work and how the code is tested, or says none was found
- [ ] #2 The note weighs Rust against Python checked by a strict type checker for agent-written skill code, on correctness for agent effort, token and compile-time cost, and security, citing what it read and tagging each claim by evidence kind
- [ ] #3 The note says how agents can read a Rust helper's source when it isn't beside the skill, from what the exemplars do
<!-- AC:END -->
