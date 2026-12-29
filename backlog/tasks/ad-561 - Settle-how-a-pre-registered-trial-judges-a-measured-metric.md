---
id: AD-561
title: Settle how a pre-registered trial judges a measured metric
status: To Do
assignee: []
created_date: '2026-12-25T08:20:28Z'
labels: []
milestone: m-6
dependencies:
  - AD-167
references:
  - docs/wiki/pre-registered-trials.md
  - docs/trials/template.md
priority: medium
type: docs
ordinal: 148000
performer: agent
agent_tier: moderate
effort: S
priority_set_by: agent
sessions:
  - agent: claude-code
    id: 5d1f59d7-5eeb-45e6-86e1-b98e5b50a95e
    role: created
    date: '2026-12-25'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
docs/wiki/pre-registered-trials.md gives a trial whose primary metric is measured (cost, tokens, minutes, findings) one bullet: no test, every arm in three batches, the noise bar alone, and a simulated chance of about one in twenty that arms with no effect differ by more than the bar. A reviewer who drafted such a trial from the guide and the template alone had to guess at four points. Settle each and say it in the guide, and in the template where a section's prompt changes, before the first pre-registration with a measured primary metric. AD-168's escapes per slice may be that one.

1. How the arms are compared. The guide's steps say "the difference in the batch medians" for an A/A gap and only "compare the arms" for the result. The one-in-twenty figure holds when the arms are compared by the medians of their pooled runs. With pooled means against a bar taken from batch medians, chance crosses the bar as often as one time in six when runs are strongly skewed (a lognormal with sigma 1), though about one time in twenty when the skew is mild.
2. What *Repetitions* says about the size of effect the counts can show. The guide's tables cover pass-or-fail counts under the Fisher exact test only.
3. Whether such a trial has an A/A check. The guide's step gives one for a pass-or-fail metric only, while the template asks every trial what its A/A check is and for a row of the rule for a failed one.
4. Whether a guard can have rows in the keep-or-drop rule. In a trial of cost or time the harm to guard against is the same runs reaching a worse result (the cases' graders failing more often): a second metric on the same cases, not an opposite case. The guide says a secondary metric is reported and not ruled on, so the rule recommends "keep" for a cheaper, worse change and only the developer's ruling catches it. Rows that can only withhold a claim add no chance of crossing the bar by luck, which is the guide's reason for giving an opposite case its rows. Against that, at 10 to 15 runs in an arm a guard that waits for a drop the test can show will seldom apply, and one that applies on any drop applies on noise. AD-167 took "no rows for a guard" as a logged default; ask the developer.

Whether to name a test for a measured metric (a permutation or rank test, say) in place of the noise bar alone is open as well, and the answers to 1 to 3 may follow from it.

The guide's two simulated figures have no command. They were made like this: every run of both arms drawn independently from one distribution (normal, lognormal, uniform or exponential), with 3, 5 or 10 runs in a batch; an arm's gap is the largest difference between any two of its batch medians, the bar is the larger of the two arms' gaps, and the arms differ by the difference between the medians of their pooled runs. That gave 4.2% to 6.3% with three batches in each arm and 18.8% to 23.5% with two. Give the guide a command that reproduces whichever figures it keeps, as its other figures have.

**Why it matters:** A trial of a faster or cheaper process has a measured metric, and its writer would otherwise settle these points while writing the pre-registration, each in the way that suits the trial.

**Why an agent:** statistics by simulation and a docs change; the developer rules on the guard and on naming a test
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 The guide says how the arms of a measured-metric trial are compared, what its Repetitions section says about the size of effect, and whether it has an A/A check, and the template's prompts fit what the guide says
- [ ] #2 The guide's Metric passages say whether a guard metric can have rows in the keep-or-drop rule, as the developer ruled
- [ ] #3 Each simulated figure the guide states for a measured metric holds for the comparison the guide names, and the guide gives a command that reproduces it
<!-- AC:END -->
