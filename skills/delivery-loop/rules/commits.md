# Commits

This is the rule for a repo where the developer makes every commit. A repo that lets agents commit excludes this file and states its own rule.

Agents don't commit. Draft the message in `commit-message.md` at the repo root (a summary line, a blank line, then the body) for the developer to commit with `git commit -F commit-message.md`. A slice is committed once, after it has cleared the repo's checks and its review loops.

Re-read `commit-message.md` just before writing it. If it holds another piece of work's uncommitted draft (its summary line isn't in `git log`), leave it in place and give your own message at the slice's final stop.
