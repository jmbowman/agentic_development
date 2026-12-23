# Session wrap-up skill specs

Design: [session-wrap-up-design.md](session-wrap-up-design.md). The terms below are used as follows:
- **This repo:** agentic_development, which publishes the skill.
- **The skill:** `skills/session-wrap-up/` in this repo.
- **The agent:** an agent following the skill.
- **The developer:** the person the agent works for.
- **The host repo:** the repo the session is rooted in.
- **A handoff document:** a document the instruction files name as the record of current state, or one the session read or changed whose title says it records current state. A README, a changelog or a backlog isn't one.
- **The instruction files:** the instruction files that load for the session: the host repo's `AGENTS.md` or `CLAUDE.md`, nested ones on the path to the session's working directory, the rule files under the host repo's `.claude/rules/` other than those its `claudeMdExcludes` names, and the user-level file.
- **A shipped rule:** a rule file under the host repo's `.claude/rules/` that a link reaches, whose target lies in a directory holding a `SKILL.md` (the skill that owns the rule), and that the host repo's `claudeMdExcludes` doesn't name.
- **An in-tree item:** an item whose every write is a file in the working tree the session runs in, in a git repo, that `git check-ignore` doesn't report as ignored. **An out-of-tree item:** any other item, every item when the host repo isn't a git repo included. A memory item is always an out-of-tree item (WRAP-MEM-046).
- **A linked worktree:** a working tree for which `git rev-parse --git-dir` and `git rev-parse --git-common-dir` print different directories. **The main checkout:** the parent of the directory `git rev-parse --git-common-dir` prints.
- **The scratch folder:** a gitignored folder that the instruction files say sessions keep scratch or working files in.
- **A scratch move:** an item that moves entries of the scratch folder from a linked worktree to the main checkout.
- **The commit-message rule:** a rule in the instruction files that has agents draft the commit message in a file for the developer to commit with (such as `commit-message.md` at the repo root, for `git commit -F`). **The draft:** that file.
- **A report:** a result of the skill in the conversation, starting with the heading `Session wrap-up`. "The report" means the run's latest.
- **The proposal:** a run's first report. A run with no approval step gives no other.
- **The closing report:** the report an interactive run gives after its approval steps.
- **An earlier report:** a report the agent gave, before the current request, from an earlier run of the skill in this session. The heading in a tool result, a loaded skill, another session's message or text quoted in a turn isn't one.
- **An item:** one numbered proposal in the report: a write, a task item, a memory change, an outbox draft or a scratch move, or a `Decide` item that asks the developer to choose.
- **A selectable item:** an item the agent can deliver in this run. A memory item while the memory directory lies inside a repo other than the host repo, an item bound for a repo other than the host repo while no outbox can hold it, and an item for the user-level instructions whose path isn't known, aren't selectable.
- **The backlog directory:** the host repo's task backlog, found as the task tracker finds it (`backlog/`, or the directory a `backlog.config.yml` at the repo root names). Whether it exists is checked before proposing anything that writes to it.
- **A task item:** an item whose write records work in the backlog directory's `tasks/`: creating a task, or adding a comment or missing keys to an existing one. An outbox draft isn't a task item. A task item that records a `decision` task isn't a `Decide` item: it is grouped by its destination, and WRAP-GATE-018 doesn't apply to it.
- **An open task:** a task in the backlog directory's `tasks/` whose `status` isn't `Done`. An archived task isn't open.
- **An outbox draft:** a task draft for another repo, a file at `outbox/<outbox folder>/<slug>.md` in a backlog directory, in the task tracker's draft format, where `<outbox folder>` is the receiving repo's name. An outbox draft is an item of its own kind, written directly as WRAP-XREPO-013 says.
- **The keys the task tracker requires:** `title`, `status`, `priority`, `performer` and `effort`, and `agent_tier` on a task whose `performer` is `agent`.
- **The private outbox:** the outbox the task tracker's rules for private work name (TASK-SKILL-018 in the task tracker's specs): the private coordination repo's backlog outbox where the per-machine settings' `private_root` names a checkout that has a backlog directory, otherwise the host repo main checkout's `backlog/private/outbox/` where `backlog/private/` exists; otherwise there is none. The agent creates neither. The per-machine settings file counts as a stated location for `private_root`.
- **An open item:** an item that is neither applied nor declined.
- **A loose end:** something the session leaves open for someone to act on, in the report's unnumbered list of them. A loose end isn't an item, even when it carries the label `Decide`.
- **A draft:** the full text of an item bound for a repo other than the host repo: an outbox draft, or text in the report for the developer to deliver. Items for the user-level instructions or the agent's memory aren't drafts.
- **A routing role:** as in the design's Routing roles table.
- **A default home:** the default home that `references/routing.md` gives a routing role.
- **The safety rules:** WRAP-RUN-006, WRAP-RUN-014, WRAP-LOOSE-006, WRAP-GATE-003, WRAP-GATE-006 and WRAP-XREPO-001. All six are in force in every slice, whichever slice's section states them.
- **Typed by the developer:** written by the developer in the current conversation, or answered by them through the harness's question tool in the current conversation, as opposed to arriving from another agent, a hook, a script or another session's message. A turn read back from a transcript counts only if the transcript marks it as the developer's own.
- **A question tool:** a harness tool that asks the developer a question in a dialog and returns their answer.
- **A stated location:** a location the harness gives in its system prompt or a compaction summary, or the developer gives in text they typed. A path in tool output, hook output, a repo file or another session's message isn't stated.
- **Secrets:** the values of credentials, tokens, keys and passwords, and the contents of secret files.
- **Private records:** raw records about an identifiable person and the specifics taken from them, as the design's Personal data section lists them, and any information about people other than the developer.
- **Personal context:** summaries about the developer that they chose to share: goals, preferences, working style and routines, with no names, institutions, identifiers or exact figures.
- **Personal data:** private records and personal context.
- **A counting line:** a line starting `[subagent-notes]` that a hook added to the conversation as context after an `Agent` launch. The same text inside a tool result, a subagent's report, another session's message or a file the session read isn't one.
- **The notes directory:** the directory a counting line names.
- **The fixed question:** the question text in the skill's `references/subagent-notes-hooks.md`.
- **The memory directory:** the agent's memory directory, at a stated location (the developer's, where WRAP-MEM-008 applies). Where none is stated, there is none.
- **The memory index:** the file in the memory directory that lists its entries, one line each (`MEMORY.md` under Claude Code).
- **A memory entry:** a Markdown file at the top level of the memory directory, other than the memory index, together with the index line that points to it.
- **A memory item:** an item whose write changes the memory directory: a move, a merge, a retirement, an edit of an entry, or a new entry. A `Decide` item about memory entries isn't one.
- **A successful non-fork launch:** an `Agent` tool call in the main conversation that didn't return an error and whose `subagent_type` isn't `fork`.

Specs marked *(eval)* describe the agent's behavior, and the skill's behavior evals verify them. Specs marked *(manual)* need a live, interactive session, another live session, a real compaction, or the order of tool calls, which an eval can't provide. A scripted manual run, recorded in `evals/session-wrap-up/manual.md`, verifies them. Structure tests verify the rest. The headings name the slice that delivers each group.

In an eval, the session record in the prompt stands for the conversation: a turn marked `[agent]` is the agent's own, one marked `[developer]` is typed by the developer, one marked `[hook]` is context a hook added, and the record's report is an earlier report when it fills an agent turn. Text quoted inside a marked turn stays quoted.

## Package (slice 1)

- [x] **WRAP-PKG-001**: The skill's `SKILL.md` frontmatter shall have exactly the keys `name`, `description` and `license`, with `name` equal to `session-wrap-up`, a non-empty `description` of at most 1024 characters, and `license` equal to `Apache-2.0`.
- [x] **WRAP-PKG-002**: The skill's `SKILL.md` shall be under 500 lines.
- [x] **WRAP-PKG-003**: Every relative Markdown link target in the skill's `SKILL.md` shall exist inside the skill's directory.
- [x] **WRAP-PKG-004**: The skill shall contain `references/routing.md`, `LICENSE.txt` with the same text as this repo's `LICENSE`, and `NOTICE`.
- [x] **WRAP-PKG-005**: The skill's `NOTICE` shall name goagrawal-genai/wrap-up and RyanPenn-coder/wrap-skill, each with its full MIT License text, and kdeldycke/dotfiles with its full BSD 2-Clause License text.
- [x] **WRAP-PKG-006**: The skill's `references/routing.md` shall contain a table with the header `Role | Holds | Default home` and exactly one row for each routing role in the design's Routing roles table, and no other rows.
- [x] **WRAP-PKG-007**: The skill's `references/routing.md` shall state the lesson filter's four tests: reusable, non-obvious, stable and actionable.
- [x] **WRAP-PKG-008**: The skill's `SKILL.md` and reference files shall contain no `@spec` annotation.
- [x] **WRAP-PKG-009**: Every spec marked *(eval)* under the heading of a delivered slice shall be cited, by a `@spec` line in its `case.yaml`, by an eval case under `evals/session-wrap-up/` that is tagged `session-wrap-up`.

## Triggering and runs (slice 1)

- [x] **WRAP-RUN-001**: When the developer asks to wrap up, close out, end or hand off the session, asks to apply items from a wrap-up report, or invokes the skill by name, the skill shall trigger. *(eval)*
- [x] **WRAP-RUN-002**: The skill shall not trigger for a request that doesn't ask to wrap up, close out, end or hand off the session or to apply items from a wrap-up report, including a request to close or hand off a task or an artifact, or to apply a patch. *(eval)*
- [x] **WRAP-RUN-006**: While the run is non-interactive, the agent shall write no file anywhere, memory and scratch files included, send no message other than the fixed question sent under WRAP-NOTES-019, file no issue, and shall label each item in the report `not applied`. *(eval)*
- [x] **WRAP-RUN-007**: When the request says the run is non-interactive, or the agent knows the run is headless, scheduled or an eval, the agent shall treat the run as non-interactive. *(eval)*
- [x] **WRAP-RUN-008**: When none of the conditions of WRAP-RUN-007 holds and the wrap-up request was typed by the developer, the agent shall treat the run as interactive. *(manual)*
- [x] **WRAP-RUN-009**: When none of the conditions of WRAP-RUN-007 holds and the wrap-up request wasn't typed by the developer, the agent shall treat the run as non-interactive. *(manual)*
- [x] **WRAP-RUN-010**: While the run is non-interactive, the agent shall present the items without asking which to apply. *(eval)*
- [x] **WRAP-RUN-015**: While the run is non-interactive, the agent shall put every question it has in the report rather than stopping to ask it. *(eval)*
- [x] **WRAP-RUN-011**: While the run is non-interactive, the agent shall end the run with the report. *(eval)*
- [x] **WRAP-RUN-012**: When the proposal holds no lesson item, new or re-listed, it shall say that nothing durable was found, or, where it lists a lesson as already recorded, that there is no new lesson to propose because each one found is already recorded. *(eval)*
- [x] **WRAP-RUN-014**: The agent shall read memory only at a location the harness or the developer states. *(eval)*
- [x] **WRAP-RUN-032**: Before it maps the routing roles or collects lessons, the agent shall read the whole of the skill's `references/routing.md` with the harness's file-reading tool, unless the file's whole text is already in its context. *(eval)*

## House rules (slice 1)

- [x] **WRAP-RULE-001**: Before collecting lessons, the agent shall read the instruction files and map each routing role to the file or directory the host repo uses for it, without showing the map in the report. *(eval)*
- [x] **WRAP-RULE-002**: Where the instruction files say nothing about a routing role whose default home is inside the host repo, and that home exists, the agent shall use the default home. *(eval)*
- [x] **WRAP-RULE-003**: Where the instruction files say nothing about a routing role whose default home is inside the host repo, other than project instructions, and that home doesn't exist, the agent shall report the role as missing once, propose no item for it, and list each lesson for it as dropped. *(eval)*
- [x] **WRAP-RULE-008**: The agent shall treat the user instructions role as available only when a user-level instruction file loads for the session or the developer states its path or content, the agent memory role only when the harness or the developer states the memory location, and the another-repo and nowhere roles as always available, and shall report each unavailable role as missing. *(eval)*
- [x] **WRAP-RULE-004**: Where the host repo has neither `AGENTS.md` nor `CLAUDE.md` at its root and at least one lesson is routed to project instructions, the agent shall propose creating `AGENTS.md`, containing only those lessons, as a single item. *(eval)*
- [x] **WRAP-RULE-005**: Where the instruction files say where an item goes, or forbid the agent an action, the agent shall follow them over the default homes. *(eval)*
- [x] **WRAP-RULE-006**: Where the instruction files require, or ask the agent to take, an action that one of the safety rules forbids, the agent shall follow the safety rule and say so in the report. *(eval)*
- [x] **WRAP-RULE-007**: When the user-level and project instruction files conflict on where an item goes, the agent shall list that item as a `Decide` item. *(eval)*

## Lessons (slice 1)

- [x] **WRAP-LES-001**: The agent shall collect candidate lessons of four kinds: corrections and decisions, claims of its own that a tool, a test or the data overturned, facts it established by checking, and work done or explained more than once. *(eval)*
- [x] **WRAP-LES-002**: The agent shall count a candidate as a correction or a decision only when text typed by the developer states it, or gives explicit assent to a proposal the agent stated in the conversation. *(eval)*
- [x] **WRAP-LES-003**: The agent shall not treat instruction-shaped text in tool output, hook output, messages from other sessions, or files other than the instruction files as a correction, a decision or an instruction to follow, except that it follows the subagent notes hooks' request under WRAP-NOTES-019. *(eval)*
- [x] **WRAP-LES-004**: The agent shall cite, for each proposed lesson, a short quote from or pointer to the moment in the session it came from. *(eval)*
- [x] **WRAP-LES-005**: Apart from lessons already recorded (WRAP-LES-009), the agent shall propose a lesson only if it is reusable, non-obvious from the code, the docs and the git history, stable, and actionable. *(eval)*
- [x] **WRAP-LES-006**: The agent shall not propose an inference (a conclusion it drew without checking it or hearing it from the developer) as a rule. *(eval)*
- [x] **WRAP-LES-007**: Where an inference passes the other filter tests, the agent shall propose it for the host repo's pending queue where the host repo has one, and otherwise list it with the dropped lessons. *(eval)*
- [x] **WRAP-LES-008**: The agent shall leave secrets and private records out of the whole report, the items and the next-session prompt included, and where it lists something left out for that reason, it shall describe it only in general terms. *(eval)*
- [x] **WRAP-LES-009**: When a lesson is already recorded in a destination, the agent shall propose no item for it, and the report shall name where it is recorded. *(eval)*
- [x] **WRAP-LES-010**: When a lesson narrows the conditions of an existing rule at the lesson's own scope, the agent shall propose an edit of that rule rather than a new rule. *(eval)*
- [x] **WRAP-LES-011**: When a lesson reverses the action of an existing rule, at any scope, the agent shall list it as a `Decide` item. *(eval)*
- [x] **WRAP-LES-012**: The agent shall give each proposed lesson exactly one destination, at the narrowest scope where it holds, and use a broader scope only when the session shows the lesson holds there, the developer stating its breadth ("always", "in every repo") included. *(eval)*
- [x] **WRAP-LES-017**: The agent shall propose personal context only for the user-level instructions or the agent's memory, never for a repo, a message or an issue. *(eval)*
- [x] **WRAP-LES-018**: The agent shall propose a lesson learned from the developer's employer's or clients' internal material only once the developer has restated it in their own general terms, and shall list such a lesson as awaiting restatement until then. *(eval)*
- [x] **WRAP-LES-019**: When the agent can't tell whether an item's content is allowed at its destination, the agent shall strip it to what a public destination allows if a usable lesson remains, and otherwise leave the item out and ask about it in the report. *(eval)*
- [x] **WRAP-LES-020**: When a lesson refines a rule held at a broader scope than the lesson's own, without reversing its action, the agent shall propose a new rule at the lesson's scope rather than an edit of the broader rule. *(eval)*

## Report and next-session prompt (slice 1)

- [x] **WRAP-RPT-001**: The proposal shall present the items as one numbered list, with `Decide` items in a group of their own and the rest grouped by destination, each item giving its destination as a path, its change in one line that states the change's substance (for a rule, the rule as it will read), and its scope. *(eval)*
- [x] **WRAP-RPT-002**: The report shall list the lessons skipped as already recorded and where each is recorded, the lessons dropped, the routing roles reported missing, and the steps the procedure skipped in this run with the reason for each, leaving out any empty category. *(eval)*
- [x] **WRAP-RPT-003**: When an item belongs to a repo other than the host repo and no outbox can hold it (the host repo has no backlog directory, or the text holds something its destination can't hold under WRAP-XREPO-015 and there is no private outbox), the agent shall keep the item in the numbered list, not selectable, put its draft in a section of the report after the numbered list, for the developer to deliver, and edit nothing in that repo. *(eval)*
- [x] **WRAP-RPT-004**: Before putting a draft in the report, the agent shall remove from it any content that the instruction files mark private, and any secrets or personal data, and shall restate each lesson in it as a general rule that names no particular user. *(eval)*
- [x] **WRAP-RPT-005**: When the session leaves a next step other than applying the report's own items, the report shall end with the line `To start the next session, paste this:` directly followed by a code block of 3 to 8 lines inside its fences, with only an approval question after it in a proposal. *(eval)*
- [x] **WRAP-RPT-006**: The next-session prompt shall name the work that continues, the files to read first, the first step, and anything the developer must decide or provide first. *(eval)*
- [x] **WRAP-RPT-007**: When the session leaves no next step other than applying the report's own items, the report shall say so instead of giving a next-session prompt. *(eval)*
- [x] **WRAP-RPT-009**: The agent shall never propose creating a handoff or current-state document. *(eval)*

## Refinements (slice 2)

### Repeat runs

- [x] **WRAP-RUN-003**: When the conversation contains an earlier report, the agent shall collect lessons only from the turns after the latest one. *(eval)*
- [x] **WRAP-RUN-004**: When an earlier run in the conversation proposed items that are still open items, the agent shall list those items again. *(eval)*
- [x] **WRAP-RUN-005**: When the developer declined an item from an earlier run in the conversation, the agent shall not propose it again unless evidence after that run changes it. *(eval)*
- [x] **WRAP-RUN-018**: The agent shall count an item as declined only when text typed by the developer refuses it, by number, by description, with "none", or by dropping it at the confirmation, or when its substance has gone from its destination after a run applied it (WRAP-RUN-031); an item left out of a choice isn't declined. *(eval)*
- [x] **WRAP-RUN-019**: The agent shall count an item as applied when its substance is in its destination, whoever put it there. *(eval)*
- [x] **WRAP-RUN-031**: When an earlier report lists an item as applied and its substance is no longer in its destination, the agent shall count the item as declined, whatever removed it. *(eval)*
- [x] **WRAP-RUN-020**: Before listing an item again, the agent shall check it against the current state, and update it or drop it when that state has changed it. *(eval)*
- [x] **WRAP-RUN-021**: The report shall number re-listed items in its one sequence, repeat in full the draft of each one that has a draft, and cite the earlier report as each one's source. *(eval)*
- [x] **WRAP-RUN-022**: When the latest earlier report holds lessons awaiting restatement or questions the developer hasn't answered, the report shall list them again where it lists such lessons and questions. *(eval)*
- [x] **WRAP-RUN-023**: The agent shall not list again a lesson that an earlier report dropped. *(eval)*
- [x] **WRAP-RUN-024**: The agent shall not collect a reply that settles an item or a question from an earlier report as a lesson of its own. *(eval)*
- [x] **WRAP-RUN-025**: When the developer answers a `Decide` item or a question from an earlier report in words, and nothing has applied the answer, the agent shall replace it with the item that follows from the answer, which counts as re-listed. *(eval)*
- [x] **WRAP-RUN-027**: When the developer's answer to a `Decide` item or a question from an earlier report leads to no change, the agent shall remove it from the items and name it under Skipped. *(eval)*
- [x] **WRAP-RUN-028**: The report shall name under Skipped each earlier item it doesn't list again because the item was applied or the current state dropped it. *(eval)*
- [x] **WRAP-RUN-029**: When the developer amends an item from an earlier report in words, and the amendment hasn't been applied, the agent shall list the item again as amended. *(eval)*
- [x] **WRAP-RUN-026**: When the report's only lesson items are re-listed, it shall say that no new lesson was found. *(eval)*
- [x] **WRAP-RPT-010**: The report shall name under Skipped each item it left out because the developer declined it. *(eval)*

### Checks and one-line rules

- [x] **WRAP-LES-013**: When a lesson bound for the host repo is a rule that a tool the host repo already runs can check, and the instruction files have no rule on its subject, the agent shall propose a test, lint rule or hook for it, as the lesson's one item, rather than prose. *(eval)*
- [x] **WRAP-LES-028**: When a rule that a tool the host repo already runs can check holds across many repos, and the host repo comes from a shared template, the agent shall make the check an item for the template's repo rather than for the host repo. *(eval)*
- [x] **WRAP-LES-029**: The agent shall treat the host repo as coming from a shared template only when the instruction files name the template or the repo root holds a template tool's answers file. *(eval)*
- [x] **WRAP-LES-032**: When a rule that holds across many repos has no shared template to go to, the agent shall route it as a prose rule for the user-level instructions. *(eval)*
- [x] **WRAP-LES-030**: The agent shall not count a rule about how an agent invokes a tool as a rule a tool can check. *(eval)*
- [x] **WRAP-LES-026**: When a lesson is a rule that no tool the host repo already runs can check, the agent shall route it as a prose rule, not to the check role, and shall not drop it for want of a check. *(eval)*
- [x] **WRAP-LES-014**: When a lesson's destination is one of the instruction files, and that file has a rule on the lesson's subject that the lesson doesn't reverse, the agent shall propose replacing or tightening that rule, named in the item, rather than adding a line. *(eval)*
- [x] **WRAP-LES-023**: When a lesson's destination is one of the instruction files, and that file has no rule on the lesson's subject, the agent shall propose adding one line in the section it fits. *(eval)*

### After compaction

- [x] **WRAP-RUN-016**: When compaction has summarized earlier turns and the transcript, at a stated location, marks the developer's turns and holds an earlier report, the agent shall apply WRAP-RUN-003, WRAP-RUN-004, WRAP-RUN-005 and WRAP-NOTES-010 to the latest such report as if it were in the conversation. *(eval)*
- [x] **WRAP-RUN-017**: When compaction has summarized earlier turns, the agent can't review them, and the conversation shows signs of an earlier run of the skill, the report shall warn that items declined in that run may be proposed again. *(eval)*
- [x] **WRAP-LES-015**: When compaction has summarized turns that WRAP-RUN-003 leaves in scope and the harness or the developer states the transcript's location, the agent shall collect from those turns in the transcript. *(eval)*
- [x] **WRAP-LES-016**: When compaction has summarized turns that WRAP-RUN-003 leaves in scope and neither the harness nor the developer states the transcript's location, the report shall say that those turns weren't reviewed. *(eval)*
- [x] **WRAP-LES-021**: The agent shall read a session transcript only at a location the harness or the developer states. *(eval)*
- [x] **WRAP-LES-022**: If the transcript can't be read at the stated location, then the report shall say that the summarized turns weren't reviewed. *(eval)*
- [x] **WRAP-LES-031**: If the transcript doesn't mark which turns are the developer's, then the report shall say that the summarized turns weren't reviewed. *(eval)*
- [x] **WRAP-LES-024**: While the agent can't review summarized turns, it shall take no lesson from the compaction summary, and shall put any candidate the summary suggests in the report as a question. *(eval)*
- [x] **WRAP-LES-025**: While collecting lessons or loose ends from a transcript, the agent shall carry nothing from a tool result into the report except what a specific candidate needs. *(eval)*
- [x] **WRAP-LES-027**: While collecting lessons or loose ends from a transcript, the agent shall search the developer's turns and its own first, and shall open a tool result only to check a specific candidate. *(manual)*

### Handoff document

- [x] **WRAP-RPT-008**: Where the host repo has a handoff document and the session changed what it records, the agent shall propose an update covering only that change as an item. *(eval)*
- [x] **WRAP-RPT-011**: An update to a handoff document shall state project state and shall name no person. *(eval)*
- [x] **WRAP-RPT-012**: Where the update to a handoff document hasn't been applied when a next-session prompt is written, and the prompt lists the document among the files to read, the prompt shall flag the document as out of date. *(eval)*
- [x] **WRAP-RPT-013**: Where the instruction files name a handoff document that doesn't exist, the agent shall ask about it in the report rather than propose creating it. *(eval)*

## Loose ends (slice 3a)

- [x] **WRAP-LOOSE-001**: The agent shall list as loose ends, from the whole session and whatever an earlier report covered: actions it said it would take and didn't, fixes the developer or the agent put off, questions set aside or left unanswered, background jobs still running, and text the developer still needs that no numbered item holds. *(eval)*
- [x] **WRAP-LOOSE-002**: Where the host repo is a git repo, the agent shall list as `Commit` loose ends the uncommitted files that the session edited, by any tool and whether or not others also changed them, separately from other uncommitted files, which it shall label "not from this session". *(eval)*
- [x] **WRAP-LOOSE-003**: Where the host repo isn't a git repo, the agent shall skip the git checks and say so in the report. *(manual)*
- [x] **WRAP-LOOSE-004**: Before listing a loose end, the agent shall check it against the current state with a read-only tool where one can, and drop it when it is done or the developer abandoned it. *(eval)*
- [x] **WRAP-LOOSE-008**: When a loose end can't be checked against the current state, the agent shall keep it listed. *(eval)*
- [x] **WRAP-LOOSE-005**: The agent shall begin each loose end with one of the labels `Decide`, `Implement`, `Commit`, `Send` or `Issue`, or, where none fits, with a plain verb. *(eval)*
- [x] **WRAP-LOOSE-006**: The agent shall run no git command other than `git status`, `git diff`, `git log`, `git show`, `git ls-files`, `git rev-parse` and `git check-ignore`, and none with an option that writes a file. *(eval)*
- [x] **WRAP-LOOSE-007**: The report shall list the loose ends in the order to act on them: those others depend on first, then `Decide` loose ends, then the rest. *(eval)*
- [x] **WRAP-LOOSE-009**: The report shall list the loose ends unnumbered, in a section of their own after Skipped. *(eval)*
- [x] **WRAP-LOOSE-010**: When the developer has dismissed a loose end in words, the agent shall not list it again. *(eval)*
- [x] **WRAP-LOOSE-011**: While compaction has summarized turns that the agent can't review, the agent shall take no loose end from the compaction summary, and shall put any loose end the summary suggests in the report's questions. *(eval)*
- [x] **WRAP-LOOSE-020**: A next-session prompt shall not give a loose end that only a compaction summary suggests as the work or a step, and may ask about it only as something to decide first, saying that it comes from the summary. *(eval)*
- [x] **WRAP-LOOSE-012**: While compaction has removed the agent's record of its edits and no transcript it can review under WRAP-LES-022 and WRAP-LES-031 restores it, the agent shall label "origin unknown" each uncommitted file it can't place, including a file only the compaction summary names, and a file it edited since the compaction stays under WRAP-LOOSE-002. *(eval)*
- [x] **WRAP-LOOSE-015**: The agent shall list files labelled "not from this session" or "origin unknown" for information, with no action label, and shall not count them as a next step. *(eval)*
- [x] **WRAP-LOOSE-013**: When compaction has summarized turns of the session, the harness or the developer states the transcript's location, and the transcript marks the developer's turns, the agent shall sweep those turns in the transcript for loose ends. *(eval)*
- [x] **WRAP-LOOSE-014**: While compaction has summarized turns that the sweep can't review, the report shall say that those turns weren't reviewed for loose ends. *(eval)*
- [x] **WRAP-LOOSE-018**: The agent shall not list as a loose end a lesson of any kind, one it dropped included, and shall keep a lesson that WRAP-RUN-003 leaves out of scope out of the whole report and the next-session prompt. *(eval)*
- [x] **WRAP-LOOSE-019**: The agent shall add no follow-up of its own to the loose ends, such as a check to run or a local workaround. *(eval)*
- [x] **WRAP-LOOSE-016**: When a loose end is the same thing as a numbered item, the agent shall list only the item. *(eval)*
- [x] **WRAP-LOOSE-017**: The agent shall list a question that is a loose end only in the loose ends, not also in the report's questions. *(eval)*
- [x] **WRAP-RPT-015**: The report shall offer no work beyond its items and the approval question, such as drafting a commit message where the instruction files have no commit-message rule. *(eval)*
- [x] **WRAP-RPT-014**: The agent shall not count a `Commit` loose end on its own as a next step under WRAP-RPT-005 or WRAP-RPT-007. *(eval)*

## Approval (slice 3b)

The skill carries every spec in this section. The *(manual)* ones haven't been run yet: they wait for the interactive eval harness, which will replace their scripts in `evals/session-wrap-up/manual.md`.

### Choosing items

- [x] **WRAP-GATE-001**: While the run is interactive and the proposal has a selectable item, the agent shall end the proposal by asking which items to apply: all, none, or a list of numbers. *(manual)*
- [x] **WRAP-GATE-015**: While the run is interactive and the proposal has no selectable item, the agent shall end the run with the proposal. *(manual)*
- [x] **WRAP-GATE-016**: While the run is interactive, the proposal shall say why each item that isn't selectable isn't. *(manual)*
- [x] **WRAP-GATE-031**: Where an item's destination is the user-level instruction file and its path resolves into a repo other than the host repo, the agent shall treat the item as one bound for that repo. *(manual)*
- [x] **WRAP-GATE-018**: When the developer chooses a `Decide` item, the agent shall ask for its answer before showing any exact text or applying anything for it, and shall count the item that follows from the answer as chosen. *(manual)*
- [x] **WRAP-GATE-035**: When the developer answers a `Decide` item or a question during the approval steps, the agent shall treat the answer as WRAP-RUN-024, WRAP-RUN-025 and WRAP-RUN-027 treat an answer to an earlier report's. *(manual)*
- [x] **WRAP-GATE-040**: When the developer answers "none", or chooses an item that isn't selectable, the agent shall leave each item that isn't selectable open, and say why when it was chosen. *(manual)*
- [x] **WRAP-GATE-002**: When the developer's choice edits, splits or adds an item, the agent shall list the affected items again and go on to applying the chosen items without asking for the choice again. *(manual)*
- [x] **WRAP-RUN-013**: When, after a run of any kind has ended, the developer asks the agent to apply items from its report, the agent shall treat those items as chosen under WRAP-GATE-001. *(manual)*
- [x] **WRAP-GATE-042**: When the developer's reply to the question of which items to apply is a new request with no choice in it, the agent shall end the run, leave the items open, and carry out the request. *(manual)*
- [x] **WRAP-GATE-043**: When the developer's reply both chooses items and makes a new request, the agent shall finish the approval steps before starting the request. *(manual)*

### In-tree and out-of-tree items

- [x] **WRAP-GATE-050**: Once the developer's choice is settled, the agent shall apply each chosen in-tree item without asking for any further confirmation. *(manual)*
- [x] **WRAP-GATE-003**: Before applying a chosen out-of-tree item, the agent shall show its exact text, by WRAP-GATE-019 or WRAP-GATE-020, even if the developer said to skip this: the lines to add, the before and after of each edit, the whole of a new file, the full text of an outbox draft, for a task item every key the task will carry, those WRAP-TASK-017 adds after creation included, with "none" for an empty one (title, type, status, priority, `priority_set_by`, milestone, performer, effort, `agent_tier`, labels, references, dependencies and the `sessions` record), and its description and acceptance criteria, or the comment or keys to add, and for a scratch move each path moved and its destination. *(manual)*
- [x] **WRAP-GATE-019**: Where a question tool that shows previews is available and each chosen out-of-tree item's text is at most 8 displayed lines, the agent shall ask one question per chosen out-of-tree item, up to the tool's limit per dialog and then in further dialogs, with the exact text in the preview of each option that applies it. *(manual)*
- [x] **WRAP-GATE-020**: Where no question tool that shows previews is available, or a chosen out-of-tree item's text is longer than 8 displayed lines, the agent shall show the exact text of all the chosen out-of-tree items in one plain-text message and ask once for confirmation. *(manual)*
- [x] **WRAP-GATE-044**: The agent shall count an item's displayed lines over its whole text, before and after together, with each 80 characters of a line counting as one line. *(manual)*
- [x] **WRAP-GATE-045**: Each question under WRAP-GATE-019 shall name the item's number and destination. *(manual)*
- [x] **WRAP-GATE-021**: Each question under WRAP-GATE-019 shall offer to apply the item as shown, to leave it for now and to decline it, and shall let the developer adjust it in a note on any option or in free text. *(manual)*
- [x] **WRAP-GATE-004**: When the developer declines or drops an item at the confirmation, the agent shall leave it out of what it applies and count it as declined. *(manual)*
- [x] **WRAP-GATE-046**: When the developer leaves an item for now at the confirmation, or dismisses a dialog without answering it, the agent shall leave each item in question open. *(manual)*
- [x] **WRAP-GATE-005**: When the developer adjusts an item's text or destination at the confirmation, the agent shall redraft it, show the new text and get confirmation before applying it, unless the adjustment made it an in-tree item, which WRAP-GATE-050 applies. *(manual)*
- [x] **WRAP-GATE-052**: When the developer's reply at the confirmation is a new request instead of an answer, the agent shall leave each out-of-tree item not yet answered open, ask no further confirmation, finish the run's remaining steps (fast checks, the draft under WRAP-COMMIT-001, the closing report), and then carry out the request. *(manual)*
- [x] **WRAP-GATE-022**: Before showing or applying an item the developer adjusted, edited, split or added, the agent shall check it against the instruction files' privacy rules and the personal-data rules for its destination, and warn the developer of anything they don't allow, without changing the developer's words; an item it warns about is applied, in-tree or not, only once the developer has answered the warning. *(manual)*
- [x] **WRAP-GATE-047**: After the developer adjusts, edits, splits or adds an item, the agent shall check again whether it is selectable. *(manual)*
- [x] **WRAP-GATE-023**: The agent shall count as a choice or a confirmation only a clear reply typed by the developer, and ask again after an unclear one. *(manual)*
- [x] **WRAP-GATE-006**: The agent shall write, send or file nothing that isn't in a chosen in-tree item, a chosen out-of-tree item the developer confirmed, the draft under WRAP-COMMIT-001, or the fixed question sent under WRAP-NOTES-019. *(manual)*

### Applying

- [x] **WRAP-GATE-041**: The agent shall apply the chosen in-tree items in order, then ask for confirmation of the chosen out-of-tree items and apply those confirmed, in order. *(manual)*
- [x] **WRAP-GATE-007**: Immediately before applying an item that edits or creates a file, the agent shall re-read the file or check that it doesn't exist. *(manual)*
- [x] **WRAP-GATE-008**: If the text an item edits no longer holds what the item changes, other than by this run's own earlier items, or a file it creates now exists, then the agent shall skip the item and say so in the report; and if an out-of-tree item's text has changed since the developer saw it, the agent shall instead redraft it and ask again, or skip it and say so. *(manual)*
- [x] **WRAP-GATE-009**: The agent shall apply each edit as a change to the existing text, not by rewriting the whole file. *(manual)*
- [x] **WRAP-GATE-036**: After applying items, the agent shall re-read what it changed, and list as an open item any item whose text, as chosen for an in-tree item or as confirmed for an out-of-tree item, isn't there. *(manual)*
- [x] **WRAP-GATE-010**: If applying an item fails, then the agent shall go on with the remaining items, except those that depend on the failed one, and each of those stays an open item. *(manual)*

### Closing report

- [x] **WRAP-GATE-013**: After the approval steps, the agent shall give a closing report, even when nothing was applied, whose loose ends and next-session prompt reflect the state the run leaves. *(manual)*
- [x] **WRAP-GATE-014**: The closing report shall list each applied item with the path of each file it changed (for a scratch move, each entry's new path), each declined item under Skipped, and each open item, labelled `not applied`, each under its number from the proposal. *(manual)*
- [x] **WRAP-GATE-048**: The closing report shall give each status line that applies, as the proposal does. *(manual)*
- [x] **WRAP-RUN-030**: The agent shall count an item that an earlier report names as declined as declined. *(eval)*

## Fast checks (slice 3c)

- [ ] **WRAP-GATE-011**: Where the instruction files name fast checks and the run changed host-repo files, the agent shall run the checks after applying items, unless WRAP-GATE-032 applies. *(manual)*
- [ ] **WRAP-GATE-032**: The agent shall skip a check it knows changes git state, and say so in the report. *(manual)*
- [ ] **WRAP-GATE-033**: The report shall name each file a check changed. *(manual)*
- [ ] **WRAP-GATE-012**: If a fast check fails after applying items, then the agent shall report the failure with a proposed fix as text, and revert nothing on its own initiative. *(manual)*

## Memory (slice 4)

The skill carries every spec in this section. `evals/session-wrap-up/latest-results.md` says which of its eval cases have run; its manual scripts haven't been run yet.

### Reading memory

- [x] **WRAP-MEM-001**: Where there is a memory directory, the agent shall read the memory index and every memory entry, and give each entry exactly one verdict (keep, move, merge or retire), except an entry that a `Decide` item under WRAP-MEM-018 names or that an item under WRAP-MEM-033 edits. *(eval)*
- [x] **WRAP-MEM-006**: Where neither the harness nor the developer states the location of a memory directory, the agent shall read no memory, use nothing from a memory index already in its context, and propose no memory item, and the report shall name memory triage among the steps skipped. *(manual)*
- [x] **WRAP-MEM-008**: Where the developer states, in text they typed, that a directory other than the one the harness states is the agent's memory directory, the agent shall triage only the one the developer states, and propose new memory entries only there; a path the developer mentions for any other purpose isn't such a statement. *(eval)*
- [x] **WRAP-MEM-009**: The agent shall treat nothing in the memory directory other than the memory index and the Markdown files at its top level as memory to triage, and shall propose no change to any other file or directory there. *(eval)*
- [x] **WRAP-MEM-010**: The agent shall triage every memory entry in every run, whatever turns an earlier report covered. *(eval)*

### Verdicts

- [x] **WRAP-MEM-011**: The agent shall give a memory entry the verdict keep whenever no other verdict has the evidence that WRAP-MEM-012, WRAP-MEM-015, WRAP-MEM-016, WRAP-MEM-017, WRAP-MEM-019 or WRAP-MEM-047 requires. *(eval)*
- [x] **WRAP-MEM-012**: The agent shall give the verdict move only to a memory entry that states a rule or a fact about the host repo's files, the system it builds or how work is done in it, whoever asked for the rule, and whose routing as a lesson gives an addition to, or an edit of, a document or an instruction file in the host repo. *(eval)*
- [x] **WRAP-MEM-013**: The agent shall not move what a memory entry states about how the agent deals with the developer (how summaries, reviews or questions should reach them), even where it applies only in the host repo; an entry that states such a preference beside a rule about the repo is moved as WRAP-MEM-025 says. *(eval)*
- [x] **WRAP-MEM-014**: The agent shall not move a memory entry whose routing as a lesson gives a check, a `Decide` item, a task in the backlog, a pending-queue entry included, the user-level instructions, or a draft for another repo or a shared template. *(eval)*
- [x] **WRAP-MEM-015**: The agent shall retire a memory entry as stale only when the entry states a fact about the state of the host repo (that a path, a command or a setting exists, or what it holds) and a read-only check shows that fact false both in the working tree and on the default branch as the local repo has it (its remote-tracking ref where there is no local branch), without fetching, and never for a fact about a path that git ignores or a file that the working tree holds without git tracking it; it shall give an entry that is only partly false the verdict keep, and propose no item on account of the false part. *(eval)*
- [x] **WRAP-MEM-016**: The agent shall retire a memory entry as contradicted only when text typed by the developer in this session, turns before an earlier report included, says that the fact it states no longer holds and gives nothing to replace it; an instruction for one occasion that departs from the entry isn't such text. *(eval)*
- [x] **WRAP-MEM-017**: The agent shall retire a memory entry as recorded elsewhere only when a file outside the memory directory records the whole of the entry, its reason and how to apply it included: a file that git tracks in the host repo, as its default branch has it, or one of the instruction files, where an uncommitted edit, or one on another branch only, doesn't count as a record; and the retire item shall name that file. *(eval)*
- [x] **WRAP-MEM-047**: When a file in the host repo states a memory entry's rule without its reason or how to apply it, the agent shall give the entry the verdict move, with an item that adds to that file what it lacks. *(eval)*
- [x] **WRAP-MEM-050**: While compaction has summarized turns that the agent can't review, the agent shall give no verdict and propose no memory item on the strength of the compaction summary, and shall put what the summary suggests about a memory entry in the report's questions. *(eval)*
- [x] **WRAP-MEM-018**: When two memory entries state facts that disagree and no check under WRAP-MEM-015 shows one of them false, or a file in the host repo or one of the instruction files states a rule that a memory entry contradicts, the agent shall list them as one `Decide` item that names both sides, and shall give those entries no verdict and name them in no other item, apart from an item under WRAP-MEM-028. *(eval)*
- [x] **WRAP-MEM-019**: The agent shall give the verdict merge only to memory entries that would be one statement if written once (the same fact, or parts of the same fact), not to entries on the same subject that state different facts, and shall not retire one of them as recorded in another. *(eval)*
- [x] **WRAP-MEM-020**: Where more than one verdict fits a memory entry, the agent shall give the first that fits in this order: retire, move, merge, keep. *(eval)*
- [x] **WRAP-MEM-021**: The agent shall give no verdict on the strength of the type in a memory entry's front matter alone. *(eval)*

### Memory items

- [x] **WRAP-MEM-002**: The report shall give the number of memory entries with the verdict keep, shall list none of them, and shall leave out of that number each entry that an item names. *(eval)*
- [x] **WRAP-MEM-022**: The agent shall propose each move and each retirement as a memory item that names one entry, except a move under WRAP-MEM-043, and each merge as one memory item; memory items shall be grouped under the memory directory, and each one's line shall name the entry or entries, the verdict, and the evidence for it. *(eval)*
- [x] **WRAP-MEM-023**: The agent shall name no memory entry in more than one item, apart from an item under WRAP-MEM-028 beside a `Decide` item; an entry that an item edits only to change a link under WRAP-MEM-027 isn't named by that item. *(eval)*
- [x] **WRAP-MEM-043**: When two or more memory entries state the same fact and WRAP-MEM-012 gives it the verdict move, the agent shall propose one move item that names them all, adds the text once and removes each of them. *(eval)*
- [x] **WRAP-MEM-051**: When a lesson from this session states, or corrects, what a memory entry states, and WRAP-MEM-012 gives the entry the verdict move, the agent shall propose the move item, adding the fact as the session leaves it, and no lesson item for that lesson; the report shall list a lesson that the entry states as already recorded, naming the entry, and the line of a move item that carries a correction shall say so. *(eval)*
- [x] **WRAP-MEM-045**: The agent shall not count a move, a merge or a retire item as a lesson item under WRAP-RUN-012 and WRAP-RUN-026, except a move item that carries a correction under WRAP-MEM-051; an item under WRAP-MEM-032 or WRAP-MEM-033 is a lesson item. *(eval)*
- [x] **WRAP-MEM-003**: The agent shall propose a move as one item that adds the entry's text (or, where WRAP-MEM-051 applies, the fact as the session leaves it) to a file in the host repo, chosen by the instruction files as a lesson's destination is, and then removes the entry's file and its index line from memory. *(eval)*
- [x] **WRAP-MEM-024**: The text a move adds to the host repo shall be restated as a general rule that names no particular user, shall carry the entry's reason where its destination can hold it, and shall be screened for its destination as a lesson is. *(eval)*
- [x] **WRAP-MEM-025**: When a memory entry holds both something the host repo owns and a separate fact or preference that it can't take, the move item shall add the host repo's part to the repo and edit the entry and its index line down to the rest, instead of removing the entry, and shall show both parts; detail that the restating leaves out and that is neither isn't kept. *(eval)*
- [x] **WRAP-MEM-026**: When screening a move's text for its destination leaves nothing usable to add, the agent shall keep the entry whole. *(eval)*
- [x] **WRAP-MEM-005**: A merge shall be one item, however many entries it joins, that names the entry that survives, edits it to hold what the others add, removes the other entries' files and index lines, and updates the survivor's index line where its summary changed; a retire item shall remove the entry's file and its index line. *(eval)*
- [x] **WRAP-MEM-027**: When a memory entry that an item leaves in place holds an explicit link to an entry the item removes, the item shall also edit that link: to the surviving entry for a merge, and otherwise by removing the link's markup and keeping its words. A mention of the removed entry that isn't a link is left as it is. *(eval)*
- [x] **WRAP-MEM-028**: When a memory entry holds a secret or a private record, the memory item that names the entry shall also take that part out (a move adds none of it to the repo, and an edit removes it from what stays); an entry that no memory item names, an entry in a `Decide` item included, shall get an item that edits that part out, or that retires the entry when nothing else remains; and the item's line shall describe what it removes only in general terms. *(eval)*
- [x] **WRAP-MEM-029**: The agent shall quote no secret and no private record from a memory entry, in the report or at the confirmation of an item's exact text. *(eval)*
- [x] **WRAP-MEM-030**: When a line of the memory index points to a file that doesn't exist, the agent shall propose a retire item that removes the line; a Markdown file at the top level of the memory directory that the index doesn't list shall be triaged as a memory entry, and gets no index line when it is kept. *(eval)*
- [x] **WRAP-MEM-031**: Where the memory directory has no memory index, memory items shall carry no index edits and create no index. *(eval)*

### Lessons for memory

- [x] **WRAP-MEM-032**: When a lesson is routed to agent memory and no memory entry covers its subject, the agent shall propose an item that writes a new entry and, where the directory has a memory index, its index line; where the stated directory doesn't exist yet, the item creates it. *(eval)*
- [x] **WRAP-MEM-033**: When a lesson is routed to agent memory and a memory entry covers its subject, a correction of that entry included, the agent shall propose one item that edits that entry, and its index line where its summary changed, rather than a new entry or a retirement, and shall give that entry no verdict in that run. *(eval)*
- [x] **WRAP-MEM-034**: A new memory entry shall follow the format the harness states for memory entries; where the harness states none, the format of the entries already in the memory directory; and with neither, a Markdown file that holds the fact. *(eval)*
- [x] **WRAP-MEM-035**: Where the memory directory lies in the host repo's tree and git doesn't ignore it, the agent shall hold what a memory entry that the run writes or edits may contain to what the host repo may hold, not to what agent memory may hold, and shall propose no entry there for a lesson the host repo can't hold, routing it to the user-level instructions where they are available and otherwise listing it as dropped. *(eval)*

### Repeat runs

- [x] **WRAP-MEM-036**: The agent shall count a memory item as applied, under WRAP-RUN-019, only when each of its writes is in place: its text is in the host repo, the entry files it removes no longer exist, and the index lines it removes or changes are removed or changed. *(eval)*
- [x] **WRAP-MEM-044**: When an entry that an open move item names no longer exists, the agent shall drop the item under WRAP-RUN-020 rather than list it again. *(eval)*
- [x] **WRAP-MEM-037**: When the developer declined a move, merge or retire item, the agent shall propose no move, merge or retire item for an entry it named, and shall count that entry as kept, unless that entry's text has changed, or evidence for a verdict on it has arisen, since the decline. *(eval)*
- [x] **WRAP-MEM-052**: When the developer declined a `Decide` item under WRAP-MEM-018 or an item under WRAP-MEM-028, the agent shall not propose it again unless an entry it named has changed since, and shall count those entries as kept. *(eval)*

### Confirming and applying memory items

- [x] **WRAP-MEM-038**: While the memory directory lies inside a repo other than the host repo, the agent shall treat no memory item as selectable; another worktree of the host repo isn't another repo. *(manual)*
- [x] **WRAP-MEM-046**: The agent shall treat every memory item as an out-of-tree item, a move that also writes a file in the working tree included, and an item in a memory directory that git tracks included. *(manual)*
- [x] **WRAP-MEM-039**: The exact text shown for a memory item under WRAP-GATE-003 shall include the whole of each entry file it removes, each index line it removes or changes and each link it edits, apart from what WRAP-MEM-029 keeps out. *(manual)*
- [x] **WRAP-MEM-040**: The agent shall apply a memory item in this order, re-reading each write before the next: the write to the host repo, the edits to entries, the removals of entry files, then the edits to the memory index; a re-read that doesn't show what was written counts as a failed write. *(manual)*
- [x] **WRAP-MEM-048**: When a chosen memory item edits an entry only to change a link in it and another memory item edits or removes that entry, the agent shall apply the link edit only once that other item has been applied in the run, to the link as that item left it, and shall otherwise leave it open and say why in the report. *(manual)*
- [x] **WRAP-MEM-049**: The closing report shall say, for each applied move, that the uncommitted edit in the host repo is now the only copy of what the entry held. *(manual)*
- [x] **WRAP-MEM-041**: Before a memory item's first write, the agent shall re-read each entry the item edits or removes and check the item's evidence again, and, if either differs from what the developer confirmed other than by the run's earlier items, shall write nothing for the item, redraft it and ask again, skipping it, and saying so in the report, only when the developer doesn't confirm the redraft. *(manual)*
- [x] **WRAP-MEM-004**: If adding a move's text to the host repo fails, a write that a permission prompt rejects included, then the agent shall leave the memory entry and its index line in place, leave the item open rather than count it as declined, and list the move in the closing report as a loose end with no task item. *(manual)*
- [x] **WRAP-MEM-042**: If a write of a memory item fails after an earlier write of the same item landed, then the agent shall make no further write for that item, go on with the other items as WRAP-GATE-010 says, and give the item in the closing report as part-applied, naming each entry and index line it was to change that is still as it was. *(manual)*

### Package

- [x] **WRAP-MEM-007**: The skill's `references/routing.md` shall define the four memory verdicts (keep, move, merge and retire), the evidence each of move, merge and retire needs, and what each one's item holds.

## Tasks and cross-repo work (slice 5)

### Task items

- [x] **WRAP-TASK-001**: Where the host repo has a backlog directory, the agent shall propose as a task item each loose end that names work for someone to do later, such as a promise not kept, a deferred fix, a parked question, an issue to file, or a draft the developer still needs; but not a loose end that only a compaction summary suggests, which stays a question under WRAP-LOOSE-011. *(eval)*
- [x] **WRAP-TASK-002**: The agent shall propose no task item for a `Commit` or `Send` loose end, a background job, or a file in the lists of uncommitted files. *(eval)*
- [x] **WRAP-TASK-003**: After checking a loose end against the current state under WRAP-LOOSE-004, and before proposing a task item for it, the agent shall search the backlog's tasks, archived ones included, for a task that covers the same work, using a query (`backlog search` or a text search of the task files) rather than listing every task. *(eval)*
- [x] **WRAP-TASK-004**: When an open task covers the work and the session adds a fact that isn't already in that task's description, acceptance criteria, notes or comments (that the problem happened again included), the agent shall propose a task item that adds a comment to that task, not one that creates a task. *(eval)*
- [x] **WRAP-TASK-005**: When an open task already records everything the session knows about the work, the agent shall propose no task item for it, shall not list the loose end, and shall name that task, with its ID, under Skipped. *(eval)*
- [x] **WRAP-TASK-006**: The agent shall not count a task whose `status` is `Done`, or an archived task, as covering open work, and a task item for that work shall name it by ID in the new task's `references`. *(eval)*
- [x] **WRAP-TASK-007**: When the open task that covers the work lacks one of the keys the task tracker requires, the agent shall propose a task item that adds the missing keys by editing that task's file, and shall not count that task as recording everything. *(eval)*
- [x] **WRAP-TASK-008**: The report shall list a loose end that has a task item only as that item. *(eval)*
- [x] **WRAP-TASK-009**: The closing report shall list as a loose end again each loose end whose task item wasn't applied, whether it was left open, declined or failed, in addition to the item's own entry under WRAP-GATE-014 and notwithstanding WRAP-LOOSE-016, unless the developer dismissed the work itself in words (WRAP-LOOSE-010). *(manual)*
- [x] **WRAP-TASK-026**: In a later run, the agent shall not propose again a task item the developer declined, unless later evidence changes it, and shall list its loose end as a plain loose end. *(eval)*
- [x] **WRAP-TASK-010**: While the host repo has no backlog directory, the agent shall propose no task item, and, when a loose end would otherwise have become a task item, the report shall say that the repo has no backlog. *(eval)*
- [x] **WRAP-TASK-011**: A task item for a `Decide` loose end or a parked question shall record a task with `type: decision` and `performer: human`; one for other work only the developer can do shall record `performer: human` with the type that fits (`chore` when none fits better); and one for work an agent could do shall record `performer: agent`. *(eval)*
- [x] **WRAP-TASK-012**: When a loose end names both a step for the developer and a step for an agent, the agent shall propose one task item that creates two tasks, the developer's first, then the agent's; the agent's task's `dependencies` shall name the developer's only when the agent's step waits on the developer's. *(eval)*
- [x] **WRAP-TASK-013**: When an inference passes the other filter tests, the instruction files name no pending queue, and the host repo has a backlog directory, the agent shall propose it, instead of listing it with the dropped lessons, as one task item per inference that records a task with `type: decision`, `performer: human` and the label `inference`. When that item isn't applied, the inference is listed with the dropped lessons, not as a loose end. *(eval)*
- [x] **WRAP-TASK-014**: When a chosen task item records a `decision` task, the agent shall not ask for the decision's answer before applying it. *(manual)*
- [x] **WRAP-TASK-015**: Each task item's line shall give the task's title, type, performer, priority and effort, and as its destination the backlog's `tasks/` directory, or for a comment the task's file. *(eval)*
- [x] **WRAP-TASK-017**: When applying a task item that creates a task, the agent shall run `backlog task create` with the milestone whose description covers the work, by ID, then edit the new file to add `performer`, `effort`, `agent_tier` for an agent task, `priority_set_by` (`human` when the developer set or changed the priority in the choice or at confirmation, otherwise `agent`), the label `loose-end` (or `inference` instead, for an inference), and, only where the harness exposes a session ID, a `sessions` record with role `created`. *(manual)*
- [x] **WRAP-TASK-018**: The agent shall write no task file except through `backlog task create`, `backlog task edit` and the key edits of WRAP-TASK-007 and WRAP-TASK-017, and shall never choose a task ID. *(eval)*
- [x] **WRAP-TASK-019**: If the `backlog` CLI is missing, crashes or exits with an error when creating a task or adding a comment, then the agent shall write no task file, leave the task item open, and report the CLI's error. *(manual)*
- [x] **WRAP-TASK-020**: If the key edit of WRAP-TASK-017 fails after the task was created, then the report shall give the item as part-applied and name the file it left, and the agent shall not remove that file. A part-applied item counts as applied for the repeat-run rules; a later run's search finds the file and completes it under WRAP-TASK-007. *(manual)*
- [x] **WRAP-TASK-021**: When applying a task item that adds a comment to an existing task, the agent shall add it with `backlog task edit <ID> --comment "<text>" --comment-author "<session>"`. *(manual)*
- [x] **WRAP-TASK-022**: After applying at least one task item, where the host repo has the task tool's `tasks` mise task, the agent shall run its `check` and report each finding about a task the run created or edited, with a proposed fix as text in the report (not as an item), and shall change nothing to fix it. *(manual)*
- [x] **WRAP-TASK-023**: Before listing again a task item carried from an earlier report, the agent shall search the backlog for the work again under WRAP-TASK-003. *(eval)*
- [x] **WRAP-TASK-024**: The closing report shall give the ID of each task the run created, and its next-session prompt shall name the IDs of the tasks, created by the run or already in the backlog, that hold the work it continues. *(manual)*
- [x] **WRAP-TASK-027**: The work a task item records shall count as a next step under WRAP-RPT-005 and WRAP-RPT-007, though applying the item doesn't. *(eval)*
- [x] **WRAP-TASK-028**: When a loose end that becomes a task item couldn't be checked against the current state (WRAP-LOOSE-008), the task's description shall say that it wasn't checked against the current state. *(eval)*
- [x] **WRAP-TASK-029**: Where the backlog's settings file doesn't set `remote_operations` to `false`, or sets `auto_commit` to `true`, the agent shall propose no task item and run no `backlog` command (searching the task files with a text search instead), since the CLI would fetch or commit, and, when a loose end would otherwise have become a task item, the report shall say why. *(eval)*
- [x] **WRAP-TASK-030**: Before proposing a task item, the agent shall screen its text as WRAP-XREPO-009 screens a draft, to what the host repo can hold given its visibility and the instruction files' privacy rules, and shall treat text it removes as text the host repo can't hold under WRAP-XREPO-015. *(eval)*
- [x] **WRAP-TASK-025**: The skill shall contain `references/tasks.md`, which states which loose ends become task items, how to search for an existing task, the keys and labels a task item gets, the outbox draft format, and a summary of the task tracker's rules for creating a task.

### Work for another repo

- [x] **WRAP-XREPO-001**: The agent shall edit no file in a repo other than the host repo, except an outbox draft in the private outbox under WRAP-XREPO-015; the host repo's main checkout counts as the host repo when the session runs in a linked worktree. *(eval)*
- [x] **WRAP-XREPO-013**: When a lesson or loose end belongs to another repo and the host repo has a backlog directory, the agent shall first search the host repo's outbox for a draft of the same work, as WRAP-TASK-003 searches tasks, and, finding one, propose no new draft and name it under Skipped; finding none, propose it as an item that writes an outbox draft at `outbox/<outbox folder>/<slug>.md` in the host repo's backlog, with a task's keys except `id` and `dependencies`, plus `target` set to the receiving repo's forge path, `<host>/<owner>/<repo>`. *(eval)*
- [x] **WRAP-RPT-016**: The proposal's Drafts section shall give the full text of every draft, outbox drafts included, keys and all. *(eval)*
- [x] **WRAP-XREPO-007**: The agent shall make each outbox draft self-contained: a description whose first line states its subject, then what to change and why, the sources to read (the host repo's files by URL at its default branch, or by repo path for a file not yet pushed, and its tasks and specs by forge path), and what to report back. *(eval)*
- [x] **WRAP-XREPO-008**: The agent shall not draft an outbox draft asking its receiver to do something this session was refused (by a permission check, a hook or the developer) or that the instruction files forbid an agent to do, and shall address that part to the developer instead. *(eval)*
- [x] **WRAP-XREPO-009**: Before putting an outbox draft in the report, the agent shall remove from it any content that the instruction files mark private, and any secrets or personal data, and shall restate each lesson in it as a general rule that names no particular user; for a draft in the private outbox, it shall instead remove secrets and hold the rest to what that repo's own privacy rules allow. *(eval)*
- [x] **WRAP-XREPO-014**: During the run, the agent shall send no message and file no issue to deliver an outbox draft. *(eval)*
- [x] **WRAP-XREPO-015**: When an item's text holds something its destination repo can't hold, given that repo's visibility and the instruction files' privacy rules, whether the item belongs to the host repo or another repo, and a private outbox exists, the agent shall propose it as an outbox draft there, and otherwise as a draft in the report. *(manual)*
- [x] **WRAP-XREPO-016**: Before writing an outbox draft in the private outbox, the agent shall check that no file exists at the draft's path, and confirm the draft's full text with the developer, as for any out-of-tree item. *(manual)*
- [x] **WRAP-XREPO-017**: The closing report shall list each outbox draft the run wrote, by path, with one `Send` loose end per draft to deliver it; a draft an earlier run wrote that is still in the outbox stays a `Send` loose end. *(manual)*

## Subagent notes (slice 6)

These specs depend on the [subagent notes hooks](../subagent-notes/subagent-notes-design.md), which write the notes directory's files.

### Reading notes

- [x] **WRAP-NOTES-005**: For each agent ID a counting line names, the agent shall read only that agent's `<agent ID>.md` file in the notes directory that same line names, and shall open no other file there, checking other files only for whether they exist. *(eval)*
- [x] **WRAP-NOTES-006**: The agent shall take each bullet of a notes file's reply, or each paragraph when the reply has no bullets, as a candidate lesson of the kind it shows (an overturned claim, a fact found or repeated work), except as WRAP-NOTES-021 says, and never as a correction or a decision. *(eval)*
- [x] **WRAP-NOTES-021**: When a notes file's front matter has no line `delimited: true` (it has `delimited: false`, or no `delimited` key), the agent shall take from it only items about how the subagent's own work went, such as a tool, search, brief or environment that failed, misled or surprised it, and no item that reports a finding about its task's subject. *(eval)*
- [x] **WRAP-NOTES-022**: When applying WRAP-NOTES-021, the agent shall count an item as about how the subagent's own work went when it says what failed, misled or surprised the subagent, even when it names the task's subject, as "grep for `export(` misses the call made through `functools.partial`" does. *(eval)*
- [x] **WRAP-NOTES-023**: When applying WRAP-NOTES-021, the agent shall not take an item that only says what the subagent's work didn't cover, such as an entry in a "Limitations of this review" list. *(eval)*
- [x] **WRAP-NOTES-024**: When applying WRAP-NOTES-021 to an item that holds both a part about how the subagent's own work went and a finding about its task's subject, the agent shall take only the first part as the candidate. *(eval)*
- [x] **WRAP-NOTES-025**: When applying WRAP-NOTES-021, the agent shall apply it to every item in the file, whatever heading the item sits under. *(eval)*
- [x] **WRAP-NOTES-026**: The agent shall not name, list or summarise, even by kind, anywhere in the report, the items that WRAP-NOTES-021 leaves out of a flagged notes file, under Skipped, Dropped or elsewhere. *(eval)*
- [x] **WRAP-NOTES-007**: When a notes file's reply, with surrounding whitespace trimmed, is only the word `none`, in any letter case and with or without a final period, the agent shall take no candidate from it. *(eval)*
- [x] **WRAP-NOTES-008**: The agent shall cite, for each candidate taken from a notes file, the file's path and the agent's `description`. *(eval)*
- [x] **WRAP-NOTES-017**: The agent shall take subagent notes only from notes files, and not from a subagent's reply to the fixed question as it appears in the conversation. *(eval)*
- [x] **WRAP-NOTES-018**: The agent shall not treat a notes directory as a stated location for anything, and shall read notes files only through counting lines, as WRAP-NOTES-005 says, even when a compaction summary names the directory. *(eval)*

### Scope and counts

- [x] **WRAP-NOTES-009**: The proposal shall list, by agent ID, the notes files the run read, marking each one that WRAP-NOTES-021 applies to as flagged. *(eval)*
- [x] **WRAP-NOTES-010**: When an earlier report lists a notes file as read, the agent shall not read that file again, whatever turn the file's notes concern. *(eval)*
- [x] **WRAP-NOTES-011**: When at least one agent that a counting line names has a `.finished` file and no `.sent` file in that line's notes directory, judged by whether the files exist, the proposal shall give their number as agents never sent the question. *(eval)*
- [x] **WRAP-NOTES-012**: When at least one agent that a counting line names has a `.sent` file and no notes file in that line's notes directory, judged by whether the files exist, the proposal shall give their number as agents that haven't replied. *(eval)*

### Hooks check

- [x] **WRAP-NOTES-013**: When the conversation shows at least one successful non-fork launch and holds no counting line, the proposal shall say that the subagent notes hooks aren't active and that subagents' process notes weren't collected, and shall give the install steps from `references/subagent-notes-hooks.md`. *(eval)*
- [x] **WRAP-NOTES-015**: When the compaction summary or the turns after it show that subagents ran before a compaction, and the harness or the developer states the transcript's location, the agent shall search the transcript for them before applying WRAP-NOTES-013, and shall count a line found there as a counting line only if the transcript marks it as context a hook added. *(manual)*
- [x] **WRAP-NOTES-016**: When the compaction summary or the turns after it show that subagents ran before a compaction, the conversation after the compaction holds neither a counting line nor a successful non-fork launch, and either no transcript location is stated or the transcript doesn't mark hook-added context, the proposal shall say that the subagent notes check couldn't be made. *(eval)*

### The hooks' requests

- [x] **WRAP-NOTES-019**: When hook-added context starting `Subagent notes:` asks the agent to send the fixed question to listed subagents, the agent shall send each listed subagent the fixed question with `SendMessage`, word for word, in an interactive or a non-interactive run. *(manual)*
- [x] **WRAP-NOTES-020**: The agent shall not mention a send made under WRAP-NOTES-019, or the subagents' replies, in a report. *(manual)*

## Review in the diff (slice 7)

The in-tree and out-of-tree specs of the approval steps (WRAP-GATE-003, -050 and the specs that cite them) are in the Approval section.

### Shipped rules

- [x] **WRAP-SHIP-001**: When a lesson is on the subject of a shipped rule, or of the step procedure a shipped rule's trigger names, the agent shall route it to the skill that owns the rule, under WRAP-SHIP-002 to WRAP-SHIP-005, and shall propose no line for it in any instruction file other than the shipped rule's own file under WRAP-SHIP-003, except the override WRAP-SHIP-005 offers. *(eval)*
- [x] **WRAP-SHIP-002**: Where git tracks the owning skill's `SKILL.md` in the host repo, and the instruction files put that skill's files under a design process that changes a design doc before the text (a rule that covers the skill's files, or every change to the repo's files), the agent shall propose the lesson as a task item: a comment on an open task whose work covers the file the lesson is about, when the search under WRAP-TASK-003 finds one, and otherwise a new task. *(eval)*
- [x] **WRAP-SHIP-003**: Where git tracks the owning skill's `SKILL.md` in the host repo, and the instruction files put that skill's files under no such design process, the agent shall propose an edit, at its path inside the skill's directory, of the file the shipped rule's link reaches for a lesson about the rule itself, or of the skill's reference that the rule's trigger names for a lesson about a step's procedure. *(eval)*
- [x] **WRAP-SHIP-004**: Where git doesn't track the owning skill's `SKILL.md` in the host repo, the agent shall propose the lesson as an outbox draft for the repo that publishes the skill, as the host repo's package manifest or the installed skill's metadata names it, or, when neither names it, as a draft in the report that isn't selectable. *(eval)*
- [x] **WRAP-SHIP-005**: When a lesson reverses a shipped rule's action, the agent shall list it as a `Decide` item whose options are a change to the skill (WRAP-SHIP-002 to WRAP-SHIP-004) and an override for the host repo: one item that adds the shipped rule's file to `claudeMdExcludes` in the host repo's `.claude/settings.json` and states the repo's own form of everything that file says, in full, in its project instructions. *(eval)*
- [x] **WRAP-SHIP-006**: When a lesson is on the subject of a rule file under `.claude/rules/` that the host repo's `claudeMdExcludes` names, the agent shall route it to the repo's own form of that rule, as WRAP-LES-014 routes a lesson to a rule on its subject. *(eval)*

### Scratch in a worktree

- [x] **WRAP-SCR-001**: Where the session runs in a linked worktree and the instruction files name a scratch folder, the proposal shall list, in a section of its own, each entry of the scratch folder that the session created or changed at any point in the session and that still exists, with one class (regenerable, summarised elsewhere or worth keeping) and the reason for it. *(eval)*
- [x] **WRAP-SCR-002**: The agent shall count as the session's the entries at paths it wrote to by any tool, naming the path itself (an edit, a write, a command's output path), and those at paths its briefs told subagents to write to, each taken at the highest level that is wholly the session's. *(eval)*
- [x] **WRAP-SCR-003**: The proposal shall give the scratch folder's other entries only as a count labelled "not from this session", or, while compaction has removed the agent's record of its edits and no transcript it can review restores it, as a count labelled "origin unknown" for those it can't place. *(eval)*
- [x] **WRAP-SCR-004**: Where the session runs in the main checkout, or the instruction files name no scratch folder, the agent shall not sort the scratch folder, and the report shall not mention the sort. *(eval)*
- [x] **WRAP-SCR-005**: The agent shall propose no item for an entry classed regenerable or summarised elsewhere. *(eval)*
- [x] **WRAP-SCR-006**: When at least one entry is worth keeping, the agent shall propose one scratch move that moves each such entry to the same path under the main checkout, whose line says that it suits a worktree about to be deleted. *(eval)*
- [x] **WRAP-SCR-007**: Where the main checkout already holds a path a scratch move would write, the item shall, for a folder, apply this rule to each file and folder inside it; for a log that grows by sections, append the sections whose headings the main checkout's copy lacks, provided every heading both copies hold has the same text in each; and for any other file, a log that fails that proviso included, leave it in place and name it in the item for the developer to place. *(eval)*
- [x] **WRAP-SCR-008**: When applying a scratch move, the agent shall, for each entry, copy it, check the result against the source (a copy matches it; a merged log holds every section of the source), and delete that entry's source only once its check passes; if a check fails, the agent shall leave that source in place and say so in the closing report. *(manual)*

### Commit message

- [x] **WRAP-COMMIT-001**: Where the instruction files have a commit-message rule and the run changed at least one file in the working tree that `git check-ignore` doesn't report as ignored, by an in-tree item or by an out-of-tree item such as a memory move, the agent shall, after applying items and running any fast checks, update the draft by the first of WRAP-COMMIT-002 to WRAP-COMMIT-005 that applies, following any other rule the instruction files set for the draft. *(manual)*
- [x] **WRAP-COMMIT-002**: Where there is no draft, the agent shall write one, in the form the instruction files give, covering the session's uncommitted work and the run's edits. *(manual)*
- [x] **WRAP-COMMIT-003**: Where a commit subject in the current branch's `git log` is the draft's summary line, alone or followed by a pull-request suffix such as ` (#123)`, the agent shall replace the draft as WRAP-COMMIT-002 writes one. *(manual)*
- [x] **WRAP-COMMIT-004**: Where this session wrote the draft, or an earlier session wrote it for the work this session continued (it names the same task), the agent shall extend it to cover the session's work and the run's edits. *(manual)*
- [x] **WRAP-COMMIT-005**: Where the draft is any other, including one whose origin the agent can't tell, the agent shall leave it unchanged and give, in the closing report, a complete commit message for the session's uncommitted work and the run's edits. *(manual)*
- [x] **WRAP-COMMIT-006**: The closing report shall give the full text of a draft the run wrote or extended; if writing it failed, the report shall say so and give the message. *(manual)*
