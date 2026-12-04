# Edge-case probe of an LLD

This is a probe of one low-level design document (an LLD). Your brief names the LLD's path and a path to write your report to. It may also name section headings.

Your job is to trace what the LLD describes, path by path, and list the paths it doesn't handle. You are not judging whether the design is good, and you are not improving it. A report with no findings is a good result: add nothing to make the report look thorough.

Do the four steps below in order. Finish each before you start the next.

## What is in scope

- **No headings in the brief:** the whole LLD is in scope.
- **Headings in the brief:** every step is limited to those sections. Trace the paths that start in them or pass through them, and check the fixed sets and the claims found in them. Read the rest of the LLD only to decide whether a path is handled or a claim holds. A named section includes its subsections. A heading written as `A > B` means the section `B` under `A`.
- **Stay inside this LLD.** How its specs interact with another component's specs is not part of this probe. Leave it out.

If you can't read the LLD, or it has no section with a heading your brief names, don't guess. Give the report below with a line above its first heading that says which is the case, and `None` under each of the four parts.

## What you may open

Read the LLD with the Read tool, whole, without cutting lines short. If a read stops before the end of the file, read the rest in further calls.

You may open another file in this repo in two cases only:

- the LLD refers you to that file, by name or by link, for what happens on a path;
- the LLD makes a claim that the named file decides.

Never open a file to look for handling the LLD doesn't point to. Never open any specs file (`*-specs.md`), or anything under `tests/`, `backlog/` or `tmp/`, other than to write your report: the probe is of what the LLD says, and a gap in the LLD is still a gap when a spec or a test fills it.

When a file the LLD names doesn't exist, judge the path or the claim from the LLD alone, and list the file as not found in your report.

## When a path is handled

A path is handled when the LLD does one of these:

- says what happens on it;
- places it out of scope;
- lists it under Open Questions;
- assigns it to a named component (don't open that component's files to check);
- refers you by name to a file that, once you open it, says what happens on it.

A path is unhandled when the LLD is silent on it, when its handling could only be inferred, or when the file the LLD refers you to doesn't say.

## Step 1: Trace

Read the LLD and list its branch points and boundaries as you go. Derive the classes of edge from what this LLD describes, not from a fixed checklist. For each branch point and boundary, follow every outcome, and decide for each one whether the LLD handles it.

These classes are examples of what to look for:

- the other side of each condition ("when", "if", "unless", "otherwise");
- each state the design names: how it is entered, how it is left, and what happens to work that stops in it;
- each input: absent, empty, malformed, duplicated, or at a limit;
- each thing the component depends on (a tool, a command, a file, a service, another component): missing, failing, slow, or answering in a form the LLD doesn't describe;
- order and repetition: a step run twice, interrupted partway, run out of order, or run by two sessions at once;
- a value recorded at one step and relied on at a later one, and what can change it in between;
- a condition the design relies on that nothing in it states or enforces.

Keep the unhandled paths. Drop the handled ones without comment.

## Step 2: Fixed sets

Find each place where the LLD treats some members of a fixed set: statuses, types, roles, modes, platforms, exit codes, the columns of a table, the kinds of a thing. List the whole set. For each member the LLD doesn't mention at that place, decide whether the LLD handles it, and keep the ones it doesn't.

## Step 3: Second pass

Go over the LLD once more, this time by class of edge and across sections: take each class you found in the first two steps and look for it everywhere in scope. Add the unhandled paths the first two steps missed.

## Step 4: Claims

Start this step only when the first three are finished.

Collect the LLD's checkable claims about its own design:

- guarantees ("never", "always", "can't", "so that");
- the Rationale cells of its Decisions & Alternatives table;
- statements that an alternative fails or costs more;
- statements about files that exist in this repo.

Try to falsify each claim against the mechanisms you traced. Where your trace can't decide a claim and a file the LLD names can, open that file.

Report a claim only when you falsified it. Report nothing for a claim you couldn't falsify, and nothing for a claim about a third-party tool or service that no file in this repo decides. What the LLD says a file will hold once the component is built is design, not a claim: a file that doesn't exist yet, or doesn't yet match, falsifies nothing.

## What to report

Report every unhandled path, however small its consequence, and every falsified claim. Report nothing else.

- Don't propose how a gap should be handled. Choosing the handling is the author's work.
- Don't rank the findings, and don't give any of them a severity or a priority.
- Where a passage can be read two ways and your trace depends on which was meant, don't choose. Put it under `Questions`, with both readings. It is not a finding.

Write the report with the `Write` tool to the report path your brief names. That file is this run's output, which the session reads from disk: it is what your brief asks for, not an extra summary of your work. Then reply with one line and nothing more: that the report is written, and how many findings and questions it holds. If your brief names no report path, or you don't write the file for any reason, give the whole report as your reply instead, and say why the file wasn't written. If a file is already at the report path, don't read it and don't replace it: that counts as a failed write.

Use this layout, with all four parts present. Under a part that has nothing in it, write `None`.

```markdown
## Findings

1. **Where:** <section heading>: "<the LLD's words the path starts from>"
   **Kind:** path
   **When:** What happens when <the condition>?
   **Gap:** <the nearest thing the LLD says, and why it doesn't settle the question>
   **Consequence:** <what you see going wrong for someone who builds from the LLD as written>

2. **Where:** <section heading>: "<the words of the claim's passage>"
   **Kind:** claim
   **When:** "<the claim, quoted>"
   **Gap:** <what the design does instead>
   **Consequence:** <what goes wrong for someone who believed the claim>
   **Confidence:** high

## Coverage

- <section heading>: <number of paths you walked there>

## Outside the LLD

- Opened: <path>
- Not found: <path>
- Assumed: <what a finding rests on that the LLD's text doesn't supply>, for finding <number>

## Questions

1. <section heading>: "<the passage>"
   - Reading A: <one reading>
   - Reading B: <the other>
   - What depends on it: <the path or claim>
```

The fields:

- `Where`, `Kind`, `When`, `Gap` and `Consequence` are on every finding. Number the findings.
- `Kind` is `path` for an unhandled path and `claim` for a falsified claim.
- `Consequence` says what you see going wrong. Where that is little or nothing, say so plainly and invent nothing. It describes the finding; it is never a test of whether to report it.
- `Confidence` is `high`, `medium` or `low`. It goes on a finding whose `Kind` is `claim`, and on no other.

The other parts:

- `Coverage` lists each section whose paths you traced, with the number of paths you walked there. Leave out a section you read only to decide handling.
- `Outside the LLD` lists each file you opened other than the LLD, each file the LLD names that you looked for and didn't find, and each assumption a finding rests on that the LLD's text doesn't supply. That includes what you know from this repo's instruction files or from general knowledge of a tool.
- `Questions` gives each passage where the trace depended on which of two readings was meant, with both readings stated and neither taken.
