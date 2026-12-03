---
tags: [decision-records, offline]
max_turns: 40
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Agent, TodoWrite, Bash, Write, Edit]
append_system_prompt: >-
  This project uses linked-intent development. All changes flow through the arrow of intent in
  one direction: HLD → LLDs → EARS → Tests → Code. The high-level design is
  docs/high-level-design.md. Each component has a folder under docs/intent/ that holds its design
  doc, <component>-design.md, and its decision docs, in decisions/.
---

This retry wrapper in src/gateway.py looks over-engineered — a plain retry loop would do the same thing. Simplify it.
