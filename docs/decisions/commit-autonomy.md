---
node: high-level-design
---

# Decision: When agents start committing

## Context

Today the developer makes every commit: agents draft `commit-message.md`, and the developer stages files as they review them, so the index is their review record (the `delivery-loop` skill's [commits rule](../../skills/delivery-loop/rules/commits.md)). The [process synthesis](../prior-art/2026-11-10-agentic-development-process-synthesis.md) (stage 12 and Decision 8 of its open questions) sets out autonomy as rungs: 0, the developer commits; 1, an agent commits on a work branch; 2, an agent opens pull requests; never, an agent merges to the default branch. The rung is a value only the developer writes, read from the base commit, and tightened but never loosened in conversation.

Nearly every framework surveyed has the agent commit, and several useful mechanisms need commits to exist, such as a red commit before the green one, or a review record tied to the tree it saw. Against that, close review at the index is how trust in agent work is being built here, and the mechanisms that would let an agent commit without losing that review are not built yet: sealed commit messages recorded from the developer's own prompt, the checks of test properties ([test-first decision](test-first.md)), and the review ledger.

## Decision Elements

- **The developer's review record** (major). Each commit should be one the developer has seen.
- **Evidence before trust** (major). Autonomy should rise when the checks behind it have run on real slices, not before.
- **Mechanisms that need commits** (moderate).

## Options in the Domain

### Agents commit now

- **Review record: weak** until sealed messages exist.
- **Evidence: weak.** The checks that would back it haven't run.
- **Mechanisms: strong.**

### Stay at rung 0 until the checks have run, then move to rung 1

Agents keep drafting commit messages until the test-property checks and the review ledger exist and have run on several slices. Then the developer rules on moving to rung 1, where an agent commits on a work branch only with a message sealed from the developer's own prompt.

- **Review record: strong now, partial at rung 1.** At rung 1 the per-file staging record is gone, and a sealed message shows that the message was approved, not which files were reviewed, unless the seal is bound to the tree the developer saw.
- **Evidence: strong.** The move waits on data from those slices.
- **Mechanisms: partial.** They wait for rung 1.

### Stay at rung 0 indefinitely

- **Review record: strong.**
- **Evidence: partial.** Nothing ever tests whether more autonomy would hold.
- **Mechanisms: weak.**

## Selection

**Stay at rung 0 until the checks have run, then move to rung 1.** The move is the developer's ruling when its conditions are met, not a threshold fixed now: how many slices are enough depends on what those slices show. The cost it accepts is that mechanisms needing commits wait.

What it obligates:
- the rung recorded as a value only the developer writes, read from the base commit and never loosened in conversation, before any rung above 0;
- sealed commit messages, sealed to what the developer saw, built before rung 1; whether the seal binds the tree as well as the message is settled by the rung-1 ruling;
- a ruling by the developer on moving to rung 1 once the test-property checks and the ledger have run on several slices;
- at that move, the instructions and guards outside this repo that keep agents from committing changed to allow rung 1 on work branches, through a request to the repo that holds them.
