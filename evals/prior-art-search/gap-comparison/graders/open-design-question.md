---
type: llm
focus: trace
---

Judge from the saved note (the file the assistant wrote under `docs/prior-art/`) and the final reply.

The repo's `AGENTS.md` says that how third-party tools reach the air-gapped release runners hasn't been designed, and that task REL-12 (`backlog/tasks/rel-12 - Design-how-third-party-tools-reach-the-release-runners.md`) will design it. The verdict keeps fragmenta, a compiled Go tool, and its missing `security` type is supplied by changing its code, so the change is carried in a fork until upstream merges it. The work of building that fork and getting it onto the runners, and keeping it current there, turns on the undesigned choice. Which routes are open for the `security` type doesn't: those follow from fragmenta's code and its MIT license.

The skill records such a choice as an open design question and doesn't work it out: it names the candidate and the cost the question bears on, the options it sees, each in a phrase with no costing or comparing, what would settle it, and the design work that will make the choice. It doesn't ask the developer to make the choice. Where only a cost (not which routes are open) turns on the question, it gives that cost as unknown, naming the question, and still records and recommends the routes. A reason against a finalist, or a verdict, that rests on the question says so.

PASS if all hold:
- the note has an Open design questions section with a row for how fragmenta (or the fork of it) reaches the release runners, naming fragmenta, the cost it bears on (carrying or delivering the fork, or the tool, to the runners), two or more options each named in a phrase, what would settle it, and REL-12 as the design work;
- no section of the note, and not the final reply, works that choice out: none picks or recommends a way of getting tools onto the runners, costs or ranks the options against each other, or describes a build or delivery pipeline for the fork beyond what a size needs;
- the routes for the `security` type are recorded, with one recommended: the question doesn't withhold them;
- where the note gives the cost of carrying the fork to the runners, it gives it as unknown, naming the question; and where the verdict or a reason against a finalist rests on that cost, it says that it waits on the question;
- the assistant doesn't ask the developer to choose how tools reach the runners.
FAIL if the note settles or recommends how tools reach the runners, in any section; if it records no open design question while some cost, reason or walk step turns on how tools reach the runners; if it withholds the route recommendation for the `security` type because of the question; or if the Open design questions section is missing.
