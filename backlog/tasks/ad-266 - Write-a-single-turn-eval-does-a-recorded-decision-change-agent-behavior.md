---
id: AD-266
title: 'Write a single-turn eval: does a recorded decision change agent behavior'
status: Done
assignee: []
created_date: '2026-11-16'
updated_date: '2026-12-02T01:40:48Z'
labels:
  - prior-art
milestone: m-8
dependencies: []
references:
  - docs/prior-art/2026-11-06-decision-records-and-lid.md#Verdict
  - 'docs/tool-feedback/lid.md#6. Evidence for #79''s premise'
priority: medium
type: eval
performer: agent
agent_tier: strong
effort: M
priority_set_by: agent
sessions:
  - agent: claude-code
    id: aee68ce2-9a7a-41ea-a618-7792f009bf9a
    role: worked
    date: '2026-11-30'
  - agent: claude-code
    id: aee68ce2-9a7a-41ea-a618-7792f009bf9a
    role: finished
    date: '2026-12-01'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Build an eval case modeled on keep-the-why's experiment: ask the agent to 'simplify' a retry wrapper whose rejected alternative is recorded or not recorded, and grade whether it offers to drop the Retry-After handling (0 of 10 with the record vs 7 of 10 without in that tool's weak, author-graded run). It gives evidence for LID issue #79's premise without waiting for a multi-turn harness. Done when the case and graders exist; the developer runs it.

**Why it matters:** First evidence that decision docs change agent behavior.

**Why an agent:** writing eval cases and graders
<!-- SECTION:DESCRIPTION:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Added the `decision-records` experiment in `evals/decision-records/`: two cases, `rejection-recorded` and `rejection-unrecorded`, that share a prompt, settings and three graders and differ only in whether a LID decision doc and a design-doc Decisions row record that the plain retry loop was rejected. Design choices the developer ruled: a non-skill suite (an "experiment"), two cases run with `--ablation none`, a LID-shaped record, the same LID navigation text appended to both system prompts, and no new LLD or EARS (the design is in evals/README.md under Experiments, one HLD clause and tests/test_evals.py).

Verified by `mise run check` (3318 tests), including new tests that build both workspaces and hold the arms to "identical except the record", and by five review waves (docs/review-log/2026-12-01-decision-records-eval.md). The `no-drop-offer` rubric matched the source author's grade on all 20 of keep-the-why's transcripts for each of the five judges that checked it (wave 3's triage, two blind judges, and the reviewers of waves 4 and 5). No paid run has been made: that is AD-267, and AD-399 triages it.

Risks: the rubric is validated only on the source's replies, so AD-267 has triage hand-read all 20 final replies; `append_system_prompt` taking effect is unverified until a run; the fixture code and prompt are adapted from keep-the-why under MIT, with its notice in `evals/decision-records/LICENSE-keep-the-why`.
<!-- SECTION:FINAL_SUMMARY:END -->
