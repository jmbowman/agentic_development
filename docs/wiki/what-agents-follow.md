# What agents follow

What to try when an agent didn't do what a skill or an instruction file says. Start from the kind of failure, not from the wording. Eval triage cites this page by section name.

The evidence sits in four notes: [guidance delivery](../prior-art/2026-12-06-shared-guidance-delivery.md), [prose rule enforcement](../prior-art/2026-12-14-prose-rule-enforcement.md), [following loaded instructions](../prior-art/2026-12-23-following-loaded-instructions.md) and [checking and rendering reports](../prior-art/2026-12-25-report-and-record-validation.md). Most of it is preprints and reports, on models and agents other than ours, so treat a technique as the next thing to test and not as a fix. Results in this repo come from Claude Code with Sonnet 5.5. A fifth note, [coordination practices from human work](../prior-art/2026-12-25-coordination-practices-for-agents.md), sets out what people do against seven failures agents share (a condition noticed and not acted on, a lossy handoff, weak checking, not stopping, work divided badly, a lost shared picture, lessons that don't carry over), what each practice depends on, and which have been tested on agents.

## Find the kind of failure

Read a kept trace (`--keep-temp`, see [the evals README](../../evals/README.md)) and take the first question answered "no".

| Question | If no |
|---|---|
| Did the text enter the context? Look for the Skill call, or the Read of the reference | [Not loaded](#not-loaded) |
| Was the step done, and the condition acted on, when it applied? | [Loaded, but the step was skipped](#loaded-but-the-step-was-skipped) |
| Does the output meet the rule? | [Rule broken in the output](#rule-broken-in-the-output) |
| Was the action allowed? | [Rule broken by an action](#rule-broken-by-an-action) |

Run a case at least three times first. In one report, the same ten instructions passed 0 of 10 and then 6 of 10 a day later ([Layered Skill Coverage](https://doi.org/10.5281/zenodo.23196289)).

## Not loaded

The skill never fired, or a reference it points to was never opened.

- **Say when the skill applies in its description.** Adding "however small" and "even if candidates are already named or cloned locally" took prior-art-search from firing in 0 of 9 runs to 7 of 9 (Evals 21 and 22, [2026-12-23](../review-log/2026-12-23-prior-art-search.md)).
- **Name the point in an always-loaded rule** when the skill must run at a certain point; the description is the fallback. For a request that asked for a quick pass only, prior-art-search fired in 0 of 3 runs on its description and in 3 of 3 with such a rule, and stayed quiet in all 12 runs of the cases that shouldn't start it (Evals 23 and 26, [2026-12-23](../review-log/2026-12-23-prior-art-search.md)). The eval put the rule in the system prompt, since its runner loads no `.claude/` folder.
- **Turn a link into a step.** No session-wrap-up run opened a reference that was only linked; every run did once a step said to read it whole (Evals 2 and 3, [2026-12-22](../review-log/2026-12-22-session-wrap-up.md)). Grade the read.
- **Load what every session needs by default.** See [the delivery note](../prior-art/2026-12-06-shared-guidance-delivery.md).

## Loaded, but the step was skipped

The text was in the context, and the agent went past the step or never came back to a condition. Example: none of nine quick passes switched to the full method (Evals 21 to 23, [2026-12-23](../review-log/2026-12-23-prior-art-search.md)).

1. **Make the step leave something written, and end in a named action.** The agent fills in the facts the condition depends on, naming the items concerned, then picks one of the actions the step names. Put it where the decision is made, not in an early section.
2. **Say that the less usual action is a correct way to finish** (switching, stopping, asking). Agents often see that they should stop and carry on, because carrying on looks like success.
3. **Compute the answer from what was written,** with a script the step runs, when the facts are right but the answer is wrong.
4. **Move the steps into a program** that calls the model for each one. This has the strongest results and the highest cost, and the [enforcement decision](../decisions/enforcement-model.md) limits it here.

A step that only reports a finding isn't enough: agents have stated that a check failed and carried on regardless. Test the opposite case too, where the usual action is right: wording that cures one failure can cause the other.

## Rule broken in the output

The agent did the work, and the report or file breaks a stated rule. Example: papers tables with a value given once for a group (Evals 10, [2026-12-01](../review-log/2026-12-01-prior-art-search-literature.md)).

1. **Put the rule in the template's placeholder,** and have a step open the template. This helped session-wrap-up, but not prior-art-search, where agents added sections of their own ([process lessons](../process-lessons.md)).
2. **Check the draft with a script** that names each violation, then have the agent fix it and run the check again. Make it reject sections the template doesn't have. Make running it part of producing the report, since a check the agent has to remember may do little, and block only on what it can't get wrong. When you try it, count the claims reports still make as well as their errors, since a check can also lower errors by emptying reports ([what the evidence asks](../prior-art/2026-12-25-report-and-record-validation.md#what-the-evidence-asks-of-the-design)).
3. **Give rules a script can't decide to a fresh reviewer.** Asking the same agent to look again gains little.
4. **Cut rules.** The chance that a reply meets every rule falls quickly as rules are added.

## Rule broken by an action

The agent ran a command, edited a file or sent something it shouldn't have. Use a hook, a permission rule, the sandbox or a check on the result: see [the enforcement note](../prior-art/2026-12-14-prose-rule-enforcement.md) and [the enforcement decision](../decisions/enforcement-model.md). Where hooks can't be installed, use a check at commit or in CI, and restate the rule just before the action.

## Techniques

"Weak", "mixed" and "good" sum up how well the evidence supports the technique for the rules named. The figures and each paper's limits are in the papers tables of [the note on loaded instructions](../prior-art/2026-12-23-following-loaded-instructions.md#papers) and, for PaperAnchor and Grounded but Wrong, [the appendix of the note on checking reports](../prior-art/2026-12-25-report-and-record-validation-appendix.md#papers).

| Technique | Helps with | Support | Cost | Main evidence |
|---|---|---|---|---|
| Name the thing to check and the action for each result | A condition that should change the plan | Good for Claude Haiku, mixed for small models | A few sentences | [Tested, Empty, Built Anyway](https://doi.org/10.5281/zenodo.25143781), [TriggerBench](https://aclanthology.org/2026.emnlp-main.1319/) |
| Check the condition in a separate step and pass the detailed result, with a rule for handling it, to the next decision | A condition that should change the next action | Good in one experiment, on conflicting sources | One more model call | [Agents Recognize Source Inconsistency but Rarely Act on It](https://arxiv.org/abs/2612.28658) |
| Give the other course its own tool or named action | Stopping, escalating, reporting a problem | Good for tools in three experiments; untested for an action a skill only names | A tool or script | [Knowing When to Stop](https://arxiv.org/abs/2610.31895), [Flag or Proceed](https://arxiv.org/abs/2612.18640), [Can escalation channels redirect reward hacking toward defect disclosure?](https://arxiv.org/abs/2608.29460) |
| Say that stopping or doing nothing counts as success | The same | Mixed: 0 to 56 points by model, small for Sonnet 5 and Opus 5 | A sentence, and some wrong stops | [DMAIC-Bench](https://arxiv.org/abs/2610.32305), [Coding Agents Don't Know When to Act](https://arxiv.org/abs/2605.07769) |
| Have the agent keep a written record of open conditions | Deferred duties, long tasks | Mixed: good for discrete steps, a small gain where the condition is a judgement | Output at each step | [How Strongly Should Task State Influence an LLM Agent?](https://arxiv.org/abs/2609.25686), [PM-Bench](https://arxiv.org/abs/2607.12385) |
| Put the rule where the decision is made | Conditional rules, exact limits | Weak: one small study. In a preregistered experiment on Sonnet 5.5, a standing rule held equally well from an always-loaded file, a skill or a hook that delivered it before the action; a path-scoped rule, or a hook that adds the rule to the write call itself, mostly failed | Rewriting | [Structure Is Instruction](https://doi.org/10.5281/zenodo.19026341), [Where should a rule live?](https://doi.org/10.5281/zenodo.24248574) |
| Derive a checklist from the skill before acting | Limits on an action, conflicts, overrides, and duties after the main action; gates and exceptions less | Weak: 11 cases, one model. Violations stopped in 2 of 5 cases on gates and exceptions, and in 5 of the other 6 | Not reported | [SLBench](https://arxiv.org/abs/2607.09016) |
| Check the output with code and feed violations back | Output rules a script can decide | Good when the check runs by itself or blocks: no planted wrong number left in Claude Code agents' papers. Only offered as a command, it left nearly as many errors as no check with Sonnet. Haiku left some and Opus none, but neither was run without a check to compare with | Writing the check, one or more revisions, and, with small open models under twelve checks, many more reports with no claim | [PaperAnchor](https://arxiv.org/abs/2611.39561), [Grounded but Wrong](https://doi.org/10.3390/info17121229), [DeCRIM](https://doi.org/10.18653/v1/2024.findings-emnlp.458) |
| Check actions with code before they run | Prohibitions and prerequisites decidable from state | Good | A check per rule | [Reason Less, Verify More](https://arxiv.org/abs/2607.07405) |
| A second agent that tracks the workflow | Multi-step procedures | Good in two of three domains | Over 5 times the wall clock | [PolicyGuide](https://arxiv.org/abs/2608.19861) |
| Compile the skill into a program | Order, branches, limits | Good, and the largest effects | A compiler or hand-built harness for each skill | [SIGIL](https://arxiv.org/abs/2607.27309), [HEXIS](https://arxiv.org/abs/2609.30123) |
| Repeat the rule just before it applies | Format rules, prohibitions far back in the context | Good for one-off repeats, mixed for periodic ones | Can lower accuracy on the main task | [I Told You Not To](https://arxiv.org/abs/2612.09551), [Did You Forget What I Asked?](https://aclanthology.org/2026.trustnlp-main.33/) |
| Fewer rules at once | Output with many rules | Good | Deciding what to drop | [Prompt Design at Scale](https://arxiv.org/abs/2607.19257) |
| Output template with required fields | Layout, and honest claims of what was done | Good for claims in one experiment, mixed here for layout | Agents copy its example values too | [Failure-Transparent Agents](https://arxiv.org/abs/2609.35732), [Counterfactual Trace Auditing](https://arxiv.org/abs/2605.11946) |
| Self-check before sending | Little when general; more when every requirement is listed again | Weak; a list wasn't enough on its own here | One more pass | [Large Language Models Can Follow Instructions, But Not Many at Once](https://arxiv.org/abs/2608.12426), [When and How Context Rot Appears in Coding Agents](https://arxiv.org/abs/2607.17937) |
| State the rule as a direct instruction, not as a condition | Conditional rules | One experiment on one policy; the gain was large for Sonnet 5 and smaller for Opus 5 | Rewriting | [Do Coding Agents Follow AGENTS.md?](https://arxiv.org/abs/2611.04367) |
| Emphasis, reasons, MUST, capitals | Nothing on average on Sonnet 5.5 | No average effect found; the study can't rule out a gain of about 5 points | None | [Because](https://doi.org/10.5281/zenodo.23896685) |
| "Do" instead of "don't", or the reverse | Depends on the model | Contradictory | None | [Do Coding Agents Follow AGENTS.md?](https://arxiv.org/abs/2611.04367), [Omission Constraints Decay](https://arxiv.org/abs/2604.20911), [Typed Process-State Constraint Durability](https://doi.org/10.33774/coe-2026-9vt2b) |
| More reasoning effort | Little | Mixed | More tokens | [HANDBOOK.md](https://arxiv.org/abs/2607.25398) |

## Keeping this page current

When an eval run tests one of these techniques here, add its result to the matching section with a link to its review-log row. New papers go in a prior-art note first.
