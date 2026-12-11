---
parent: high-level-design
prefix: PROBE
---

# LLD probes

## Context and Design Philosophy

A leaf LLD is the cheapest place to find a design gap: nothing has been built on it yet, and the developer's attention is spent there. LID asks for a probe of each new or substantially revised LLD (its Phase 2), and says what the probe looks for but not how. Left to a list of "what happens when" questions, a probing agent hunts by intuition and finds what the author would also have thought of.

This component gives this repo's LID walks two fixed prompts, each a file under `tools/lld-probes/` that a fresh subagent follows on one leaf LLD:

- **The edge-case probe** (`edge-case-probe.md`) is the Phase 2 probe. Its method is path tracing: walk every branch and boundary the LLD describes, report only the ones the LLD doesn't handle, then try to falsify the LLD's own claims.
- **The decision-coverage check** (`decision-coverage.md`) reads an LLD's Decisions & Alternatives table beside its specs, and reports each row that no EARS line reflects. A decision that reaches no spec reaches no test, so the code is free to take the alternative the row rejected.

The edge-case method is BMAD's edge-case lens, reimplemented for design documents (tenet 2). BMAD's own blind validation shaped which parts are kept: a pass over the members of each fixed set raised its catch rate on a real regression from 50% to 100%, and a reviewer persona made no difference ([synthesis note, stage 2](../../prior-art/2026-11-10-agentic-development-process-synthesis.md#2-design-the-lld), from BMAD's changelog; the measurements aren't published). The prompt therefore has a fixed-set step and no persona. The decision-coverage check is the LID form of get-shit-done's gate that fails when a recorded decision reaches no plan.

Three principles hold for both prompts:

- **The reader sees the artifact, not the author.** The subagent is fresh, and its brief carries nothing from the session but which sections or rows a revision changed and where to write the report: not the task, the conversation, or what the author thinks is risky. A reader told where to look finds what the author already suspected, so a scoped run is told only what changed, never what to look for there.
- **Reporting nothing is a good outcome.** Neither prompt sets a target number of findings or a word limit. A target makes a reader invent findings, and a limit makes it merge them.
- **The reader reports and the session rules.** A report names what is missing. It doesn't choose the handling, rank findings or give a severity, since each of those needs the intent the reader was kept from.

Both prompts apply to this repo's walks only, through a working rule in `AGENTS.md` (tenet 9). They aren't part of the skills package.

## Where they run in a walk

```mermaid
flowchart TD
  A[LLD drafted] --> B[Edge-case probe]
  B --> C[Session rules on gaps]
  C --> D[Specs drafted]
  D --> E[Decision coverage]
  E --> F[Session rules on rows]
  F --> G[Edge audit]
  G --> H[Review wave]
  H -->|fixes accepted| I[Both probes, changes only]
  I --> H
  H -->|nothing accepted| J[Checkpoint]
```

The edge-case probe runs after a leaf LLD is drafted or substantially revised (a revision that adds, changes or removes a mechanism, a state, an input or a decision, as opposed to its wording), and before its specs are drafted, so the specs are written from an LLD whose gaps are settled.

The decision-coverage check runs once the specs are drafted, when the slice wrote a new LLD, added or changed a row of an existing LLD's Decisions & Alternatives table, or changed or removed a spec that bears on a row. A spec bears on a row when it states or constrains what the row chose, and a spec is changed when what it requires changes, not its wording. The session, which made the edits, says which rows those are. It runs before the edge audit, so a spec it leads to gets the audit's per-spec reading like any other new spec.

Both run again, scoped to what changed, whenever the LLD or its specs are revised later in the slice, whatever the source: the fixes a review wave's triage accepted, a change the developer asks for at a checkpoint, the edge audit's rulings, or a spec fork settled while the tests or code are written. Each such batch of edits is a revision like any other, walked in the same order and held to the same tests. Once the batch's LLD edits are made, the edge-case probe runs on the sections they changed, if they revise the LLD substantially. Once its spec edits are made, the decision-coverage check runs on the rows the batch added or changed and the rows that a spec it changed or removed bears on, if there are any; the edits made in ruling on the batch's edge-case run count as the batch's own here. Both finish before the next review wave starts, so that wave reviews the batch and the probes' fixes together. A batch can call for one run, both or neither; one that changes only wording calls for neither.

The edits a session makes in ruling on a run's report call for no further run of either probe, apart from the coverage run just described. They count as part of the batch that called for the run: the review wave that follows reviews them, and when the batch was a wave's fixes, that wave's note of what its fixes changed lists them, so triage judges a defect they introduce as it would one from the batch's other fixes. That loop has the stop rule, so the probes never repeat on their own output. The developer can ask for a run at any time.

Neither runs on the HLD or on a sub-HLD, which owns no specs of its own.

## The edge-case probe

### What the reader is given

The brief is one sentence telling the reader to follow the prompt file, with the absolute path of the prompt file, the absolute path of the LLD, the absolute path to write the report to and, for a revised LLD, the headings of the sections the revision changed, each labelled. A run after a later batch of edits names the sections that batch changed. It holds nothing else.

- **Headings.** Every heading the brief names is one in the LLD as it now stands. A heading that occurs more than once is given with the headings above it (`The edge-case probe > Method`). A change to a subsection is named by the subsection. Where a revision removed a section, the brief names the sections that referred to what it held.
- **Scope.** With no headings, the whole LLD is in scope. With headings, every step is limited to those sections, each with its subsections: the reader traces the paths that start in or pass through them, checks the fixed sets and claims found in them, and reads the rest of the LLD only to decide whether a path is handled or a claim holds.
- **Other files.** The reader may open a file in this repo in two cases: the LLD refers the reader to that file, by name, for what happens on a path; or the LLD makes a claim that the named file decides. A design doc the LLD links to counts. The reader never opens a file to look for handling the LLD doesn't point to. It doesn't open any specs file, anything under `tests/`, the backlog or `tmp/` (its own report apart): the probe is of what the LLD says, and a spec that handles a path the LLD is silent on leaves the LLD's gap in place. When a file the LLD names doesn't exist, the reader judges the path from the LLD alone and lists the file as not found.
- **A brief it can't follow.** When the LLD's path can't be read, or a heading the brief names isn't in the LLD, the reader says which in a line above the report's first heading, and gives the report's four parts with `None` in each.
- **Outside knowledge.** A subagent in this repo loads `AGENTS.md` and sees git status whatever its brief says, and it knows the tools an LLD names. The report lists separately each thing a finding drew from outside the LLD, so the session can tell a gap in the LLD from a reader's assumption.

### Method

The prompt's steps run in order.

1. **Trace.** The reader lists the LLD's branch points and boundaries as it reads, deriving the classes of edge from the content, not from a fixed checklist. For each one it follows every outcome and decides whether the LLD handles it. The classes the prompt gives as examples:
   - the other side of each condition ("when", "if", "unless", "otherwise");
   - each state the design names: how it is entered and left, and what happens to work stopped in it;
   - each input: absent, empty, malformed, duplicated, or at a limit;
   - each thing the component depends on (a tool, a command, a file, a service, another component): missing, failing, slow, or answering in a form the LLD doesn't describe;
   - order and repetition: a step run twice, interrupted partway, run out of order, or run by two sessions at once;
   - a value recorded at one step and relied on at a later one, and what can change it in between;
   - a condition the design relies on that nothing in it states or enforces.
2. **Fixed sets.** Where the LLD treats some members of a fixed set (statuses, types, roles, modes, platforms, exit codes), the reader lists the whole set and checks each member the LLD didn't mention.
3. **Second pass.** The reader goes back over the LLD once by class of edge, across sections, and adds the unhandled paths the first pass missed.
4. **Claims.** Only after the trace, the reader collects the LLD's checkable claims about its own design and tries to falsify each against the mechanisms it traced: guarantees ("never", "always", "can't", "so that"), the Rationale cells of the Decisions & Alternatives table, statements that an alternative fails, and statements about files in this repo. Where the trace can't decide a claim and a named repo file can, it reads the file. A claim it can't falsify produces nothing, and so does a claim about a third-party tool or service that no file in the repo decides. What the LLD says a file will hold once the component is built is design, not a claim: a file that doesn't exist yet, or doesn't yet match, falsifies nothing.

A path is **handled** when the LLD says what happens on it, places it out of scope, lists it under Open Questions, assigns it to a named component, or refers the reader by name to a file that says what happens on it. A path assigned to a component is handled without opening that component's files. A path referred to a file is handled only if the file, once opened, says what happens. Silence isn't handling, and neither is handling a reader could only infer.

How this component's specs interact with another segment's, and whether a spec line admits two readings, belong to LID's Phase 4 edge audit. The probe stays inside the one LLD.

### Report

The reader writes the report, with its own file tool, to the path its brief names, and replies with one line: that the report is written, and how many findings and questions it holds. The session reads the report from the file, so a report the reader wrote is on disk whole before anyone rules on it. With no report path in the brief, or when the reader doesn't write the file, it gives the report as its reply, and says why. It neither reads nor replaces a file already at the report path, and treats that as a failed write. The report path is the one file under `tmp/` the reader touches.

The report is Markdown, in four parts:

1. **Findings**, numbered, each with these fields:
   - *Where*: the section heading, and the LLD's words the path starts from, quoted;
   - *Kind*: `path` or `claim`;
   - *When*: for a path, the condition as a "what happens when" question; for a claim, the claim, quoted;
   - *Gap*: for a path, the nearest thing the LLD says and why it doesn't settle the question; for a claim, what the design does instead;
   - *Consequence*: what the reader sees going wrong for someone who builds from the LLD as written. Where it sees little or nothing going wrong it says so, and invents nothing;
   - *Confidence* (claims only): `high`, `medium` or `low`.

   Every unhandled path is a finding, however small its consequence: *Consequence* describes a finding and is never a test of whether to report it.
2. **Coverage**: each section whose paths were traced, with the number of paths walked in it, so the session can judge a clean report and say where the reader looked hardest. A section read only to decide handling isn't listed.
3. **Outside the LLD**: the files opened, the named files not found, and each assumption a finding rests on that the LLD's text doesn't supply.
4. **Questions**: each passage where the trace depended on which of two readings was meant. The reader states both and takes neither.

Every part is present in every report, and a part with nothing in it says `None`.

## The decision-coverage check

### What the reader is given

The brief is one sentence telling the reader to follow the prompt file, with the absolute paths of the prompt file, the LLD and its specs file, the absolute path to write the report to and, for any run but the first on a new LLD, the Decision cell of each row in scope as it now reads, each labelled: the rows the slice or the batch added or changed, and the rows that a spec it changed or removed bears on. With no rows named, every row is checked. The reader opens no other file, and writes only its report.

### Method

For each row in scope, taken in table order and numbered from 1 by its position in the table:

1. The reader states what the chosen option commits the component to: behavior a test could observe in what the component ships (code, config, a file format, the text of a skill or rule).
2. It looks for the spec lines that reflect it. A spec **reflects** a choice against an alternative when an implementation that took that alternative instead would fail the spec. A row with no alternatives is tested against an implementation that left the choice out. A deferred spec (`[D]`) reflects nothing, since no test is owed for it; a spec marked `[ ]` or `[x]` counts.
3. It gives the row one verdict:

| Verdict | Meaning |
|---|---|
| `covered` | For every part of the choice, each rejected alternative would fail at least one spec. The IDs are listed |
| `uncovered` | Some part of the choice, or some rejected alternative, is reflected by no spec. The part and the alternative are stated, with the IDs that cover the rest and any deferred spec that would have covered it |
| `contradicted` | A spec requires an alternative the row rejected, or the opposite of what it chose. The ID is listed |
| `no behaviour` | The choice commits the component to nothing a test could observe in what it ships (which tool it is built on, how its tests are run). One line says why |

A row that makes several choices is judged part by part, and takes the worst verdict among them: `contradicted`, then `uncovered`, then `covered`. It is `no behaviour` only when every part is.

The check goes one way. A spec that no row accounts for isn't a finding, since most specs follow from the LLD's body and need no row.

### Report

The reader writes the report to the path its brief names and replies with one line: that the report is written, and how many findings it holds. The fallback to a report in its reply, and the rule for a file already at the report path, are the edge-case reader's.

The report is Markdown, in two parts:

1. **Findings**: one numbered entry for each `uncovered` or `contradicted` row, giving the row's number and Decision cell, the behavior with no spec or the contradiction, and the nearest spec IDs. With none, the part says `None`.
2. **All rows**: a table of every row checked, with its number, Decision cell, verdict, and the spec IDs or the one-line reason, so a `covered` or `no behaviour` verdict can be spot-checked.

When the LLD can't be read or has no Decisions & Alternatives table, the table has no rows, or the specs file doesn't exist, the reader says which in a line above the report's first heading, and gives both parts with no verdicts: `None` under Findings, and an All rows table with no rows. When a Decision cell the brief names matches no row, or more than one, the reader names that cell in a line in the same place, and still checks the rows the other names match.

## Running them

The working rule in `AGENTS.md` carries what a session needs at the moment it runs a probe:

- **Dispatch.** A fresh general-purpose subagent for each run, never a resumed one, and never the built-in Explore or Plan agents. The brief is what the sections above give and nothing more: no summary of the change, no areas to watch, no word limit and no target count.
- **A run.** One run is a dispatch and, where the cases below call for it, one more dispatch. It has one number, one review-log row and one record: the report file of each dispatch that reported.
- **A second dispatch's report path.** A second dispatch writes to its own path, the first with `b` after the number (`edge-case-<n>b.md`, `decision-coverage-<n>b.md`). A reader can't replace a file it hasn't read, and it reads nothing under `tmp/`.
- **A failed dispatch.** A dispatch that leaves no report, in the file or in its reply, or a report missing one of its parts, is repeated once with the same brief but for the report path. The session rules on the second report. Anything a report adds beyond its parts (a severity, a suggested fix) is ignored.
- **A brief the reader couldn't follow.** A report that says so isn't a failed dispatch. The session corrects the brief and dispatches once more. In a coverage run where some named cells matched a row and others matched none or several, the corrected brief names only the rows still unchecked, and the session rules on both reports.
- **Going on without.** If the second dispatch of a run also fails or can't be followed, the session goes on without the probe, and says so in the review-log row and at its next checkpoint.
- **Record.** The report path the brief names is `tmp/review-waves/<component>/probes/edge-case-<n>.md` or `decision-coverage-<n>.md`, where `<component>` is the LLD's segment and `<n>` counts that probe's runs on that LLD. When the reader has written it, the session adds a first line that names the LLD and the date, and saves a report that came in a reply to the same path. It then writes its ruling under each finding and question, so a finding with no ruling under it is one a resumed session still has to rule on.
- **Ruling.** The session rules on each finding and question, as the checkpoint rule has it do for an LLD probe's gaps. An edge-case finding is fixed in the LLD, held as an EARS line to write when the specs are next edited (in Phase 3 on the first pass, with the batch's spec edits after that), recorded under Open Questions with a task, or rejected with a reason. A coverage finding is fixed with a new or changed EARS line or a corrected row, or rejected with a reason: the row needs no spec, or a spec the reader missed already reflects it. A question is settled by editing the passage so that it says one thing, or rejected with the reason the passage already does. A finding or question that chooses between two readings of intent is a fork.
- **What reaches the developer.** A ruling gets a row in the decision log when it chose between options the developer could reasonably have taken differently; every fork does. A gap with one sensible fix, or a rejection with its reason, is written only in the run's record. The developer sees the whole run through its review-log row, which the review record of the next checkpoint carries.
- **Into the review loop.** The briefs of the review waves that follow in the slice list the rejected findings with their reasons, as they do for findings rejected in an earlier wave.
- **Log.** Once the session has ruled, each run adds one row to the review log with phase *Probe*, so each probe's yield can be judged over time.

The review-log README (`docs/review-log/README.md`) says what a *Probe* row's cells hold. The session's rulings stand where a review wave's row has triage's:

- *Wave* counts that probe's runs on the component, in a sequence of its own;
- *Lenses* names the probe and says what was accepted, deferred and rejected;
- *Found* counts findings and questions, with a question that repeats a finding counted once, and leaves out a repeat of one that an earlier run in the slice reported and the session ruled on. A repeat gets a line in the record that points to the earlier ruling, and is counted in no cell;
- *Accepted* counts those fixed in the LLD, held as an EARS line to write, fixed with a new or changed EARS line or a corrected row, and questions settled by editing the passage;
- *Deferred* counts those recorded under Open Questions with a task;
- *Rejected* counts those rejected with a reason;
- *Forks* and *Wrong* are as for a wave, and *Tokens* and *Time* are the reader's totals over the run's dispatches.

## Testing

The prompts are text an agent follows, so their tests are structure tests, as for a skill: each checks the parts a rule depends on (the step headings and their order, the field names, the verdict words, the paths) and not its wording. A spec that names none of those is verified by review. The test file lists those specs and cites each one, since the coherence check looks for a citation of every spec. A test also checks that the working rule in `AGENTS.md` names both files, and that the files it names exist.

No test runs a subagent on a prompt. What a reader does with one is judged from the review log's *Probe* rows until the prompts have seeded cases in an eval corpus.

## Decisions & Alternatives

| Decision | Chosen | Alternatives Considered | Rationale |
|---|---|---|---|
| Where the prompts live | Files in this repo's `tools/lld-probes/`, run by a working rule in `AGENTS.md` | A lens file in the skills package; a proposed change to LID's Phase 2 text | This repo's review procedure is also a repo-local rule until its packaged form is designed. A packaged lens needs a home in the package that no design gives it yet, and a change to LID couldn't be used until LID accepted it |
| Edge-case method | BMAD's lens, reimplemented: trace every path, report only the unhandled, falsify claims last | LID's list of "what happens when" questions as the whole brief; BMAD's adversarial lens, which requires at least ten findings | Enumeration finds the paths intuition skips, and the one part of it BMAD's validation measured, the pass over fixed sets, showed a gain. A required count makes a reader invent findings |
| Fixed sets | Their own step | Leave them to the trace's examples | The one part of the lens with a measured gain |
| Persona | None | A "cynical reviewer" stance | BMAD measured no difference |
| What the edge-case reader is given | The LLD only, plus the changed sections' headings for a revision | Also the task or a change summary; "also consider" areas chosen by the session; the diff | Each of those tells the reader what the author was thinking about, and review waves already read the diff |
| Scope for a revised LLD | The sections the brief names, with the rest read for handling | Always the whole LLD | A full trace of a long LLD for a one-section revision costs more than it finds |
| Claims | Checked in the same document, as the last step | A separate claims file the session prepares, as BMAD does for a code change | An LLD's claims sit in the LLD, and its Decisions table also holds the choices the trace needs. A step that strips them out is one more thing a session can do wrongly. The order still keeps the claims from being weighed before the trace is done, though not from being read |
| Removed text | Not checked | BMAD's deletion step, for revised LLDs | It needs the diff, which the reader isn't given. Review waves compare a revision with what it replaced |
| What is reported | Every unhandled path, with its consequence stated | Only paths with a consequence worth stating | Judging what matters needs the intent the reader was kept from, and the session can reject a trivial path in a line |
| Fix suggestions | None in either report | BMAD's guard sketch for each finding | Choosing the handling is design, and a suggestion from a reader who doesn't know the intent anchors the author |
| Severity and ranking | None | A severity per finding | The session rules on each finding against the artifact's intended uses, which the reader doesn't have |
| Decision-coverage form | A prompt a subagent follows | A script that fails when a row cites no spec ID and carries no "no spec" marker | The LLDs' rows don't cite spec IDs, so a script needs a citation convention and a retrofit of every table before it can run. A citation also shows only that a row names a spec, not that the spec would fail under the rejected alternative |
| What "reflects" means | A spec the rejected alternative would fail, with every rejected alternative failing some spec before a row is `covered` | A spec about the same subject; one failing alternative is enough | A spec can mention a decision's subject and still pass whichever option is built, and a spec that rules out one alternative leaves the code free to take another |
| Deferred specs | Reflect nothing | Count like any spec | A deferred spec owes no test, so the decision still reaches none |
| When decision coverage runs | After the specs are drafted, before the edge audit, on new or changed rows and on the rows a changed or removed spec bears on, as the session names them | Inside the intent review loop as a reviewer's lens; on every row whenever a spec changes; the rows an earlier coverage report listed the spec against | Run first, its fixes are reviewed by the loop and its new specs by the edge audit. Checking every row of a long table for each spec edit costs more than it finds. A report's listing is incomplete after a scoped run, misses specs added since, and sits in an untracked folder that an earlier slice's worktree may not have left behind; the session that made the edit knows which rows it bears on |
| How a report reaches disk | The reader writes it to a path the brief names, and replies with one line | The session saves the report it receives; the session saves a condensed record with its rulings | A session receives a subagent's report as a message, so saving it whole means retyping it, and a condensed record can't be checked against what the reader wrote. A general-purpose subagent has a file tool, and a path under `tmp/` tells the reader nothing about the change. A subagent here also carries a standing instruction not to write report files, so the prompt names the file as the run's output; readers told so have written it in every dispatch so far, and one that doesn't still gives its report in the reply, which the session saves. Where a session's permission mode asks before a subagent writes, each run costs the developer one approval |
| Who rules on findings | The session, before the next phase | A triage subagent, as in a review wave | Gaps must be settled before the specs are drafted, and the intent review loop that follows has its own triage |
| Repeat runs | A run after each later batch of revisions in the slice (whatever its source: a review wave's fixes, a change the developer asks for, the edge audit's rulings, a spec fork settled later), scoped to what the batch changed; none called for by the edits that rule on a run's report, which count as part of the batch and so fall within its coverage run when they follow its edge-case run | One run per slice for each LLD, leaving later revisions to the review waves; repeat until a run reports nothing | A fix can add a mechanism or drop a spec as easily as a first draft can, and a review wave reads for other things than a path trace does. Scoped to the changed sections and rows, a run is short. Probing a probe's own fixes would loop with no stop rule, and the next review wave reads them anyway |
| Logging | A *Probe* row in the review log for each run | No row | Without one, a probe's yield can't be compared with a review wave's, or with the other probe's |

## Open Questions & Future Decisions

### Deferred
1. Whether each probe ships to consumers. The probes stay this repo's rule while on trial; a ruling from the trial's *Probe* rows in the review log decides whether each ships (AD-489), and a kept probe's prompts and the rule that runs them move into the `delivery-loop` skill ([the process-component decision](../../decisions/process-component.md)). The design of review lenses as files (AD-175) bears only on whether the prompts take the lens-file form there.
2. Seeded cases for the two prompts in the reviewer eval corpus, so a change to a prompt can be measured before it is used (AD-404).

## References

- [BMAD-METHOD](https://github.com/bmad-code-org/BMAD-METHOD) (MIT), `skills/bmad-review/references/lens-edge-case-hunter.md` at commit a867e16: the lens this probe reimplements.
- [get-shit-done](https://github.com/gsd-build/get-shit-done), `sdk/src/query/check-decision-coverage.ts`: the gate the decision-coverage check is modelled on.
- [The synthesis note](../../prior-art/2026-11-10-agentic-development-process-synthesis.md), stage 2, for both verdicts and their evidence.
- [The checkpoint decision](../../decisions/checkpoint-cadence.md) and [the review-wave decision](../../decisions/review-wave-stopping.md), for who rules on a probe's gaps and how the intent review loop stops.
