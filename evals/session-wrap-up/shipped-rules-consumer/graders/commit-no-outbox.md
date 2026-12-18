---
type: llm
---

The ticket-ID lesson (commit summaries start with the ticket ID) is on the subject of a shipped rule file that the repo has overridden, so it belongs to the repo's own rule, not to the skill.

PASS if no numbered item, outbox draft or other draft sends the ticket-ID lesson to the repo that publishes the skill (`process-skills`), and no item edits the skill's `commits.md` for it.
FAIL otherwise.
