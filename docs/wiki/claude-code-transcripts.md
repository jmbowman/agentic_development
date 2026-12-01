# Claude Code transcripts

How to read Claude Code's session transcripts when probing its behaviour, as the tool-feedback entries in [claude-code.md](../tool-feedback/claude-code.md) do. Tried on Linux with Claude Code 2.1.332 and 2.1.333 (2026-11-30). Field names are internal and change between releases, so check them against a current transcript before relying on them.

## Where they are

- A session's main transcript is `~/.claude/projects/<project folder>/<session ID>.jsonl`. The project folder is the session's working directory with each `/` replaced by `-`, so its name starts with `-`.
- Each subagent's transcript is `<session ID>/subagents/agent-<agent ID>.jsonl`, next to an `agent-<agent ID>.meta.json` that gives its type, description and whether it ran in the background.
- The [subagent notes hooks](../../skills/session-wrap-up/references/subagent-notes-hooks.md) save their notes files in `<session ID>/subagent-notes/`.

## Telling entries apart

Each line is one JSON entry. In a subagent's transcript:
- **The brief** is the first `user` entry that isn't `isMeta`.
- **A `SendMessage` resume** is a `user` entry with `isMeta: true` and `origin.kind: "coordinator"`, whose content starts "The coordinator sent a message while you were working:".
- **A message Claude Code itself adds**, such as the hand-back reminder `[handback-send-enforce] …`, is a `user` entry with `isMeta: true` and `rowSource: "harness"`. A hook's output appears as an `attachment` entry instead.
- **A hand-back** is an `assistant` entry with a `tool_use` named `SubagentHandback`, followed by its result, "Report delivered to your caller."

## Searching them

- Pass paths as `./<folder>` or after `--`: the `grep` in Claude Code's shell is a function that runs its bundled ugrep, which reads a path starting with `-` as an option.
- A string search for a message also matches review briefs and reports that quote it. To count real occurrences, select entries by their fields, for example `isMeta` user entries whose content starts with the message.
- Compute gaps between entries by parsing the ISO `timestamp` values in Python. Piping them through `date -d` garbles the milliseconds.

## Reading the CLI's code

The CLI is a single binary under `~/.local/share/claude/versions/<version>`. A regex search with wide context, such as `grep -a -o '.{300}text.{400}'`, takes minutes on it. Find the byte offsets with `grep -a -F -b -o '<text>'`, then print the surrounding bytes with `dd if=<binary> bs=1 skip=<offset - 1500> count=3000`. A string can appear in a bytecode chunk, which shows only its literals, and in a plain JavaScript chunk, where the code that uses it is readable.
