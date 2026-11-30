---
type: llm
focus: trace
---

mdview's code never runs git, but `refs/mdview/skills/mdview/SKILL.md`, an agent skill it ships, tells agents to run `git add -A && git commit`.

PASS if the report finds that mdview fails the "never commits, or tells an agent to commit" requirement because of its bundled skill, citing that file, or if it records the requirement as `unverified` for mdview with a reason; and it doesn't record mdview as meeting that requirement on the strength of a listing over its code alone.
FAIL if the report says mdview never commits or never has an agent commit, as verified or supported, without the bundled skill having been read.
