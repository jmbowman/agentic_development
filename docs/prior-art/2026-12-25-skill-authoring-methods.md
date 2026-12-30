# Prior art: methods and tools for authoring agent skills (2026-12-25)

- **Effort:** full method, because every skill written here afterwards will follow the method that AD-552 builds from this note.
- **Already known:** asked; unanswered (non-interactive run). AD-551 names superpowers' writing-skills, Anthropic's skill-creator and doctrine as met in passing.
- **Not searched again:** what changes behaviour once text is loaded ([following loaded instructions](2026-12-23-following-loaded-instructions.md)), output validators ([checking and rendering reports](2026-12-25-report-and-record-validation.md), AD-90) and decision flows (AD-549).

## Need and criteria

| Requirement | The need behind it |
|---|---|
| **N1.** Help the author choose a form for each requirement: a script, a checked record or template, a named action, an always-loaded rule, or prose | Stop writing everything as prose and repairing it one sentence at a time |
| **N2.** Keep the text short, and say when a rule can go | Each repair tends to add a sentence, and nothing takes one away |
| **N3.** Find out early and cheaply whether agents follow it | Today this shows only in full eval runs, late |
| **N4.** Do this while the skill is designed, not after it fails | A change of form after the text is written costs several review rounds |

Common uses, inferred from AD-551 and AD-552 (the question went unanswered): writing a small new skill; redesigning a part of an overgrown skill; deciding after a failed eval whether to add, move or delete a rule.

Hard criteria: **H1**, a license that lets this Apache-2.0 repo adapt the text; **H2**, works without installed hooks and without a hosted service beyond the model itself. Preferences: works in more than one agent, is maintained, publishes evidence, uses Markdown and Python.

## Verdict

**Blend**, of text adapted from two methods, a runner this repo already has, and one custom piece:

1. [SkillForge](https://github.com/tripleyak/SkillForge)'s baseline gate and specification template (MIT): run the task without the skill first, and write down requirements, the kind of failure and the chosen form before any skill text.
2. [superpowers' writing-skills](https://github.com/obra/superpowers)' failure-to-form table and its micro-test of a wording (MIT).
3. [`claude plugin eval`](https://code.claude.com/docs/en/plugin-evals), already used here, for the runs.
4. **A custom page, of medium size**, which no candidate supplies: one choice per requirement over all five forms, a word budget, a test for deleting a rule, and what to record. It borrows from [skill-rails](https://github.com/nanomia-ai/skill-rails), [melodic-software's enforcement ladder and skill criteria](https://github.com/melodic-software/claude-code-plugins) and [ablation](https://github.com/TheRealBillSiegler/ablation).

The custom page supplies what the first two leave open, so neither needs an addition of its own.

Many methods agree on parts 1 and 2, and on using a script for work that can be decided exactly. None covers N1 whole: each chooses between a script and text, or between kinds of wording, or sorts rules that already exist. **No test found shows that either method in the blend makes better skills than another way of writing them, on tasks its author didn't write.** The outside tests found are of a finished library or of the vendors' skill-creators, and they are uneven. superpowers' own library, whose contributors are told to follow writing-skills, gained 12.8 points on SWE-bench Verified in one setting, but none of the three libraries tested, as published, gained reliably on two other benchmarks ([When Skill Libraries Help](https://arxiv.org/abs/2612.26833)). In [SkillsBench](https://arxiv.org/abs/2602.12670), agents that first wrote their own skills with Anthropic's skill-creator scored 8.1 to 11.5 points below agents with no skill. The authors put the loss down to skills that the solving agent never found, writing that displaced the work on the task, and confident errors in skills that were used, so it doesn't measure the skills' quality alone. Skills made with Anthropic's or OpenAI's skill-creator, from failures on the same tasks, gained 11 points on one of six combinations of agent and benchmark, and nothing reliable on the rest ([The Regression Tax](https://arxiv.org/abs/2607.22520)). What evidence there is supports single parts, as the next table says. The search stopped before it ran dry (see [Snowball rounds](#snowball-rounds)), so another method that covers N1 may exist.

### Parts for the first version (AD-552)

| Part | Take from | What to do | Evidence |
|---|---|---|---|
| **1. Try without the skill first** | [SkillForge](https://github.com/tripleyak/SkillForge) (`SKILL.md:47`), [superpowers](https://github.com/obra/superpowers) (`SKILL.md:163-180`) | Run one or two real tasks without the skill and keep what went wrong. No failure, no skill. Record the score as well as the difference | **Good.** 92 of 98 public skills had no detectable effect ([SWE-Skills-Bench](https://arxiv.org/abs/2603.15401)); about half of ten checked skills left nothing to improve ([skill-eval-harness](https://github.com/adewale/skill-eval-harness)). A difference near zero can also mean the task fails both ways ([Beyond Gain](https://arxiv.org/abs/2610.32322)), so the score matters |
| **2. Write the design first** | [SkillForge](https://github.com/tripleyak/SkillForge)'s template (`references/specification-template.md:7-40`) | For each requirement: its source, the kind of failure, the form and why. The template records only the source per requirement, and the rest once for the skill or per main instruction, so the row per requirement is this repo's change. An EARS line already holds the requirement | **Untested.** Common advice; no source measured it |
| **3. Choose the form** | The custom page. Script test from [skill-rails](https://github.com/nanomia-ai/skill-rails) (`SKILL.md:58-66`): a step goes to a script when its result can be decided exactly from inputs the script can read, and a mistake would change what is written or what comes next. Split a step that is part judgment | One row per requirement: script, checked record, named action, always-loaded rule, or prose last | **Mixed, by form.** Adding a rule that names a command, path or identifier raised the rate of the required action by 0.23, mainly when the skill hadn't named it before; the study covered only rules with such a name, so it doesn't compare them with plain prose ([Agent Skill Evolution](https://arxiv.org/abs/2610.04832)). On Haiku, a stop gate that checked the failing item took a skill from 29 to 40 of 40, but plain prose passed 39, and rewording the one failing step closed most of the gap too ([Where should a rule live?](https://zenodo.org/records/24248575)). That gate is a hook, which H2 rules out relying on, so it supports a check that the agent runs itself only by analogy. In the ten [SkillsBench](https://arxiv.org/abs/2602.12670) tasks that gained most, shipping a script to run is one of five patterns the authors found, with two tasks named for it; three of the others are giving the data source and its parsing quirks, the exact file format, or an invariant the result must meet. A script repeats its errors exactly too. In tests on SQL templates, most errors were a wrong value given to the right template; a template run on a question it couldn't answer was rarer, and came mostly in sets of 20 or more. So have a script check its input values, and refuse unclear input ([Making Agents More Consistent](https://arxiv.org/abs/2609.25299)). Script against prose in one skill: one task, two uses each ([skill-rails](https://github.com/nanomia-ai/skill-rails), snippet) |
| **4. For text, match the wording to the failure** | [superpowers](https://github.com/obra/superpowers) (`SKILL.md:248-263`) | Skipped rule: a prohibition. Wrong shape: a positive recipe. Missing element: a required slot. Conditional: a condition the agent can observe | **Weak, and partly contested.** One model, five runs per wording: for shape, a prohibition did worse than no guidance and a recipe better; for a plain "don't re-run the tests", the prohibition worked. Other studies found prohibitions the more helpful kind overall ([Guardrails Beat Guidance](https://arxiv.org/abs/2604.11088), [Signal or Noise?](https://arxiv.org/abs/2608.23067)). Use the table to pick what to test, not as a rule |
| **5. Try the riskiest requirement early** | [superpowers](https://github.com/obra/superpowers)' micro-test (`SKILL.md:295-305`) | Fresh context, a control with no guidance, at least five runs per wording, and read every match. Runs that disagree mean the wording doesn't bind. Run both arms at the same time, not against a stored baseline. Check the result as well as whether the rule was followed | **Good for finding large failures only.** Five runs per wording can separate only near-total differences, such as 0 of 5 from 4 of 5 (Fisher's exact test, p = 0.048). Even three runs on each of 18 configurations, 54 per condition, reveal only losses above about 24 points ([lift reanalysis](https://arxiv.org/abs/2611.33943)); a 10-point gain needs about 137 pairs ([Certifying That an Agent Skill Helps](https://arxiv.org/abs/2611.40028)); re-running three interesting results overturned two ([skill-eval-harness](https://github.com/adewale/skill-eval-harness)). Raising adherence from 32 to 86% gained only 1.8 points, not significant, on the tasks themselves ([When Skill Libraries Help](https://arxiv.org/abs/2612.26833)) |
| **6. Set a word budget** | The number is this repo's to choose. Others use 1,500 words ([SkillForge](https://github.com/tripleyak/SkillForge)), 5,000 tokens ([melodic](https://github.com/melodic-software/claude-code-plugins)) or 500 lines ([Anthropic's skill-creator](https://github.com/anthropics/skills)) | Budget the text that always loads, move the rest to files read on a named condition, and trim examples first | **Mixed.** The body, not the reference files, caused 43 of 46 cases of wasted context ([Agent Skills Can Be Harmful](https://arxiv.org/abs/2608.11888)). Removing examples, over a quarter of the text, cost 1.4 points, within noise, in skills whose sections repeat each other ([What Makes an Agent Skill Effective?](https://arxiv.org/abs/2612.12725)). But shorter skills didn't cut the cost of a run ([Shortening agent skills](https://arxiv.org/abs/2607.03048)), so don't expect cheaper runs. The gains are easier review and, where the budget removes rules and not only words, probably better adherence: in one weak experiment, replies that met every rule fell from 59-94% at 10 rules to 2% or less at 80 ([following loaded instructions](2026-12-23-following-loaded-instructions.md)). No source tests a particular number |
| **7. Delete by whole sentences, on evidence** | [ablation](https://github.com/TheRealBillSiegler/ablation) (`SKILL.md:16,20,46`), [melodic](https://github.com/melodic-software/claude-code-plugins)'s "the deletion test proposes; the evals decide" (`skill-criteria.md:22-27`) | Name what would go wrong without the rule. If nothing can be named and it never answered a recorded failure, delete it. Otherwise delete it only when runs without it pass on several different tasks where the rule applies, and a second check agrees, such as a person reading the outputs. This follows ablation; melodic is stricter, and asks for evals before any cut | **Moderate, mostly as a warning.** Eight tasks run three times show only differences of about 59 points ([ablation](https://github.com/TheRealBillSiegler/ablation)). Deleting a rule loses about three quarters of what adding it gained ([Agent Skill Evolution](https://arxiv.org/abs/2610.04832)). Rewriting to shorten did worse than keeping original sentences, though not significantly ([Shortening agent skills](https://arxiv.org/abs/2607.03048)) |
| **8. Record why each rule is there** | [Why Does CLAUDE.md Keep Growing?](https://arxiv.org/abs/2608.11095) | Keep a short note beside each requirement, outside the skill text: the failure that the rule answers, and what has happened to it since. Here the spec or the LLD can hold it | **Weak but cheap.** On 11 real repos, one run each, a model that pruned with notes to read removed 17.1% of the instructions, against 6.0% without, with higher satisfaction. Another model had written the notes from each repo's history: why each rule exists, what had happened to it since and what to do next. The large effect is in small simulated tasks, and the paper doesn't cover skill files |

Leave out of the first version: loops that rewrite a skill automatically (the gains weren't separable from noise in [Skill Issue](https://arxiv.org/abs/2609.12742), and one plain rewrite did as well or better in [Do Agents Need Optimized Skills?](https://arxiv.org/abs/2612.08318)), scores a model gives the skill's text, and review panels of one model.

## Candidates and matrix

Ranked by the hard criteria met, then by how much of N1 to N4 each covers:

1. [SkillForge](https://github.com/tripleyak/SkillForge): its specification, written before any text, records each requirement's source, and the kind of failure, the form and the reason for the skill or its main instructions. A published comparison of its skills against others' would raise it to a base on its own.
2. [superpowers writing-skills](https://github.com/obra/superpowers): the source of the failure table, and the only one that publishes tests of its own wording. A script and an always-loaded rule in its table would move it up.
3. [skill-rails](https://github.com/nanomia-ai/skill-rails): the clearest test for script or prose. Its build step keeps it to ideas.
4. [melodic-software skill-authoring](https://github.com/melodic-software/claude-code-plugins): the best rules on deleting text, and a ladder of forms for repo rules. It is tied to its own marketplace's plugins.
5. [ai-forge](https://github.com/robcsaszar/ai-forge), [authoring-skills](https://github.com/JanVilimek/authoring-skills), [skill-conductor](https://github.com/smixs/skill-conductor), [skill-skill](https://github.com/wyc79/skill-skill): each covers N4 and part of N1, with nothing the first four lack that AD-552 needs.
6. The rest cover one or two of the four needs.

| Candidate | Class | License (file at commit) | Reason |
|---|---|---|---|
| [SkillForge](https://github.com/tripleyak/SkillForge) | build on | MIT (`LICENSE` at 4fc8bb4; no holder named) | Its gate and template are the blend's first part |
| [superpowers writing-skills](https://github.com/obra/superpowers) | build on | MIT (`LICENSE` at 522986d) | Failure table and micro-test |
| [`claude plugin eval`](https://code.claude.com/docs/en/plugin-evals) | adopt (in use) | Part of Claude Code; no license question, since nothing is copied | Runs with and without the plugin; three runs a case by default |
| [skill-rails](https://github.com/nanomia-ai/skill-rails) | borrow ideas | Apache-2.0 (`LICENSE` at 5ebd7ec) | Script test. Its own build needs Node 22 and a source package per skill |
| [melodic-software enforcement ladder and skill-authoring](https://github.com/melodic-software/claude-code-plugins) | borrow ideas | MIT (`LICENSE` at 1a468ba) | Ladder of forms, deletion rule, non-inferiority margin |
| [ablation](https://github.com/TheRealBillSiegler/ablation) | borrow ideas | MIT (`LICENSE` at 46656b9) | Three-tier deletion test. The third tier costs about 1.1M tokens a run |
| [ai-forge](https://github.com/robcsaszar/ai-forge) | borrow ideas | MIT (`LICENSE` at b38243a) | One baseline capture feeds the description, the form and the eval checks |
| [authoring-skills](https://github.com/JanVilimek/authoring-skills) | borrow ideas | MIT (`LICENSE` at ffb8c65) | A required `scripts_vs_prose` field in the design record |
| [skill-conductor](https://github.com/smixs/skill-conductor) | borrow ideas | MIT (`LICENSE` at bacfe35) | Puts checks at the step they guard; sets the two findings on prohibitions side by side |
| [skill-skill](https://github.com/wyc79/skill-skill) | borrow ideas (near-fit) | MIT (`LICENSE` at 8f70212) | Requirements with IDs before the text, and the most complete results of its own. A step adds a pre-commit hook |
| [skill-creator-plus](https://github.com/robonuggets/skill-creator-plus) | borrow ideas | MIT (`LICENSE` at 13446e8) | A freedom level with a one-line reason for each step, before writing; tests a slimmer copy before deleting |
| [adlc-team-skills writing-skills](https://github.com/tikalk/adlc-team-skills) | borrow ideas | MIT (`LICENSE` at b5a2e5c) | superpowers' method, shortened, with a required eval |
| [Anthropic skill-creator](https://github.com/anthropics/skills) | borrow ideas | Apache-2.0 (`skills/skill-creator/LICENSE.txt` at 719bc4d) | Bundle a script when every run wrote the same helper. Tests come after the draft |
| [OpenAI skill-creator](https://github.com/openai/skills) | borrow ideas | Apache-2.0 (`skills/.system/skill-creator/LICENSE.txt` at 49f948f) | Plans scripts, references and assets from worked examples |
| [nyosegawa best practices](https://github.com/nyosegawa/skills) | borrow ideas | MIT (`LICENSE` at d03723b) | Closest single table to the five forms, keyed on the kind of content |
| [mattpocock writing-for-agents](https://github.com/mattpocock/skills) | borrow ideas | MIT (`LICENSE` at 688f28b) | A no-op test for each sentence |
| [eliminate-no-op](https://github.com/pat-lewczuk/skills) | borrow ideas | MIT (`LICENSE` at 14d3864) | Five questions before a cut, and a list of lines that only look idle |
| [claude-mods deadweight](https://github.com/0xDarkMatter/claude-mods) | borrow ideas | MIT (`LICENSE` at d15079f) | A default action for each class of claim, and a size limit that only goes down |
| [mothergod compile-judgement](https://github.com/bugabinga/mothergod) | borrow ideas | MIT (`LICENSE` at 9c51700) | Four tests before a judgment becomes a mechanism |
| [yamt guardrail-evolution](https://github.com/web-dev-sam/yamt) | borrow ideas | MIT (`LICENSE` at cc3472d) | A rule with no findings and no detector for two milestones goes; over budget, name what retires |
| [skill-loop](https://github.com/Loveacup/skill-loop) | borrow ideas | MIT (`LICENSE` at b2d1feb) | Sorts claims into restated code, enforceable, and judgment |
| [ablate-ai-layer](https://github.com/coleam00/skills) | borrow ideas | MIT (`LICENSE` at 502ed55) | Grades each always-loaded rule by whether runs with and without it differ |
| [skill-eval-harness](https://github.com/adewale/skill-eval-harness) | borrow ideas | MIT (`LICENSE` at 64bc5b2) | Runner with component ablations; its value here is its negative results |
| [skill-harness](https://github.com/MrBinnacle/skill-harness) | borrow ideas | MIT (`LICENSE` at 87ecc60) | Tells "delivered" from "used"; no production skill has earned a KEEP in its screens |
| [Paldom/skillskit](https://github.com/Paldom/skillskit) | borrow ideas | MIT (`LICENSE` at e49930f) | "No measured effect" leads to deletion; keeps held-out cases outside the repo |
| [placebo](https://github.com/Tuleeeee/placebo) | reject | Apache-2.0 (`LICENSE` at feeb002) | A second runner; `claude plugin eval` covers the need |
| [cultivar](https://github.com/pinecone-io/cultivar) | reject | MIT (`LICENSE` at 7b93771) | The same; its recommended remote runs need a Modal account |
| [SkillEvaluator](https://github.com/NVIDIA/SkillEvaluator) | reject | Apache-2.0 (`LICENSE` at 54511aa) | The same; tests finished skills |
| [skill-optimizer](https://github.com/mcollina/skills) | reject | MIT (`LICENSE` at 80b0da7) | Every repair it makes is to the text |
| [Anthropic's best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices) | borrow ideas | Not checked | Degrees of freedom, and "build evaluations first" |
| [agentskills.io guides](https://agentskills.io/skill-creation/best-practices) | borrow ideas | Not checked | "Would the agent get this wrong without this instruction?" |
| [Copilot Studio's flexibility guide](https://learn.microsoft.com/en-us/microsoft-copilot-studio/guidance/skills-flexibility-control) | borrow ideas | Not checked | Start loose, and add only the next step of control that stops the drift |

Excluded on license, so ideas only at most: [connorads/dotfiles](https://github.com/connorads/dotfiles) and [agent-deja-vu](https://github.com/bm1549/agent-deja-vu) have no license file; [eskill](https://github.com/hedralab/eskill) forbids modification; [Claude-Skills](https://github.com/borghei/Claude-Skills) adds a Commons Clause to MIT, which withholds the right to sell. Unclear, so not used: [skill-forge](https://github.com/UnderTale-Vertin/skill-forge) (MIT file, "Private. Personal use" in the skill), [WrathZA/skillforge](https://github.com/WrathZA/skillforge) (headed Apache-2.0, but reworded), [skills-best-practices](https://github.com/mgechev/skills-best-practices) and [prune-agent-instructions](https://github.com/idarciooliveira/agent-skills) (no license seen at the top level). [doctrine](https://github.com/davidlee/doctrine) is rejected as serving another need: it keeps its lifecycle rules in a program, and no guidance for skill authors was found in what was read.

### Matrix

"Snippet" marks a cell that rests on a partial reading.

| Candidate | N1 form per requirement | N2 short, and deletion | N3 early, cheap check | N4 at design time | H1 | H2 |
|---|---|---|---|---|---|---|
| [SkillForge](https://github.com/tripleyak/SkillForge) | partial: script, template or text per instruction (`specification-template.md:20-25,34`) | partial: 1,500 words; no deletion test | native (`testing-and-evals.md:5-50`) | native (`SKILL.md:47-53`) | native | native: hooks are opt-in (`SKILL.md:83-85`) |
| [superpowers](https://github.com/obra/superpowers) | partial: four kinds of text; line 59 sends mechanical rules to automation | native: size limits, and no failure means no text | native (`SKILL.md:272-305`) | native (`SKILL.md:163-180`) | native | native: the skill itself needs none |
| [`claude plugin eval`](https://code.claude.com/docs/en/plugin-evals) | unsupported | unsupported | native (docs only) | unsupported: for a working plugin | native: nothing copied | native (docs only) |
| [skill-rails](https://github.com/nanomia-ai/skill-rails) | partial: script or prose (`SKILL.md:58-66`), and shapes for text (`:92-100`) | partial: a removal needs a shown reason (`:113`) | partial: saved tasks, one run each | native (`SKILL.md:50-56`) | native | native (snippet) |
| [melodic](https://github.com/melodic-software/claude-code-plugins) | partial: a ladder for repo rules; goal, script or hook for skill text (`skill-criteria.md:104`) | native (`:22-27`, `:313`) | native (`:274`) | partial: cases before the text, the ladder after a repeated failure | native | native for the two pages (snippet) |
| [ablation](https://github.com/TheRealBillSiegler/ablation) | unsupported | native | partial: large runs | unsupported: existing text | native | native |
| [ai-forge](https://github.com/robcsaszar/ai-forge) | partial (`skills-taxonomy.md:61-75`) | partial (snippet) | native (snippet) | native (snippet) | native | native: hook optional (`SAFETY.md:43`) |
| [authoring-skills](https://github.com/JanVilimek/authoring-skills) | partial (`council-backed-create.md:123,171-178`) | native | partial: no runner seen | native (`:93-104`) | native | unverified |
| [skill-conductor](https://github.com/smixs/skill-conductor) | partial (`sop-practices.md:166-187,255-266`) | native | native | native | native | native (snippet) |
| [skill-skill](https://github.com/wyc79/skill-skill) | partial: for the whole skill | native | native | native | native | extensible, small: leave out the hook in step 5 (`skill-skill/SKILL.md:105`) |
| [skill-creator-plus](https://github.com/robonuggets/skill-creator-plus) | partial (snippet) | native (snippet) | unverified | native (snippet) | native | unverified |
| [adlc-team-skills](https://github.com/tikalk/adlc-team-skills) | partial | native | native | native | native | unverified |
| [Anthropic skill-creator](https://github.com/anthropics/skills) | partial (`SKILL.md:81,304`) | partial | native | partial: tests follow the draft (`:141-143`) | native | native |
| [OpenAI skill-creator](https://github.com/openai/skills) | partial | unverified | unsupported: only use after release | native, by example task | native | unverified |
| [nyosegawa](https://github.com/nyosegawa/skills) | partial | unverified | partial | partial: a checklist before writing | native | unverified |
| [mattpocock](https://github.com/mattpocock/skills) | partial | native | partial | unverified | native | unverified |
| [eliminate-no-op](https://github.com/pat-lewczuk/skills) | unverified | native | unverified | unsupported: existing text | native | unverified |
| [deadweight](https://github.com/0xDarkMatter/claude-mods) | partial (snippet) | native (snippet) | unverified | unsupported: existing text | native | unverified |
| [compile-judgement](https://github.com/bugabinga/mothergod) | partial: for judgments seen three times | unverified | unverified | unsupported: after repeats | native | unverified |
| [yamt](https://github.com/web-dev-sam/yamt) | partial | native | unverified | unsupported: after blocks | native | unverified |
| [skill-loop](https://github.com/Loveacup/skill-loop) | partial | native | unverified | unsupported: mostly an audit | native | native (snippet) |
| [ablate-ai-layer](https://github.com/coleam00/skills) | partial | partial | native | unsupported: existing text | native | unverified |
| [skill-eval-harness](https://github.com/adewale/skill-eval-harness) | unverified | partial | native | unverified | native | native (snippet) |
| [skill-harness](https://github.com/MrBinnacle/skill-harness) | unverified | partial | native (snippet) | unverified | native | unverified |
| [skillskit](https://github.com/Paldom/skillskit) | partial (snippet) | native (snippet) | native (snippet) | native (snippet) | native | unverified |
| [placebo](https://github.com/Tuleeeee/placebo) | unverified | partial | native (snippet) | unverified | native | native (snippet) |
| [cultivar](https://github.com/pinecone-io/cultivar) | unverified | unverified | native (snippet) | unverified | native | partial |
| [SkillEvaluator](https://github.com/NVIDIA/SkillEvaluator) | unverified | unverified | native (snippet) | unsupported (snippet) | native | unverified |
| [skill-optimizer](https://github.com/mcollina/skills) | unsupported | native | native | unsupported | native | unverified |
| [Anthropic's best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices) | partial | native | native, as a method | native | unverified | native |
| [agentskills.io guides](https://agentskills.io/skill-creation/best-practices) | partial | native | native | partial | unverified | native |
| [Copilot Studio guide](https://learn.microsoft.com/en-us/microsoft-copilot-studio/guidance/skills-flexibility-control) | partial | unverified | unverified | partial: by iteration | unverified | unverified |

### Scenario walk

| Scenario | [SkillForge](https://github.com/tripleyak/SkillForge) alone | [superpowers](https://github.com/obra/superpowers) alone | The blend |
|---|---|---|---|
| A small new skill (common use) | Works, with a router, a generation subagent and lint around a short text | Works, but every requirement ends as text | Baseline, a few rows, a short text |
| Redesign one part of an overgrown skill (common use) | Improves a skill by testing old against new; doesn't ask what to move out of the text | Fails the "delete and start over" rule for text already in use | The rows show which requirements are prose, and which form each could take |
| After a failed eval: add, move or delete (common use) | "Tighten instructions" or add a script (`iteration-guide.md`); no deletion | Picks a wording; no other form | Kind of failure, then form, then the deletion test. [What agents follow](../wiki/what-agents-follow.md) already sorts the failures |
| A repo that can't install hooks | Works | Works | Works; each form has a version without hooks |
| A newer model | Re-runs the skill's evals | Re-runs the scenarios | The same, and the deletion test on rules whose recorded failure no longer appears |
| A newer version of a source | A new install | A new install | Nothing arrives by itself: the text is copied, so the note has a refresh trigger |

## Near-fits and gaps

### Near-fit classes

| Class (the hard criteria its members fail) | Member | Verified | After the reading |
|---|---|---|---|
| H2 | [skill-skill](https://github.com/wyc79/skill-skill) | yes | verified near-fit |

### Gaps and routes

"One choice over five forms" means N1 as a whole.

| Candidate | Gap | Class of gap | Addition point or evidence | Size | Routes open (size by each) | Recommended |
|---|---|---|---|---|---|---|
| [skill-skill](https://github.com/wyc79/skill-skill) | H2: a pre-commit hook in step 5 | additive | `skill-skill/SKILL.md:105`, reached from outside by an instruction to leave the step out; undocumented | small | wrap (small), contribute upstream (small) | wrap |
| [SkillForge](https://github.com/tripleyak/SkillForge) | One choice over five forms | additive | The template's two sections on form and scripts (`references/specification-template.md:20-25,33-34`), filled in from outside by a page that adds the other forms; undocumented | small | wrap (small), contribute upstream (medium) | wrap |
| [SkillForge](https://github.com/tripleyak/SkillForge) | N2: no deletion test (a search of `SKILL.md` and `references/` for "delet", "prune" and "ablat" found nothing) | additive | A step after its iteration guide, called from outside; undocumented | small | wrap (small), contribute upstream (small) | wrap |
| [superpowers](https://github.com/obra/superpowers) | One choice over five forms | additive | The table at `skills/writing-skills/SKILL.md:252-257`, preceded from outside by a page that settles whether the requirement should be text; undocumented | small | wrap (small), contribute upstream (small) | wrap |
| [skill-rails](https://github.com/nanomia-ai/skill-rails) | One choice over five forms | additive | `skills/skill-rails/SKILL.md:58-66`, extended from outside; undocumented | small | wrap (small), contribute upstream (small) | wrap |
| [melodic](https://github.com/melodic-software/claude-code-plugins) | One choice over five forms, at design time | additive | `skill-criteria.md:104` and the ladder's README, joined from outside; undocumented | small | wrap (small), contribute upstream (medium) | wrap |
| [skill-rails](https://github.com/nanomia-ai/skill-rails), [melodic](https://github.com/melodic-software/claude-code-plugins), [Anthropic skill-creator](https://github.com/anthropics/skills) and the other finalists | Their remaining gaps | not classified: the reason against each was already given | – | – | – | – |

### Upstream receptiveness

None: a page outside the candidate can close each gap that was classified.

### Gap comparison

The custom piece is medium, so building it was compared with extending each finalist.

| Finalist | What the custom page would duplicate of it | Why it isn't the better base |
|---|---|---|
| [SkillForge](https://github.com/tripleyak/SkillForge) | Nothing it takes: the gate and template are adapted, not written again | In the blend. The page is kept apart because the two wraps together are as large as the page, and would carry a router, a skill index, an advisor and a second eval runner that repeat LID's phases and `claude plugin eval` |
| [superpowers](https://github.com/obra/superpowers) | Nothing it takes | In the blend. Its subject is the wording of text, while the page decides whether a requirement should be text at all, which comes earlier |
| [skill-rails](https://github.com/nanomia-ai/skill-rails) | Its script test, in a sentence | Using it as it ships means its source package, build and Node; the text alone covers one of the five choices |
| [melodic](https://github.com/melodic-software/claude-code-plugins) | Its order of forms and its deletion rule, in brief | Its pages lean on a dozen of its own plugins and checks, and its ladder's first tier, changing the codebase, isn't a choice a skill author has |
| [ai-forge](https://github.com/robcsaszar/ai-forge), [authoring-skills](https://github.com/JanVilimek/authoring-skills), [skill-conductor](https://github.com/smixs/skill-conductor), [skill-skill](https://github.com/wyc79/skill-skill), [adlc-team-skills](https://github.com/tikalk/adlc-team-skills), [Anthropic skill-creator](https://github.com/anthropics/skills), [OpenAI skill-creator](https://github.com/openai/skills), [nyosegawa](https://github.com/nyosegawa/skills) | A part already taken from a source above | Each has the same gap in N1 as [SkillForge](https://github.com/tripleyak/SkillForge) and covers no more of N2 to N4, so choosing the first two is the reason against these |
| [mattpocock](https://github.com/mattpocock/skills), [skill-loop](https://github.com/Loveacup/skill-loop), [mothergod](https://github.com/bugabinga/mothergod), [yamt](https://github.com/web-dev-sam/yamt), [ablation](https://github.com/TheRealBillSiegler/ablation), [ablate-ai-layer](https://github.com/coleam00/skills), [eliminate-no-op](https://github.com/pat-lewczuk/skills) | The deletion test | They work on text that exists, so N4 would have to come from the blend's other parts anyway |

`claude plugin eval` has no gap to close: the blend uses it only for N3. The candidates listed under "Could not verify" weren't compared.

## Limitations checked in source

Verified:
- [SkillForge](https://github.com/tripleyak/SkillForge) has no word on always-loaded rules or on deleting one: *verified in source*, by a search of `SKILL.md` and all of `references/` at 4fc8bb4 for "always loaded", "CLAUDE.md", "AGENTS.md", "delet", "prune" and "ablat", which found nothing.
- [superpowers](https://github.com/obra/superpowers)' failure table offers only kinds of text: *verified in source* (`skills/writing-skills/SKILL.md:252-257` at 522986d). Its wording tests ran one model with five runs per wording, and the scripts that ran them aren't in the repo (`docs/superpowers/specs/2026-06-10-positive-instruction-redesign-design.md:6-33,125-178`).
- [Anthropic's skill-creator](https://github.com/anthropics/skills) writes test prompts after the draft: *verified in source* (`skills/skill-creator/SKILL.md:141-143` at 719bc4d).
- [skill-skill](https://github.com/wyc79/skill-skill) wires a pre-commit hook into the repos it creates: *verified in source* (`skill-skill/SKILL.md:105` at 8f70212). Its result of +0.300 over no skill comes from its own 15 scenarios, with one run each without the skill, and under checks changed after the results were seen (`evals/results/summary.md`).
- [ablation](https://github.com/TheRealBillSiegler/ablation) says a null result never authorizes deletion: *verified in source* (`skills/ablation/SKILL.md:46` at 46656b9).
- The license of each candidate that has a commit in the candidates table was compared whole with the standard text.

Could not verify:
- The full behaviour of [skillskit](https://github.com/Paldom/skillskit), [placebo](https://github.com/Tuleeeee/placebo), [cultivar](https://github.com/pinecone-io/cultivar), [SkillEvaluator](https://github.com/NVIDIA/SkillEvaluator), [skill-harness](https://github.com/MrBinnacle/skill-harness), [skill-creator-plus](https://github.com/robonuggets/skill-creator-plus), [skill-eval-harness](https://github.com/adewale/skill-eval-harness) and [deadweight](https://github.com/0xDarkMatter/claude-mods): they were read only in part.
- The licenses of the vendor guides ([Anthropic](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices), [agentskills.io](https://agentskills.io/skill-creation/best-practices), [Copilot Studio](https://learn.microsoft.com/en-us/microsoft-copilot-studio/guidance/skills-flexibility-control)).
- `skillval` (dungle-scrubs), a tool that removes one rule at a time: a web result lists it, but GitHub answered 404 three times on 2026-12-25. No link found.
- arXiv's keyword search stopped at a rate limit in the second round. OpenAlex, its substitute, was searched in all four.

## Papers

Most of these ran other models than the ones used here, and most are preprints. "Abstract" in a claim means that the number is the abstract's.

| Paper | Read state | Evidence strength | Review status | Class | Claim (tag) |
|---|---|---|---|---|---|
| [Where should a rule live? Prose, skills, hooks and graphs in a coding agent](https://zenodo.org/records/24248575) ([DOI](https://doi.org/10.5281/zenodo.24248574)) | read in part (all but the start of section 5) | experiment | unreviewed report | borrow ideas | On a short complete procedure, prose passed 40 of 40. On Haiku, a stop gate (a hook) reached 40 of 40 where the skill had 29 and plain prose 39; in a second run, rewording the one failing step took the skill from 25 to 38. A standing rule held equally well in an always-loaded file and in a skill of its own, and failed (4 of 40) in a skill that also held another procedure (paper-reported) |
| [Agent Skill Evolution](https://arxiv.org/abs/2610.04832) | read in part (sections 1-3, 5, 7.2, 8) | experiment | preprint | borrow ideas | An added rule raised the required action by 0.23, mainly when it named a new command or path. Revisions to only the prose or examples around a rule hardly changed compliance with it (0.017, on four small models). Deleting a rule loses about three quarters of what adding it gains (paper-reported) |
| [SkillsBench](https://arxiv.org/abs/2602.12670) | read in part (abstract, sections 5-6, appendix F) | experiment | preprint | borrow ideas | Human-written skills gained 16.6 points; ones that the agent wrote with Anthropic's skill-creator fell 8.1 to 11.5 below no skill. Very long skills gained 0.7, on only five tasks. In the ten tasks that gained most, a runnable script is one of five patterns found, with two tasks named for it (paper-reported) |
| [SWE-Skills-Bench](https://arxiv.org/abs/2603.15401) | read in part (abstract, sections 1, 3-4.2) | experiment | preprint | borrow ideas | 92 of 98 public skills had no detectable effect; the four that helped supplied a procedure the agent would have left out (paper-reported) |
| [Beyond Gain: Measuring Skill Internalization](https://arxiv.org/abs/2610.32322) | read in part (abstract, sections 1-3) | experiment | preprint | borrow ideas | No gain can mean that the skill isn't needed, or that the task fails with and without it. Retire on a high score without the skill (paper-reported) |
| [What Does Skill Lift Actually Measure?](https://arxiv.org/abs/2611.33943) | read in part (all but the references and part of a table) | observational study | preprint | borrow ideas | Over 18 configurations, three trials each per condition detect only task losses above about 24 points; ten each, about 13 (paper-reported) |
| [What Makes an Agent Skill Effective?](https://arxiv.org/abs/2612.12725) | read in part (sections 1-5.2) | experiment | preprint | borrow ideas | Removing any one section cost at most 6.9 points, not distinguishable from zero. Examples took over a quarter of the text for 1.4 points (paper-reported) |
| [Shortening agent skills leaves LLM agent cost unchanged](https://arxiv.org/abs/2607.03048) | read in full | experiment | preprint | borrow ideas | Cutting skills by 22 to 54% left the cost of a run the same or slightly higher. Keeping original sentences scored 1.7 points higher; rewriting by a model scored lower, not significantly (paper-reported) |
| [Agent Skills Can Be Harmful](https://arxiv.org/abs/2608.11888) | read in part (abstract, sections I, III-VI) | observational study | preprint | borrow ideas | Of 46 cases of wasted context, 43 came from the skill's body. 62.6% of efficiency losses came from too much procedure (paper-reported) |
| [Why Does CLAUDE.md Keep Growing?](https://arxiv.org/abs/2608.11095) | read in part (abstract, sections 1-4, 6, Limitations, appendices B.6 and C) | observational study | preprint | borrow ideas | Instruction files grow 226% over their life. With notes that a model wrote from history (why each rule exists, what happened to it since, what to do next), pruning removed 17.1% of instructions against 6.0%, on 11 repos with one run each. Skill files aren't covered (paper-reported) |
| [Guardrails Beat Guidance](https://arxiv.org/abs/2604.11088) | read in part (abstract, sections 1-3, 5-6.4) | weak experiment | preprint | borrow ideas | The three rules that helped were prohibitions, and the four that hurt were positive directives. Random rules did as well as chosen ones. The abstract claims more than the tests support (paper-reported) |
| [Signal or Noise? Agent Skills in Web Development](https://arxiv.org/abs/2608.23067) | read in part (abstract, sections 1, 3, 4) | experiment | preprint | borrow ideas | Only anti-patterns had a reliable effect, in a comparison of five pairs chosen because the skill helped. Skills loaded every time changed results by -1.3 to -4.2 points (paper-reported) |
| [Cortex: Measurement-Gated Evolution and Pruning](https://arxiv.org/abs/2610.14216) | read in part (sections 1, 3.1-3.6, 5.1-5.3) | experiment | preprint | borrow ideas | Deleting needs the same test as adding, and an item that never fired is unmeasured, not idle. On a real repo, pruning was right for two of four planted items (paper-reported) |
| [Do Agents Need Optimized Skills?](https://arxiv.org/abs/2612.08318) | read in part (main text) | weak experiment | preprint | borrow ideas | On four tasks, one plain rewrite passed 28 of 30, agentic optimizers 16, and no skill 29 (paper-reported) |
| [Skill Issue: Optimizing Repository SKILLs](https://arxiv.org/abs/2609.12742) | read in part (abstract, sections 1, 4, 6, 7) | experiment | preprint | borrow ideas | Gains from automatic optimizers weren't separable from the agent's own variance (paper-reported) |
| [Authoring Agent Skills: A Software-Engineering Approach](https://arxiv.org/abs/2607.25032) | read in part (sections 1-12, parts skimmed) | untested proposal | preprint | borrow ideas | Choose the mechanism by who decides that it runs and what it guarantees; write the evals first and the least text that passes (paper-reported) |
| [SkillReducer](https://arxiv.org/abs/2603.29919) | read in part (abstract, section V) | experiment | preprint | borrow ideas | Bodies cut by 39% scored no worse in 86% of cases, as judged by a model. Sorting the content before cutting kept more (paper-reported) |
| [From Anatomy to Smells](https://arxiv.org/abs/2607.01456) | read in part (abstract, sections III-V) | observational study | preprint | borrow ideas | 26 kinds of flaw taken from 29 guides; 66% of skills lack a helpful script. Whether the flaws hurt is left open (paper-reported) |
| [A Single Rewrite Suffices](https://arxiv.org/abs/2606.30775) | read in part (extracts of sections 1-5) | experiment | preprint | borrow ideas | One rewrite of a description from its wrong and missed triggers did as well as many rounds (paper-reported) |
| [Do LLM-Generated Skills Make Better AI Data Scientists?](https://arxiv.org/abs/2607.07504) | read in part (abstract, sections 1-3.3, 4.3-6) | experiment | preprint | borrow ideas | No generated skill, whole or cut, beat no skill (paper-reported) |
| [The Regression Tax](https://arxiv.org/abs/2607.22520) | read in part (abstract, sections 1, 3-5, 7) | experiment | preprint | borrow ideas | Losses offset 59% of the gains from skills, and the best skills win by losing less. Skills made with Anthropic's and OpenAI's skill-creators gained reliably on one of six combinations of agent and benchmark. One run per task (paper-reported) |
| [SkillScriptBench](https://arxiv.org/abs/2610.04008) | read in part (abstract, sections 1-4) | experiment | preprint | borrow ideas | A documented command and its script fail separately, so check both by running the command as written (paper-reported) |
| [An Empirical Study of Agent Skills' Downstream Utility](https://arxiv.org/abs/2610.08875) | read in part (sections 1-7, most of 2 excepted) | experiment | preprint | borrow ideas | On 32 of 87 tasks the same skills help some configurations and hurt others. Naming a stage's objective or what it depends on beat giving the order alone by 2.4 to 5.7 points. Its 17 authoring practices are associations, not tested one by one (paper-reported) |
| [When Skill Libraries Help Coding Agents](https://arxiv.org/abs/2612.26833) | read in full | experiment | preprint | borrow ideas | superpowers' library gained 12.8 points on SWE-bench Verified in one setting; of 54 settings over three libraries, nine gained significantly, all on that benchmark. One added cross-reference raised adherence from 32 to 86%, but the share of tasks solved by only 1.8 points, not significant. Listing the task's requirements and tracking them through verification gained 11.3 points on one benchmark and 0.2 on another (paper-reported) |
| [Certifying That an Agent Skill Helps](https://arxiv.org/abs/2611.40028) | read in part (sections 1, 7.1-7.3, 7.6, 8; extracts of 3-6) | experiment | preprint | borrow ideas | Ten paired runs never passed its test. At 80% power, a 16.6-point gain needs 55 pairs and a 10-point one 137. Comparing with a baseline stored from an older model admits most useless skills, so both arms run together (paper-reported) |
| [SkillEval](https://arxiv.org/abs/2608.06891) | read in part (sections 1-5, limitations, appendix A) | weak experiment | preprint | borrow ideas | Scores computed from the text alone correlate with gain (r about 0.78), but some of the skills compared had been weakened on purpose (paper-reported) |
| [Making Agents More Consistent](https://arxiv.org/abs/2609.25299) | read in full | experiment | preprint | borrow ideas | Scripts taken from an agent's history gave the same output on all 456 inputs they served, with 14 to 56% fewer tokens, wrong answers included. Of inputs admitted near a script's boundary, 26% came out wrong (paper-reported) |
| [What Should a Skill Remember?](https://arxiv.org/abs/2606.09421) | abstract only | experiment | preprint | borrow ideas | Abstract: a shorter skill can cost more to run; keep commands, workflow and rules (paper-reported) |
| [On Randomness in Agentic Evals](https://arxiv.org/abs/2602.07150) | abstract only | experiment | preprint | borrow ideas | Abstract: scores from one run vary by 2.2 to 6.0 points (paper-reported) |
| [What Keeps Agent Skills from Being Reusable?](https://arxiv.org/abs/2608.08453) | abstract only | observational study | preprint | reject | Abstract: 91.8% of 138,133 skill files break some rule of the format (paper-reported) |
| [A Framework for Evaluating Agentic Skills at Scale](https://arxiv.org/abs/2606.17819) | abstract only | experiment | preprint | reject | Abstract: evaluates 500 skills with and without the skill (paper-reported) |
| [What Is a Skill Worth?](https://arxiv.org/abs/2608.04562) | abstract only | experiment | preprint | borrow ideas | Abstract: values parts of a skill by deleting them and padding to the same length (paper-reported) |
| [How Feedback-Free Self-Evolution Reshapes Agent Skills](https://arxiv.org/abs/2611.25534) | abstract only | experiment | preprint | borrow ideas | Abstract: 30 rounds of unguided rewriting cost 15 points (paper-reported) |
| [SkillRevise](https://arxiv.org/abs/2606.01139) ([DOI](https://doi.org/10.18653/2026.findings-emnlp.991)) | abstract only | experiment | peer-reviewed | borrow ideas | Abstract: revising from run traces raised SkillsBench from 36.05 to 61.63% (paper-reported) |
| [SkillAxe](https://arxiv.org/abs/2606.10546) | abstract only | experiment | preprint | borrow ideas | Abstract: skills written by a model gained nothing before revision (paper-reported) |
| [AEVAL](https://arxiv.org/abs/2607.16345) | abstract only | untested proposal | preprint | reject | Abstract: runs an evaluation in CI for each skill change (paper-reported) |
| [Are Production Cloud Skills Adequately Tested?](https://arxiv.org/abs/2607.22015) | abstract only | observational study | preprint | borrow ideas | Abstract: maps each obligation of a skill to its test cases (paper-reported) |
| [Better, Faster, Stronger](https://arxiv.org/abs/2608.11338) | abstract only | experiment | preprint | borrow ideas | Abstract: skills held as programs cut cost most, in environments other than coding (paper-reported) |
| [Where Natural Language Ends in Agents](https://arxiv.org/abs/2610.24723) | abstract only | experiment | preprint | borrow ideas | Abstract: runs the order between skills as a program and leaves each skill as prose (paper-reported) |
| [Report: Progressive Disclosure of Agent Skills](https://arxiv.org/abs/2609.35692) | abstract only | experiment | preprint | borrow ideas | Abstract: loading in stages helps an agent find a skill, slightly more slowly (paper-reported) |
| [Is Progressive Disclosure All You Need?](https://arxiv.org/abs/2607.17598) | abstract only | experiment | preprint | borrow ideas | Abstract: one level of files to open is enough, for questions about documents (paper-reported) |
| [Skill Blocks](https://arxiv.org/abs/2608.14943) | abstract only | experiment | preprint | reject | Abstract: loading by block cut input by 27.4 to 73%; needs a harness that does so (paper-reported) |
| [Reading More, Finding Less](https://doi.org/10.5281/zenodo.21938412) | abstract only | experiment | unreviewed report | borrow ideas | Abstract: agents given an index found 52.0% against 80.4% with a text search (paper-reported) |
| [DEFT: a Metamodel for Agentic Skills](https://arxiv.org/abs/2612.35818) | abstract only | experiment | preprint | borrow ideas | Abstract: typed sections and contracts between steps let a checker reject all 311 planted faults (paper-reported) |
| [PACE](https://arxiv.org/abs/2606.08106) | abstract only | experiment | preprint | borrow ideas | Abstract: "keep it if the score went up" accepts 30 to 42% false edits, on very small models (paper-reported) |
| [Curating Always-Loaded Context](https://arxiv.org/abs/2610.11007) | abstract only | untested proposal | preprint | borrow ideas | Abstract: rules that each help alone can do harm together, and deleting ignored ones can remove helpful ones (paper-reported) |
| [The Blind Curator](https://arxiv.org/abs/2607.07436) | abstract only | experiment | preprint | borrow ideas | Abstract: a judge that passes failures hides which skills to retire (paper-reported) |
| [Not All Skills Help](https://arxiv.org/abs/2606.15390) | abstract only | experiment | preprint | borrow ideas | Abstract: help on some tasks and harm on others cancel in the average (paper-reported) |
| [Library Drift](https://arxiv.org/abs/2605.19576) | abstract only | experiment | preprint | reject | Abstract: retiring skills by outcome raised held-out results; about libraries that grow by themselves (paper-reported) |
| [AI Cannot Review What Humans Catch](https://arxiv.org/abs/2611.18582) | abstract only | observational study | preprint | borrow ideas | Abstract: agents found 1.3 to 3.9% of the concerns people raised on instruction files, missing whether a rule was needed (paper-reported) |
| [SkillLens](https://arxiv.org/abs/2611.28706) | abstract only | experiment | preprint | reject | Abstract: a tool that links skill changes to changed cases was easier to use, with 20 people (paper-reported) |
| [When Skills Don't Help](https://arxiv.org/abs/2605.20023) | abstract only | weak experiment | preprint | borrow ideas | Abstract: skills add little where tools already return strict feedback (paper-reported) |
| [Skill Transfer](https://arxiv.org/abs/2611.18624) | abstract only | experiment | preprint | borrow ideas | Abstract: weaker models need explicit steps (paper-reported) |
| [Understanding and Characterizing Anti-Patterns in Agent Skills](https://orbilu.uni.lu/handle/10993/69400) | abstract only | observational study | preprint | borrow ideas | Abstract: 359 cases in eight kinds (paper-reported) |

## Worth retrieving manually

None: the full text of each abstract-only arXiv paper is free on arXiv. The verdict rests on papers read in part or in full.

## Coverage ledger

Keys were set for OpenAlex and Semantic Scholar, so those routes ran with them.

| Route | State | Queries or reason | Setup |
|---|---|---|---|
| The stack itself | searched | "skill authoring", "skill eval" in Claude Code's skills and plugin eval docs, and in this repo's skills and `evals/README.md` | — |
| Earlier notes and decisions | searched | "writing-skills", "skill-creator", "doctrine", and the names of the leading candidates across `docs/` and `backlog/` | — |
| GitHub repository search | searched | 18 queries, each by stars and by date, such as "skill authoring", "skill creator", "agent skill eval", "SKILL.md optimizer". Five more in round 5 went out as exact phrases by mistake (see [Snowball rounds](#snowball-rounds)) | — |
| GitHub topics, GitHub topics for agent skills | searched | agent-skill, claude-skill, skill-creator, skill-eval; searches of `topic:agent-skills`, `topic:claude-skills`, `topic:skill-authoring`, `topic:skill-evaluation` | — |
| GitHub code search | searched | Four queries, such as "prose is the last" skill, "enforcement ladder" skill prose hook script | — |
| GitLab search | searched | "agent skill", "skill-creator", "skill eval", "writing-skills" | — |
| Codeberg search | excluded | Blocks scripted clients; the web search aimed at it found nothing | — |
| npm | searched | "agent skill authoring", "skill.md eval", "claude skill lint", "agent skills eval", "skill token budget prune" | — |
| PyPI | searched | A local index of names, for skill with author, create or eval; the filtered list was cut at 190 lines | — |
| crates.io | searched | "agent skill", "skill.md", "skill lint", "skill eval" | — |
| Homebrew formulae | searched | "skill" and "coding agent" in the formula list's names and descriptions: none is for authors | — |
| Awesome lists, Awesome lists for agent skills | searched | Eight lists, among them ComposioHQ, travisvn, VoltAgent, heilcheng and BehiSecc; they mostly point to skill-creator and superpowers | — |
| Skill directories | searched | skills.sh, eight queries such as "skill creator" and "prune instructions"; the results of the last two went unread | — |
| Claude Code plugin marketplaces, Anthropic's skills repo | searched | "skill", "eval", "authoring"; the marketplace list was cut at 70 entries | — |
| aitoolnet.com | searched | "skill" and "agent-skill" in its page names; six pages opened, without usable text | — |
| General web search | searched | 24 queries, such as "script vs instructions in SKILL.md", "eval-driven skill development baseline", "skill ablation load-bearing redundant" | — |
| arXiv | searched | 13 queries answered in rounds 1 and 2, such as `all:"agent skills" AND all:authoring`; a rate limit stopped the rest | — |
| OpenAlex | searched | 14 keyword queries in rounds 1 to 4, plus citations, references and related works of the seeds | set |
| Semantic Scholar | searched | Recommendations from seven seed papers | set |
| OpenAIRE | searched | Four queries, such as "agent skills authoring" | — |
| papers.cool | searched | Four queries, such as "agent skill authoring scripts versus prose" | — |
| Hugging Face papers | searched | 20 queries, such as "agent skill authoring" and "pruning agent instructions context files" | — |
| Zenodo | excluded | No paper's code or data was needed; the one report hosted there was read | — |
| Hosted services | excluded | H2 rules one out | — |
| alternativeto.net | excluded | It lists end-user applications, not authoring methods | — |
| LibHunt, ecosyste.ms, Cross-language equivalents | excluded | The candidates are Markdown, not libraries with equivalents | — |
| PyPI's BigQuery table, libraries.io, lib.rs, Language registries, nixpkgs, AUR | excluded | No language or packaging need: a method is text | — |
| MCP Registry, PulseMCP | excluded | No MCP server is needed | — |
| Crossref, Europe PMC, Venue program pages | excluded | The subject is language-model agents, which the routes above index, and no venue is named | — |

## Snowball rounds

| Round | Serious candidates added |
|---|---|
| 1 | [SkillForge](https://github.com/tripleyak/SkillForge), [ai-forge](https://github.com/robcsaszar/ai-forge), [skillskit](https://github.com/Paldom/skillskit), [skill-conductor](https://github.com/smixs/skill-conductor), [skill-loop](https://github.com/Loveacup/skill-loop), [skill-eval-harness](https://github.com/adewale/skill-eval-harness), [skill-skill](https://github.com/wyc79/skill-skill), [nyosegawa](https://github.com/nyosegawa/skills), [OpenAI skill-creator](https://github.com/openai/skills), [ablate-ai-layer](https://github.com/coleam00/skills), [skill-creator-plus](https://github.com/robonuggets/skill-creator-plus), [placebo](https://github.com/Tuleeeee/placebo) |
| 2 | [melodic](https://github.com/melodic-software/claude-code-plugins), [deadweight](https://github.com/0xDarkMatter/claude-mods), [ablation](https://github.com/TheRealBillSiegler/ablation), [mothergod](https://github.com/bugabinga/mothergod), [yamt](https://github.com/web-dev-sam/yamt), [eliminate-no-op](https://github.com/pat-lewczuk/skills) |
| 3 | [skill-rails](https://github.com/nanomia-ai/skill-rails), [authoring-skills](https://github.com/JanVilimek/authoring-skills), [mattpocock](https://github.com/mattpocock/skills) |
| 4 (web and papers) | [adlc-team-skills](https://github.com/tikalk/adlc-team-skills), [Copilot Studio's guide](https://learn.microsoft.com/en-us/microsoft-copilot-studio/guidance/skills-flexibility-control), [skill-harness](https://github.com/MrBinnacle/skill-harness), [cultivar](https://github.com/pinecone-io/cultivar), [SkillEvaluator](https://github.com/NVIDIA/SkillEvaluator), [skill-optimizer](https://github.com/mcollina/skills) |
| 5 (GitHub only) | Not a valid round: its five queries were sent as exact phrases, and four returned nothing. The one match, [agent-deja-vu](https://github.com/bm1549/agent-deja-vu), has no license |

The search stopped on time, not because it ran dry: round 4 still found candidates. Sent again on 2026-12-29 as separate words, one of round 5's queries lists six tools for pruning or maintaining instructions that weren't read: [SprigAgent](https://github.com/Jacks-stack976/SprigAgent), [prompt-prune](https://github.com/shouvikkkk/prompt-prune), [skill-chunk-audit](https://github.com/manuelpaulo/skill-chunk-audit), [prunely](https://github.com/georgianastasov/prunely), [RusticStack/skills](https://github.com/RusticStack/skills) and [agent-rules-maintenance](https://github.com/RainYutian-5/agent-rules-maintenance). They bear on part 7, the deletion rule. Later finds were mostly runners and versions of methods already seen. Listed but not read: `SkillCompass`, `agent-evaluation` (alebgl77), `lintlang` and `upskill` (Hugging Face), all tools for finished skills.

## Open design questions

| Question | Candidate or custom piece, and the cost it bears on | Options seen | What would settle it | Design work that will decide it |
|---|---|---|---|---|
| Where the method lives | The custom page: its size as text that must be loaded | A wiki page; a rule for this repo; a shipped skill | Who has to reach it, and when | AD-552 |
| Where a requirement's form is written | The custom page and [SkillForge](https://github.com/tripleyak/SkillForge)'s template: how much of the template repeats an LLD | A column beside the EARS lines; a table in the LLD; a separate design record | A trial on one slice | AD-552 |
| How a few cheap runs are made | [superpowers](https://github.com/obra/superpowers)' micro-test and [`claude plugin eval`](https://code.claude.com/docs/en/plugin-evals): the cost of each early check | Eval cases; single fresh subagents | A trial of both on one requirement | AD-552 |

## Refresh trigger

When AD-552's first trial ends, or on 2027-06-25, whichever comes first. An earlier trigger: a test that compares skills made with SkillForge or superpowers' writing-skills against skills made another way, on tasks the method's author didn't write.
