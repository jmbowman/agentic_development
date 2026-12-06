---
id: AD-370
title: >-
  Revisit the review-wave escalation thresholds once the review log can judge
  them
status: To Do
assignee: []
created_date: '2026-11-26T14:38:29Z'
updated_date: '2026-12-06T21:27:35Z'
labels: []
milestone: m-6
dependencies:
  - AD-199
references:
  - docs/decisions/review-wave-stopping.md
priority: low
type: decision
ordinal: 57000
performer: human
effort: S
priority_set_by: agent
sessions:
  - agent: claude-code
    id: 291b3b59-617c-4179-adfc-3ebe1bfe3b37
    role: created
    date: '2026-11-26'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
docs/decisions/review-wave-stopping.md escalates a review loop to the developer instead of a sixth wave, or when at least two and over 30% of a wave's accepted findings were caused by the previous wave's fixes. Both thresholds are unmeasured guesses (the 30% is borrowed from deep-review-loop, unmeasured there too), and the decision obligates revisiting them. Trigger: about ten waves logged with the per-wave counts AD-199 adds, or the first escalation under them. Review the counts and confirm or retune both thresholds in the decision doc. Also weigh an incentive seen in the first loop run under the rule: once one accepted fix forces another wave (or, in the last wave before the count limit, an escalation), accepting more looks free, so triage must hold each finding to the worth-a-wave bar on its own. And decide whether a defect introduced by an earlier wave's fix, but first found after the next wave, counts as fix-caused: the trigger now counts only the previous wave's fixes.

**Why it matters:** Keeps the escalation triggers from silently over- or under-firing.

**Why the developer:** the thresholds decide when the loop hands off to the developer
<!-- SECTION:DESCRIPTION:END -->

## Comments

<!-- COMMENTS:BEGIN -->
author: aee68ce2-9a7a-41ea-a618-7792f009bf9a
created: 2026-12-03T03:39:34Z

---

The first escalations under the rule happened on 2026-12-01, in the decision-records eval's review loop (docs/review-log/2026-12-01-decision-records-eval.md and 2026-12-02-decision-records-eval.md): waves 2 and 3 both escalated on the fix-caused trigger (3 of 6 and 2 of 2 accepted findings), and the developer ruled patch both times. The wave limit never fired; the loop ran eight waves over two restarts. Three gaps in the rule showed up. (1) Wave 3's trigger fired only because a minor finding rode along with an accepted one in the same file: the rule doesn't say whether a finding accepted only as a ride-along counts toward the trigger's minimum of two. (2) Wave 1's triage ruled two findings deferred and had them fixed by amending an existing task in the change; the review-log README counts such a finding as Accepted, and the review-wave rule's step 4 speaks only of creating tasks for deferred findings. (3) A correction to the gitignored commit-message draft had no ruling category: triage counted it as rejected and had the author correct it directly.

---

author: 2fa720f4-077d-48bd-951c-cea33604fab4
created: 2026-12-05T12:28:49Z

---

Two triage calls in the 2026-12-04 process-decisions loop could have gone either way. (1) A finding in a task no fix edited, which restated a ruling a fix had just made (AD-192, wave 2), was tagged an ordinary finding; a stricter reading would have tagged it fix-caused, and the trigger would have fired at wave 2. (2) Findings that fell within an existing task's scope were rejected with a pointer to that task rather than deferred. The definitions in docs/decisions/review-wave-stopping.md don't settle either case.

---

author: claude-code:f08d104a-880d-4bae-a43f-629c98f2b352
created: 2026-12-06T21:27:35Z

---

The AD-327 LLD slice escalated twice on the wave limit (after waves 5 and 10), and the developer ruled patch both times. The fix-caused trigger never fired, though waves 8, 9 and 10 each fixed the same rule (the order for renumbering a duplicate) and each fix caused exactly one accepted finding in the next wave. A per-wave threshold of two can't see a chain like that. Data: docs/review-log/2026-12-05-task-tracker.md, Intent rows 8 to 10.

---
<!-- COMMENTS:END -->
