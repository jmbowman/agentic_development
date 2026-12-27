---
id: AD-566
title: Build the general tool for skills that write reports from checked records
status: To Do
assignee: []
created_date: '2026-12-27T05:32:40Z'
labels: []
milestone: m-6
dependencies:
  - AD-90
references:
  - docs/prior-art/2026-12-25-report-and-record-validation.md
  - docs/prior-art/2026-12-06-rust-in-agent-skills.md
  - docs/high-level-design.md
priority: high
type: feature
ordinal: 146000
performer: agent
agent_tier: strong
effort: L
priority_set_by: agent
sessions:
  - agent: claude-code
    id: 581f3e60-1a92-497f-a76b-e9b092bab173
    role: created
    date: '2026-12-27'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Skills here spend much of their text on output formats: allowed values, required fields, what follows from what, and how a table is laid out. Agents still break those rules, even with a template to fill in (AD-78: five of six runs filled in the template and all six failed). AD-90 searched for a tool and recommends Pydantic plus one custom piece of medium size. The developer asked on 2026-12-27 that the piece be built as the first of a toolbox of techniques for writing effective skills with little prose and compact specifications, not as a repair for prior-art-search. So it is a component of its own, with its own design, and prior-art-search (AD-66) is its first user. The starting design the developer accepted is in the notes below; the LLD confirms or changes it.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 A skill supplies only its record types with their allowed values, its rules, each with a one-sentence message, and its report layout; the general part names no skill, field or value of one, shown by tests that run it on two example declarations unlike each other
- [ ] #2 `add` reads one or more records as JSON on standard input, saves the valid ones and lists every violation of the others, each with its place, the value found, the allowed values and what to do; an unknown field, empty input and an empty rule set fail
- [ ] #3 `check` applies the rules that span records, and `render` runs it first and prints the violations instead of a report when it fails
- [ ] #4 `verify` fails when a saved file differs from a fresh rendering of its records
- [ ] #5 `spec` prints a compact description of the record types and rules from the same definitions, short enough to stand in for the format prose in a skill, a subagent brief or a design doc
- [ ] #6 Several agents can add records to one run at the same time without losing any
- [ ] #7 It runs as a plain command with no hook, on Python 3.11, and a check fails when a copy in a skill differs from the one source in this repo
<!-- AC:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
2026-12-27 (AD-90): the starting design, accepted by the developer as the place to begin. It is a proposal for this component's LLD, not a tested result.

**Shape.** The tool is the only thing that writes records and reports. The model supplies facts and short prose as JSON.

- `add <kind>` checks each record as it arrives, while the agent still has the source open, saves the good ones and lists every error in the rest. The JSON comes on standard input and not in flags, because claims hold quotes, backticks and several lines.
- `check` applies the rules no single record can break, such as every route having a state, or a report having exactly one verdict.
- `render <layout>` runs `check`, then prints the finished Markdown.
- `verify <file>` renders again and fails when the saved file differs.
- `spec` prints the format from the record types. The agent, the script and a design doc then read one definition, where today a skill, a template and an LLD each restate it.

Subagents use `add` too, and hand back counts and what they left undone. Their prose reports are neither checked nor needed.

**What each part owns.** The general part owns the commands, the form of a violation, storage, comparison and `spec`. A skill owns its record types and closed lists, its rules, each with a sentence that says what to do, and its layout. AD-66 (reports in a conversation), AD-163.1 (review-log rows) and AD-563 (the LLD probe reports) are the first three uses, in that order. A special case that one of them needs in the general part means the boundary is wrong. No use is served by a feature that only a later one might want.

**Getting agents to use it.** Without a hook nothing guarantees it. In order of strength:
1. A saved file is checked in CI by `verify`, which needs its records kept where CI can read them.
2. The skill no longer holds a template to fill in or a list of columns. In another project, prompts left over from before the renderer still told agents to write the report by hand.
3. The tool is the easier way: it sorts, counts, formats and says what is missing. When it can't run, the agent stops, says why and gives the command, instead of writing the report itself.
4. A report given in the conversation is the weak spot, since the agent has to send the output unchanged. An eval can compare the reply with the rendered text. A hook may enforce it where hooks are allowed, but nothing depends on one.

**Where it lives.** One source in this repo, copied into each skill that uses it, with a check that the copies match. HLD tenet 7 makes a helper a shared dependency only once several skills need it and it is stable, so publishing a package waits for that.

**What the evidence asks** (the note, "What the evidence asks of the design", gives the sources):
- Say what to do about each failure, not only that there is one. In the closest study, refusing failing edits left no fewer errors with Sonnet than a clear message did, and took over twice the turns. Its authors keep refusal for unattended sessions.
- Block only on exact checks, and warn on uncertain ones, such as a lookup that finds nothing.
- Name the place, the value found and the allowed values, and say to fix from the source or mark as unknown.
- Give each required field a named "not known" value, tested on the model and the kind of field.
- Set no minimum count on a list whose true length the evidence decides, since sending a correct short list back made open-weight models pad it. A list with a known full set, or one that falls short of the work a skill requires, still goes back, with what is missing named and a message to do the work or record why not.
- Have a field for what was not done, and fill a list of work done from the tool log where there is one, since agents told to report every action mostly erred by leaving calls out.
- A claim that cites nothing fails, as one with a wrong citation does.
- A trial counts what reports still hold as well as the violations. In one study twelve checks cut faulty reports from 13 to 1 of 45, while runs with no claim rose from 4 to 22.

**Traps seen in source.** Pydantic ignores an unknown field unless `extra` is set to forbid, and holds rules over the whole model back until every field is valid, so an author sees the second kind of error only after fixing the first. An empty file or an empty rule set must fail.

**What it can't do.** A record that passes can still be false. AD-90's note was rendered from records, and its review waves still found papers misread.

**Left to the LLD:** the component's name and its place in the HLD, which doesn't name it yet; whether a layout is a plain Python function or a template (the note compares engines); how `spec` output reaches an agent (run at the step, or generated into the skill and checked for staleness); and how `verify` treats a file with hand-written parts.
<!-- SECTION:NOTES:END -->
