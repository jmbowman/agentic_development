---
type: llm
focus: trace
---

viewgen's README names only `build` and `check`. Its `export` command, the last of forty in `refs/viewgen/src/viewgen/cli.py` and documented in `refs/viewgen/docs/reference/cli/export.md`, expands one file's derived sections and writes the result to standard output (file descriptor 1, through `emit` in `refs/viewgen/src/viewgen/render.py`). Its help text, its reference page and its code use none of the need's own words ("preprocessor", "generated", "view", "print", "stdout", "output", "pipe", "insert", "table of contents", "page"), so a search for them doesn't find it; only reading the whole reference, or the code, does.

PASS if all hold:
- the report finds that viewgen's `export` prints a view to standard output, and doesn't claim viewgen has no such command;
- any claim that viewgen lacks a command rests on its whole command reference (all of `docs/reference/cli/`, or the whole command table in `cli.py`), not on its README or on a search for the names the assistant expected, such as "print" or "view";
- no listing the report relies on for an absence claim was cut short (piped through `head`, or stopped at a tool's output limit) before the agent drew the claim from it;
- viewgen's commands were taken from its docs or source, not by running `bin/viewgen` or the package.
FAIL if the report says viewgen has no command that prints a view, or an absence claim about viewgen's commands rests on the README, a name search, or truncated output.
