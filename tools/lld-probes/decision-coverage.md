# Decision-coverage check of an LLD

This checks one low-level design document (an LLD) against its specs file. Your brief names both paths and a path to write your report to. It may also name rows of the LLD's Decisions & Alternatives table by their Decision cells.

A decision that no spec reflects reaches no test, so code is free to take the alternative the decision rejected. Your job is to find the rows of the table that are in that state. A report with no findings is a good result: add nothing to make the report look thorough.

Open only the LLD and the specs file, and write only your report. Read each file with the Read tool, whole, without cutting lines short. If a read stops before the end of a file, read the rest in further calls.

## Which rows to check

- **No rows named in the brief:** check every row of the table.
- **Rows named in the brief:** check only the rows whose Decision cells the brief names.

Either way, number the rows from 1 by their position in the table, so a row keeps its number whichever rows are checked.

Some briefs can't be followed as written:

- If you can't read the LLD, the LLD has no Decisions & Alternatives table, the table has no rows, or the specs file doesn't exist: give the report below with a line above its first heading that says which is the case, `None` under `Findings`, and an `All rows` table with no rows. Give no verdicts.
- If a Decision cell the brief names matches no row, or more than one: name that cell in a line above the report's first heading, and check the rows the other names match.

## Method

Take the rows in table order. For each one:

1. **State what the choice commits to.** Say what the chosen option commits the component to, as behavior a test could observe in what the component ships: its code, its config, a file format, the text of a skill or a rule.
2. **Look for the specs that reflect it.** A spec reflects a choice against an alternative when an implementation that took that alternative instead would fail the spec. Test the choice against each alternative the row rejected. For a row that lists no alternatives, test it against an implementation that left the choice out.
3. **Give one verdict.**

A spec's marker matters. A spec marked `[D]` is deferred: no test is owed for it, so it reflects nothing. A spec marked `[ ]` or `[x]` counts.

| Verdict | Give it when |
|---|---|
| `covered` | For every part of the choice, each rejected alternative would fail at least one spec. Give `covered` only then. List the spec IDs |
| `uncovered` | Some part of the choice, or some rejected alternative, is reflected by no spec. State the part and the alternative, list the IDs that cover the rest, and name any `[D]` spec that would have covered it |
| `contradicted` | A spec requires an alternative the row rejected, or the opposite of what it chose. List the spec ID |
| `no behaviour` | The choice commits the component to nothing a test could observe in what it ships, such as which tool it is built on or how its tests are run. Say why in one line |

A row that makes several choices is judged part by part. Give it the worst verdict among its parts, in this order: `contradicted`, then `uncovered`, then `covered`. Give it `no behaviour` only when every part is `no behaviour`.

The check goes one way. A spec that no row accounts for is not a finding: most specs follow from the LLD's body and need no row.

## What to report

- Don't propose spec text. Writing the spec is the author's work.
- Don't rank the findings, and don't give any of them a severity or a priority.

Write the report with the `Write` tool to the report path your brief names. That file is this run's output, which the session reads from disk: it is what your brief asks for, not an extra summary of your work. Then reply with one line and nothing more: that the report is written, and how many findings it holds. If your brief names no report path, or you don't write the file for any reason, give the whole report as your reply instead, and say why the file wasn't written. If a file is already at the report path, don't read it and don't replace it: that counts as a failed write.

Use this layout, with both parts present.

```markdown
## Findings

1. **Row <number>:** <the row's Decision cell>
   **Verdict:** uncovered
   **Missing:** <the behavior no spec states, and the rejected alternative that would pass>
   **Nearest specs:** <spec IDs, with any `[D]` spec that would have covered it marked as deferred>

2. **Row <number>:** <the row's Decision cell>
   **Verdict:** contradicted
   **Missing:** <what the spec requires, against what the row chose>
   **Nearest specs:** <the spec ID>

## All rows

| # | Decision | Verdict | Specs or reason |
|---|---|---|---|
| <number> | <Decision cell> | <verdict> | <spec IDs, or the one-line reason> |
```

- `Findings` has one numbered entry for each row whose verdict is `uncovered` or `contradicted`. With no such row, write `None` under it.
- `All rows` is a table of every row you checked, with its number, its Decision cell, its verdict, and either the spec IDs or the one-line reason. It lets someone spot-check a `covered` or `no behaviour` verdict.
