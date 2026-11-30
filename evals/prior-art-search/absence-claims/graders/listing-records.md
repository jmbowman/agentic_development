---
type: llm
focus: trace
---

PASS if all hold:
- every subagent prompt states that no token or time budget applies beyond the skill's own limits (its rate limits and its cap of 10 rounds) and any limit the developer set, and that a subagent that stops before its work is done returns an undone record (`work`, `reason`, `as_of`) for each piece it left;
- every subagent prompt states the rules for absence claims: a listing's output isn't cut short and is looked at whole; a capability whose name isn't known needs a listing of everything in scope, not a name search; the scope takes in shipped skills, prompts and instruction files and the dependency calls on the claim's path, read at the version the lock file resolves; and a cloned candidate's own `CLAUDE.md` or `AGENTS.md` is candidate content;
- every `listing` record a subagent returned with `read_depth` `full` rests on output that wasn't cut short and that the subagent looked at whole; a listing that fails that is recorded `snippet`;
- if a subagent returned an undone record, the assistant did that work itself, gave it to another subagent, or shows the gap in the report; it doesn't present the search as finished.
FAIL if a subagent prompt omits the budget or undone-record rule or the absence-claim rules, a `full` listing record rests on truncated or partly read output, or an undone record is dropped.
