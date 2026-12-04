---
node: high-level-design
---

# Decision: What "tests first" requires

## Context

LID's Phase 5 tells an agent to write tests that cite EARS IDs and not to write code "until tests exist and fail in the expected way". It is prose: nothing checks that the tests came first, that they failed before the code, or that they were written without the code in view. The question is which of those three things the process needs, and how each is obtained.

The evidence separates them ([process synthesis](../prior-art/2026-11-10-agentic-development-process-synthesis.md), stage 6 and Decision 2 of its open questions):

- **Order alone has a small measured effect.** A "write tests, then code" prompt gained 0.6 to 1.7 points at function level and 1.5 to 2.9 at repository level, with no significance tests and no arm that swaps the order [P: arXiv 2608.16742]. A practitioner report that ordering "did not survive" is known here only secondhand [X].
- **Independence has the clearest effect.** Tests generated without the implementation in the writer's context detected 9-18% more faults across five models, and a fresh-context spec-only workflow beat a same-session code-then-tests workflow by 11.7% on average. The variable was what the test writer saw, not when it wrote [P: arXiv 2607.05139; function-level tasks only].
- **Tests can be green for the wrong reason.** Most remaining failures in the repository-level study were code that passed its own tests and failed the repository's: tests that drifted toward the implementation [P: 2608.16742]. A test that never failed, or a green bought by loosening tests or config in the same change, shows nothing about the code.
- **A testable design before tests has worked in practice.** A separate agent that writes a testable design before TDD gave good results, and some such sequential step was needed for good results even with plain TDD [dev: the developer's reported practice; not counted]. Agents, unlike people, can be given exactly the knowledge a job needs, so once the design fixes what tests observe, independence no longer needs the tests to come first in time: a test agent and an implementation agent can work at once.

## Decision Elements

- **Faults the tests catch** (major). Tests that pass on code they should reject are the failure the arrow exists to prevent.
- **Delivery time per slice** (major). Writing tests and code one after the other in separate contexts doubles the serial part of a slice.
- **Proof from the result, not the session** (moderate). A property that can be checked from the diff, the base commit and the runner's report holds whatever the session did; a rule about the session's order needs the session to be watched.
- **Token cost** (moderate). A split into more agents costs more; one secondhand report puts a standing coder and tester split at up to three times the cost [X].
- **Evidence to revise from** (minor). Whatever is chosen rests on narrow evidence, so its use should leave data to keep or drop it.

## Options in the Domain

### Order enforced at edit time

A model judges each write and blocks code written before a failing test, as [Probity](https://github.com/nizos/probity) does, fail-closed.

- **Faults caught: weak.** It enforces the factor with the smallest measured effect, and a test written first in the same context as the code it anticipates is not independent of it.
- **Delivery time: weak.** Strictly serial, with a model call on each write.
- **Proof from the result: weak.** It watches the session; writes through the shell escape it unless further rules forbid them.
- **Token cost: partial.** A judge call per write.
- **Evidence: partial.** Its blocks can be logged.

### Order as prose default; properties checked; sequential test-writer split

Failing tests first stays LID's default in prose. Checks of the result prove that each added test failed on the base tree and passes on the change, that the green survives a re-run with only the source changes, and that tests citing a spec ran and passed. A test-writing subagent sees the specs and the interface, never the implementation; the coding subagent then gets the failing tests. This was the synthesis's recommendation.

- **Faults caught: strong.** Independence by context, and the property checks reject tests that never failed or a green that came from loosened tests.
- **Delivery time: partial.** Tests and code are still written one after the other.
- **Proof from the result: strong** for the properties; independence rests on what each subagent was given.
- **Token cost: partial.** One extra fresh subagent per slice.
- **Evidence: strong** once a trial measures the split's cost.

### Testable design, then tests and code in parallel, adopted on real slices

The property checks as in the previous option. Independence comes from what each agent is told rather than from order: a testable-design agent first records, for each EARS ID in the slice, the entry point and its signature, the observable outcome a test checks, the seams where test doubles go and the fixtures the tests need. A test agent and an implementation agent then work in parallel; both see the EARS lines and the testable design, neither sees the other's output. Integration runs the baseline-red check, then the tests against the code, and triages each failure as a test bug, a code bug or a spec gap. The variant is used on the next slices that add tests and code, with what is recorded for each slice and the rule for keeping or dropping it written down before the first one.

- **Faults caught: strong.** Independence as in the sequential split, with the interface fixed before either agent starts, which is where interface problems are cheapest to fix.
- **Delivery time: strong.** One short serial step, then tests and code at once.
- **Proof from the result: strong** for the properties, as above.
- **Token cost: partial.** Three agents, and reconciliation at integration when the two sides disagree.
- **Evidence: partial.** Each slice records its costs and outcomes, but there is no controlled comparison: results are judged against the keep-or-drop rule and earlier slices' review records, not against arms run on the same work.

### The same variant, gated behind a three-arm trial

As the previous option, but used only after a pre-registered trial on real slices compares it with tests in the same context and with the sequential split, measuring mutation kills, escaped review findings, integration mismatches, wall-clock time and tokens against an A/A noise bar.

- **Faults caught: strong**, once adopted.
- **Delivery time: weak until the trial ends.** The template, noise bar, prompt builder, protocol and paid runs all come before any slice benefits.
- **Proof from the result: strong**, as above.
- **Token cost: weak.** Every trial slice is run three ways.
- **Evidence: strong.** The only option that measures the variant against the alternatives.

## Selection

**Testable design, then tests and code in parallel, adopted on real slices**, with failing tests first kept as the prose default for slices that don't use it, and no edit-time enforcement of order. It is the only option strong on both major elements. The costs it accepts: no controlled comparison, so a gain or loss is judged against a rule written in advance rather than measured against the other arms; more agents and tokens per slice than the sequential split; the risk that the two parallel agents drift apart on the interface, which the testable design is there to prevent; and an independence effect measured only at function level.

Order is not enforced because its measured effect is the smallest of the three and because a check of the result proves the properties that matter without watching the session. That rules out Probity for test order only; whether it, or a deterministic hook, should enforce other rules that are now prose is a separate question.

What it forecloses: an edit-time order check for tests, and a formal three-arm trial as a precondition for using the variant. A controlled comparison can still be run later if the slices' records leave the keep-or-drop question unclear.

What it obligates:
- **Property checks**, built as checks of the result at commit time and in CI: each added test that cites an EARS ID fails on the base tree and passes on the change, with the list of new tests taken from the diff; the green survives a re-run with only the source changes, judged with the base commit's configuration; tests citing a spec ran and passed, by the runner's report. A test counts as failing on the base tree only when the runner reports it as a failed test, not when it errors at load or collection. A test of an entry point that the base tree lacks, which the testable design makes common, is run on the base tree against stubs of the testable design's signatures, so that it can fail on behaviour; the procedure and the baseline-red check settle how the stubs are made.
- **A written procedure for the variant**, in this repo since LID's skill is installed from upstream, with an `AGENTS.md` rule that points to it and the delivery checkpoint's description updated to match. It applies to slices that add tests and code; other slices keep LID's Phase 5 as written. The testable design is the first step of the delivery phase and needs a row for every EARS ID in the slice. Each parallel agent runs where it cannot read the other's output. The implementer does not edit tests, and the source-only re-run catches it if it does. When tests must change after integration, a fresh test agent re-derives them from the specs instead of the original agent editing them with the failing code in view. A spec gap found at integration walks back up the arrow.
- **Briefs that enforce what each agent sees**, built by a prompt builder whose leak check refuses a brief in which withheld text survives, with a test that proves the check can fail. The first slices may use briefs written by hand from the procedure.
- **A record per slice**, defined before the first slice: tokens, wall-clock time, integration mismatches and how each was resolved, and review findings that escaped to later waves or evals, with the rule for keeping or dropping the variant.
- **A keep-or-drop ruling** by the developer after those slices; if kept, the testable-design step is proposed to LID upstream.
