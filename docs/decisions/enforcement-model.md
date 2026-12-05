---
node: high-level-design
---

# Decision: How the process is enforced

## Context

The HLD's problem statement is that agents skip steps, and it planned "a small state machine" to enforce the parts they tend to skip. A phase state machine tracks where a slice is in LID's walk and blocks a transition that skips a step. The alternative is to protect the state that hooks record, and to check the *result* of each step at commit and pull-request time rather than the order the session took.

Several things bear on the choice ([process synthesis](../prior-art/2026-11-10-agentic-development-process-synthesis.md), stage 13 and Decision 3 of its open questions):

- **State an agent can't write.** Claude Code's sandbox confines shell writes, and permission rules confine the file tools; hooks run outside both. Hook-written state in a directory denied to both can't be rewritten by the agent, which removes the old objection that a state machine's state is the agent's to edit. The sandbox is untested on Linux here, absent from cloud sessions, and documented as "not a complete isolation boundary" [D].
- **Policing order has no evidence of paying.** One experience report found no gain on small and medium tasks from enforcing a phase order, at 4 to 8 times the cost on large ones [P: SSRN 7675938]. The test-first effects that depend on order alone are small ([test-first decision](test-first.md)). agentops withdrew its in-repo control plane [s].
- **A check of the result can't see a skipped step that leaves no trace**, which is the case a state machine covers.
- **Newer models follow complex instructions better**, so prose rules miss less than they did when the state machine was planned [dev: the developer's observation; not measured].

## Decision Elements

- **Missed steps caught** (major). A step skipped in a way that matters should be caught before it reaches the default branch.
- **Build and upkeep cost** (major). A state machine was the largest custom piece in the earlier plan.
- **Holds in every session** (moderate). Local sessions with the sandbox, sessions without it, and cloud sessions.
- **Friction on correct work** (moderate). A gate that blocks a legitimate path costs every slice.

## Options in the Domain

### A phase state machine in the session

Hooks keep the slice's phase in protected state and block a write or command that a transition doesn't allow, as DAW does with a declared transition graph [S].

- **Missed steps: strong** for steps the graph names, including those that leave no trace.
- **Cost: weak.** The largest custom piece, and every LID change means a change to the graph.
- **Every session: weak.** Its blocking needs protected state, so it holds only where the sandbox does; cloud sessions need result checks behind it anyway.
- **Friction: weak.** Legitimate back-edges (a spec gap found at integration walking back up the arrow) must each be modelled.

### Protected state plus checks of the result

The sandbox baseline comes first, with fixtures that attack it. Hooks record state into protected paths and give feedback in the session, at advisory strength. The gates are checks of the result at commit and pull-request time: added tests failed on the base tree, the green survives a source-only re-run, the review loop saw the final tree, and the like. A state machine is revisited only if the review ledger shows skipped steps that the result checks missed; it would then be a thin layer over protected state, gating only the transitions nothing else catches.

- **Missed steps: partial.** Strong for any step that leaves a result to check; a traceless skip is caught only by review or later evidence.
- **Cost: strong.** Each check is small and stands alone.
- **Every session: strong.** Result checks run in CI whatever session made the change.
- **Friction: strong.** Nothing blocks the order of work; only results are judged.

## Selection

**Protected state plus checks of the result.** It is the only option that holds in every session and avoids the largest custom build, and the evidence gives no reason to pay for enforcing order. The cost it accepts: a skipped step that leaves no trace in the result is caught only by review, and whether that happens often enough to matter is unknown until the ledger shows it.

What it forecloses: a phase state machine as a planned component, and blocking in-session hooks that track phase state. A hook that blocks one specific tool call on a deterministic rule, such as a guard against git commands that move a branch, is not a phase state machine and is not ruled out; which prose rules deserve such hooks, or a model-judged check like Probity's, is a separate question. Probity is not adopted as a phase gate.

What it obligates:
- the sandbox baseline, with attack fixtures, before any gate relies on protected state;
- the checks of the result, at commit time and in CI;
- in-session hooks that record state and give feedback without blocking phase transitions;
- a review of the ledger after several slices have run under the result checks, deciding whether a thin state layer is needed;
- the HLD drops "a small state machine" from what enforces the process.
