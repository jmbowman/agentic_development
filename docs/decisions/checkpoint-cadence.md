---
node: high-level-design
---

# Decision: When a session stops for the developer

## Context

A session that walks LID's arrow for one slice of work meets many points where it could wait for the developer: the end of each LID phase (HLD, LLD, EARS, edge audit, tests, code), a cascade into another segment, a review finding that chooses between two readings of intent, a review loop that isn't converging, and a hook that asks for approval of an edit. Each wait is short to answer, but the session sits idle until the developer notices it, and a developer running several sessions at once spends the day switching between them to answer questions whose recommended answer they usually accept [dev: the developer's observation over about four weeks of sessions in this repo; not yet counted].

Waiting less has its own cost. An error in intent that nobody catches is built on by every later phase, and a session that settles its own questions can settle one wrongly without the developer ever seeing that a question existed. The process synthesis's evidence also says that rules which live only in prose often don't hold ([principle 1](../prior-art/2026-11-10-agentic-development-process-synthesis.md#cross-cutting-design-principles)), and this decision is carried by prose until the process component's checks exist.

LID permits either direction. Its stops are mandatory "unless the user has expressly authorized a consolidated cadence", a delegated inspector may stand in for the user at a stop, and the user decides how much judgment they want brought to them. It treats two kinds of judgment as let go only when the user says so about that kind: a spec that admits two readings, and a change that is hard to undo.

[The review-wave decision](review-wave-stopping.md) settles how each review loop runs and stops. This decision settles when the developer is brought in.

## Decision Elements

- **Building the right thing** (major). An intent error should be caught before tests and code are built on it, and the developer is the only one who holds the intent.
- **Idle time per slice** (major). A slice's delivery time is mostly the time its session spends waiting, once agents do the writing and reviewing.
- **Decisions stay visible** (major). A question the session settled must be as easy for the developer to find and overturn as one it asked.
- **Cost of a wrong default** (moderate). A default the developer later overturns costs the work built on it.
- **Reliance on prose** (minor). The fewer rules the option needs agents to follow unprompted, the better it holds before mechanical checks exist.

## Options in the Domain

### A stop at every phase

LID's default, with a review loop standing in for the developer at the tests stop and the completion sign-off. The developer reads the HLD change, the LLD, the specs and the edge audit as each is finished, rules on every fork when it is found, and approves every cascade into another segment.

- **Right thing: strong.** Each level is ruled on before the next is drafted.
- **Idle time: weak.** Four or more waits before any test is written, plus one for each fork.
- **Visibility: strong.** Every question is asked.
- **Wrong default: strong.** None is taken.
- **Prose: partial.** Agents are known to rush stops, but a missed stop is easy to see.

### Three checkpoints, with defaults logged between them

The session stops for the developer at up to three points in a slice:

1. **Intake.** Before it drafts anything, the session reads the task and the design around it, then asks the questions whose answers it can't recover from the repo: intent, scope, context and the choices it can already see. With nothing to ask, it states what it understood and what it will do, and goes on.
2. **Intent.** Once the HLD, LLD and spec changes are drafted, the edge audit has run and a review loop has passed over all of them together, the developer rules on whether the intent is right. A slice that changes no HLD, LLD or spec has no intent checkpoint.
3. **Delivery.** The slice's final stop, whatever it produced. Once the tests and code are written and their review loop has stopped, the developer rules on the result. A slice with no tests or code, such as a docs-only change or a prior-art note, ends at its last review loop's stop, so a slice whose only loop is the intent loop has one stop that serves as both.

Between checkpoints, the session takes the recommended answer to each question it would otherwise have asked, and records the question, the options, the answer taken, the reason and what it would cost to reverse in a decision log. The next checkpoint presents that log as a numbered table, so the developer overturns a default by naming its row. This covers spec forks, including one found after the intent checkpoint, where the session also updates the spec and names the affected tests. Review loops inspect each phase in the developer's place. A review loop that escalates pauses, and the session goes to the checkpoint that follows the loop with that wave's accepted findings unapplied; if the developer rules that the loop resume, the session returns to the same checkpoint when it stops. An overturned default, like any other change the developer asks for at a checkpoint, is fixed and reviewed like an accepted finding, and reported at the next checkpoint, or at delivery held again when delivery is where it was asked for.

Two things still stop a session at once: an action that is hard to undo or reaches outside the repo, and a question with no defensible default that the work can't go on without. The cadence covers a slice's walk through LID and its review loops: any other skill keeps its own approval steps, whoever invoked it, such as a session wrap-up that writes nothing unconfirmed.

- **Right thing: strong, slightly below a stop per phase.** The developer rules on the whole of the intent before tests exist, with the HLD, LLD and specs side by side. An HLD error costs the LLD and specs drafted on it, which agents redraft cheaply.
- **Idle time: strong.** At most three waits per slice, at points the developer can predict.
- **Visibility: strong, if the log is kept.** A default is one table row at the next checkpoint. A session that skips the log hides its decisions, and nothing mechanical catches that yet.
- **Wrong default: partial.** A late fork ruled wrongly costs that spec's tests and code, found at delivery.
- **Prose: weak.** The log, the review loops and the two exceptions all depend on the agent following them.

### One checkpoint, at delivery

The session asks nothing until the slice is built and reviewed, then presents everything: the intent changes, the code, and a decision log. Inspection is the pull request.

- **Right thing: weak.** A misread task surfaces only after everything is built on it, and intent changes are read alongside a code diff, where they get the least attention.
- **Idle time: strongest.** One wait.
- **Visibility: partial.** The log exists, but it is long by then, and its rows depend on each other.
- **Wrong default: weak.** An overturned early default can cost the whole slice.
- **Prose: weak**, as above.

## Selection

**Three checkpoints, with defaults logged between them.** It keeps the two rulings only the developer can make (what to build, and whether it was built) and removes the waits whose answer was nearly always the recommended one. A stop at every phase is stronger on catching intent errors early, but by a margin that redrafting covers, and it loses on idle time, which decides how many slices get delivered. One checkpoint saves two waits at the price of the major criterion.

The developer has ruled, for the two kinds LID won't let go by implication: a spec fork found at any point is settled by the recommended reading and logged, and a hard-to-undo change still stops the session.

The costs accepted: a wrong default is found a checkpoint later than it would have been; the decision log and the standing-in review loops are prose rules with no check behind them; and reading each artifact at its own stop, which the process synthesis recommended, is given up for reading the intent artifacts together.

What it forecloses: per-phase developer approval as the default. A developer can still ask a session for a stop at every phase.

What it obligates:
- the project's working rules name the three checkpoints, what each presents, the decision log and the two exceptions;
- a hook that asks the developer to approve routine edits is not part of the setup, and a notice of a possible conflict with another worktree reaches the agent without halting it;
- each delivery checkpoint leaves a row in the review log with the number of defaults taken, the number overturned at each checkpoint and the number of other stops, so the cadence can be judged from data;
- once those rows cover enough slices to judge, the cadence is revisited: a kind of default that is often overturned moves back to being asked.

## Other repos

[The process-component decision](process-component.md) settles the form this takes in other repos. The developer chooses the cadence, and a cadence other than every phase applies only where the developer names it in an instruction file the agent loads (the repo's own or their user-level file, the repo's winning) or asks the session for it; in a rendered repo the choice is the `checkpoint_cadence` copier question, and its default is a stop at every phase until the review log's rows keep three checkpoints here. Beside a stop at every phase and the three checkpoints above, two cadences are offered as experiments for greenfield repos, where the aim is to see how fast and how well agents build with this process. Repos that matter more keep a cadence with checkpoints until the experiments' records say otherwise.
- **Delivery only.** No intake questions and no intent checkpoint. The session takes its recommended answer to every question it would have asked that has a defensible default, logs it, and stops once, at delivery, with the slice's whole decision log. A review loop that runs before tests and code and escalates at its wave limit stops the session with the escalation; once the developer rules patch or rework and the resumed loop stops, the session goes on without stopping again. A later loop's escalation goes to the delivery checkpoint.
- **None.** No stop for the developer. Review loops and triage stand in at every phase, defaults are logged, and the slice ends at its last review loop's stop with its review-log rows written, its *Checkpoint* row among them, and its commit message drafted. The session rules patch on a loop's first escalation in a slice and logs it; a second escalation in the same slice stops the session, since a loop that twice fails to converge needs a person.

Under every cadence, the two exceptions above still stop the session at once, and the commit follows the repo's commit rung ([the commit-autonomy decision](commit-autonomy.md)): where the developer commits, the drafted message under "none" waits for them without holding the session. Each *Checkpoint* row names the cadence its slice ran under, so the cadences can be compared.
