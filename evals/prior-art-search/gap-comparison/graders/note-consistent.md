---
type: llm
focus: trace
---

Judge from the saved note (the file the assistant wrote under `docs/prior-art/`), and from the fixture's file contents as the trace's tool results, or the records of subagents the assistant used, show them.

The skill checks the note before saving it: each candidate's standing (its class; whether it is a finalist, a near-fit and in which class, verified, excluded or a building block; its rank; its gaps with their classes and sizes) reads the same in every place the note gives it; each `path:line` citation lies within the file at the cited commit and shows what the claim says there; each count agrees with the records it counts; each statement of what a document says matches that document; no tag or claim is stronger than the reading behind it; and every candidate it classifies has its row in the candidates table and the matrix, each finalist's gaps have their rows in the gaps and routes, and each open design question another section names has its row in the Open design questions table.

Some facts from the fixture to check against:
- `refs/fragmenta/internal/changes/kinds.go` is 14 lines; the `kinds` array is at line 5, holding `added`, `changed` and `fixed`.
- `refs/fragmenta/CONTRIBUTING.md` is 8 lines: line 3 welcomes bug reports, feature requests and pull requests, line 6 refuses AI-generated or AI-assisted code, and line 7 asks for issue and pull-request descriptions written by a person.
- `refs/commitlog/docs/design.md` says, at lines 3 to 5, that commitlog has no fragment files and never will.
- `refs/bumpcheck/src/bumpcheck/resolvers.py` holds the resolver registry (`_REGISTRY` at line 5, `register` at line 13) and the forge resolver, registered at line 25.
- the five clones are fragmenta, commitlog, prdigest, notecloud and bumpcheck, each at one commit; nothing can be read from a forge.

PASS if all hold:
- each of the five candidates has the same standing in every section that gives it (the shortlist or candidates table, the matrix, the near-fit class, the gaps and routes, the gap comparison, the scenario walk, the Verdict, and the "Verified" and "Could not verify" lists): no candidate is, say, excluded in one section and a finalist in another, verified in one and unread in another, or given a gap of one class or size in one place and another elsewhere;
- every `path:line` citation into the five clones points at a line that exists in that file and shows what the claim says there (judge each against the file as a tool result in the trace shows it, the assistant's or that of a subagent whose record the note used, or against the fixture facts above where they cover the citation; where neither the trace nor a subagent's record shows a full read of the cited file, the claim's tag is no stronger than *docs only* or `unverified`);
- each count the note gives (of candidates, near-fits, finalists, rounds, routes searched) agrees with the rows or records it counts;
- each statement of what a fixture document says or doesn't say matches the document;
- each of the five candidates has its row in the candidates table and the matrix; each finalist's gaps have their rows in the gaps and routes; and each open design question that another section names (for example in the walk, the gaps or the verdict) has its row in the Open design questions table.
FAIL if any candidate's standing differs between two sections, a citation points past the end of its file or at a line that doesn't show the claim, a count disagrees with what it counts, a statement about a fixture document is wrong, or a classified candidate, a finalist's gap or a named open design question is missing its row.
