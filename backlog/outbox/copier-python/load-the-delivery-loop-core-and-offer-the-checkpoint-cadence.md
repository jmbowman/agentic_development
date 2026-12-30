---
title: Load the delivery-loop core in rendered repos and offer the checkpoint cadence
status: To Do
assignee: []
created_date: '2026-12-10'
labels:
- loose-end
references:
- https://github.com/jmbowman/agentic_development/blob/main/docs/decisions/process-component.md
- https://github.com/jmbowman/agentic_development/blob/main/docs/decisions/checkpoint-cadence.md
- https://github.com/jmbowman/agentic_development/blob/main/docs/high-level-design.md
priority: high
type: feature
performer: agent
agent_tier: strong
effort: M
priority_set_by: agent
external_blockers:
- github.com/jmbowman/agentic_development#AD-486
- github.com/jmbowman/agentic_development#AD-484
- github.com/jmbowman/agentic_development#AD-485
- github.com/jmbowman/agentic_development#AD-492
- github.com/jmbowman/agentic_development#AD-544
sessions:
- agent: claude-code
  id: 55762320-b9ff-4b7d-9688-1e4c795eda1a
  role: created
  date: '2026-12-10'
target: github.com/jmbowman/copier-python
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
agentic_development ships its development process (checkpoint cadences, review loops, commit drafting, the backlog rule) as one skill in its skills package, `delivery-loop`. The skill holds an always-loaded core: a folder of rule files, one rule per file, inside the skill's own directory, which `apm install --frozen` already deploys with the skill into `.config/copier-python/.claude/skills/delivery-loop/`. Rendered repos load it through one template-owned directory link under `.claude/rules/`. The reasoning is in agentic_development's docs/decisions/process-component.md (Questions 2, 3 and 5). The template's part:
- **The links.** For each template skill that ships a `rules/` folder, render `.claude/rules/<name>` → `../../.config/copier-python/.claude/skills/<name>/rules` beside the skill links. Two skills ship one: `delivery-loop` (the core) and `prior-art-search` (`trigger.md`, a short rule on when to run the skill, since agents often pass over a skill they know only by its description). Have the `skill-links` check report a dangling link under `.claude/rules/`, and an installed template skill whose `rules/` folder has no link, so a release that gives another skill a rule shows on the apm bump PR. What this draft says below about the core's target and overrides holds for every such folder.
- **Keep the target readable.** The `skills` task, which `check` (through `skill-links`) and the cloud SessionStart hook both run, today deletes `.claude` under the config folder before installing. Make it skip a tree that already matches the lock, or install aside and swap the two trees in one atomic exchange (`renameat2` with `RENAME_EXCHANGE` on Linux), so the core's target never disappears while a session may read it. agentic_development's AD-492 found that a reader polling through the link failed no reads with the exchange, but failed reads with delete-then-install and with two renames. Skip a matching tree on every platform. Where the tree must change and the platform has no exchange (macOS has `renamex_np` with `RENAME_SWAP`, untested), write the new tree aside and use two renames, accepting a short gap. Locally, a session picked up a changed rule target at launch, after `/clear` and after compaction, and not on a later turn without tool use; a turn with tool use, such as the one that runs `check`, wasn't tested.
- **No cloud print.** The cloud SessionStart hook keeps installing the skills synchronously, and doesn't print the core. agentic_development's cloud test (AD-485) found that on Claude Code 2.1.345 a cloud session loads the core from disk once the hook has installed it, at the first prompt and after `/clear` and compaction, so a print was a second copy on each source; its `delivery-loop` leaf (AD-486) therefore sets no print. A resumed session wasn't tested.
- **Overrides.** A repo keeps its own form of one shared rule by listing that rule's file in `claudeMdExcludes` in its own `.claude/settings.json`. Have the `skill-links` check fail on a `claudeMdExcludes` entry that names a path under `.claude/rules/`, or under a rule link's target, and matches no file, so a release that renames a rule file stops in CI in exactly the consumers that override it.
- **Task tracker links.** Nothing to add here: the draft on links for the three new skills links the task tracker, with the other two, on the apm bump PR. The core's backlog rule names that skill, applying where the repo has it.
- **Ignores.** Ignore the paths the shipped rules write to: `commit-message.md`, and `tmp/review-waves/`, the scratch folder for review waves and decision logs.
- **`checkpoint_cadence`.** Add a copier question with four answers, named as the core's `rules/cadence.md` names them: every-phase (the default), three checkpoints, and two experiments for greenfield repos, delivery only and none. Its help text states each answer's mechanism, every phase's included: the developer inspects each design phase (HLD check, LLD, specs, edge audit) at a stop, as LID does, while a review loop stands in at LID's tests stop and completion sign-off and a delivery checkpoint follows it. It says why the default meets LID's "expressly authorized" even when a render never shows the question: the rendered rule file that names the cadence lands in a commit the developer makes and reviews, so the choice is theirs in the repo's own instructions, and the help text names the two stops the loop stands in for; the risk LID warns about (phase outputs the developer would have inspected go ahead on review loops and logged defaults, and skipped stops are where LID says its workflow most often degrades into a rush); which answers are experiments; and, for any answer but every phase, the two kinds of judgment LID lets go only when told about that kind: a spec fork is settled by the recommended reading and logged (after the intent checkpoint, or where there is none, the spec is updated and the affected tests named), and a hard-to-undo action, or a question with no defensible default that the work can't go on without, still stops the session. For every answer, every phase included, render a small template-owned rule file under `.claude/rules/`, with no `paths` frontmatter so it loads at launch, that names the chosen cadence; the core's `rules/cadence.md` defines what each cadence does and what naming it authorizes. Rendering it for every phase too keeps the core's rule that the repo's choice wins over a cadence named in the developer's user-level instructions. For the delivery only and none answers, also render `docs/review-log/` with a README pointing at the skill's `references/review-log.md`, since a repo trying an experiment keeps a review log.
- **Onboarding.** Add to the onboarding steps a pointer line in the repo's `AGENTS.md` (and in `CLAUDE.md` where LID's block sits there) naming `.claude/rules/` as where shipped rule sets load, so other agents can find them.

Every piece works where a repo's own hooks are forbidden. Done when a rendered repo loads the core and the prior-art search rule locally after `setup`, the checks above run in `check`, and the question renders its rule file.

**Why it matters:** rendered repos get the skills but none of the process around them.

**Why an agent:** template changes specified by a ruled decision.

**Blockers:** agentic_development's `delivery-loop` first slice (AD-486), its prior-art search rule (AD-544), the skills package release that carries them, and both halves of the rule-link test (AD-484 local, AD-485 cloud). A local result that warns, fails or prompts on a dangling rule link sends the route back to agentic_development's developer.

**Filed by:** an agent session in agentic_development, 2026-12-10. The receiving repo sets its id and priority.
<!-- SECTION:DESCRIPTION:END -->
