---
node: high-level-design
---

# Decision: Where the sandbox and permission settings live

## Context

The [enforcement decision](enforcement-model.md) relies on Claude Code's sandbox and permission rules to protect hook-written state. Claude Code reads settings from several tiers: managed settings on the machine (placed by an administrator, outside the user's and the repo's reach), the user's own settings, and the repo's settings files [D]. Where each key lives decides who can loosen it and which sessions get it.

What is known ([process synthesis](../prior-art/2026-11-10-agentic-development-process-synthesis.md), stage 13 and Decision 9 of its open questions):

- **Repo settings travel** with every clone and reach the template's consumers, but some sandbox keys can't be set from repo files at all, and a change under review could loosen the ones that can [D].
- **Managed settings win.** A key set there makes a repo's attempt to loosen it ignored [D]. A centrally managed, locked sandbox configuration has held up in the developer's sustained use on macOS and Windows [dev]. A solo developer has no administrator, so placing the file is a setup step on each machine.
- **User settings** sit between: per machine, without root, but writable by the user and by anything running as them.
- **Which key works at which tier is partly undocumented**, including the precedence of a write-deny inside the working directory [D]. Nothing here has been tested on Linux.
- **Cloud sessions** use none of the local files.

## Decision Elements

- **Can't be loosened from inside a session** (major) for the keys the protection depends on: no unsandboxed escape, fail if the sandbox is unavailable, and the write-deny on gate state.
- **Not cornered by an undocumented limit** (major). If a key turns out to work only at one tier, the design must still have somewhere to put it.
- **Reaches consumers** (moderate). Repos made from the template should get the portable parts without hand setup.
- **Setup effort** (minor).

## Options in the Domain

### Repo only

Everything in the repo's settings and the template's.

- **Can't be loosened: weak.** Some keys can't be set there, and the rest are editable by a change under review.
- **Not cornered: weak.** One tier.
- **Reaches consumers: strong.**
- **Setup: strong.**

### Split between repo and one machine tier

The repo carries the sandbox switch, the protected gate-state path, the permission denies and a SessionStart check that reports when the sandbox is off; the non-negotiable keys go in managed settings, or user settings if managed is impractical. This was the synthesis's recommendation.

- **Can't be loosened: strong** with managed settings.
- **Not cornered: partial.** A key that works only at the tier not chosen has nowhere to go.
- **Reaches consumers: strong** for the portable part.
- **Setup: partial.**

### All three tiers, each key where it works

Each key is placed at every tier where it is honoured and where its holder should control it. Managed settings hold the non-negotiable keys and are the authority for them. User settings mirror those keys, so a machine without the managed file, or a key that turns out to work only there, is still covered. The repo carries the portable parts listed above and the SessionStart check. The sandbox baseline's fixtures establish which tier honours each key, and the placement follows the result.

- **Can't be loosened: strong** where managed settings hold the key; the user copy is a fallback, not the guarantee.
- **Not cornered: strong.** Every key has a tier to fall back to.
- **Reaches consumers: strong** for the portable part, with the managed and user files documented for teams that adopt the pattern.
- **Setup: weak.** Two machine files to keep in step, and the tier tests to run on each Claude Code update.

## Selection

**All three tiers, each key where it works.** It is the only option strong on both major elements: managed settings give the keys a holder no session can override, and keeping user and repo placements available means an undocumented limit at one tier doesn't strand a key. The costs it accepts: two machine-level files that must agree, keys duplicated across tiers, and a test of each key at each tier that has to be rerun when Claude Code changes.

What it obligates:
- the sandbox baseline's fixtures record, for each key, which tiers honour it and which wins when tiers disagree, and the placement follows that record;
- the developer's machines carry the managed file with the non-negotiable keys, and user settings that mirror them; both are machine-level configuration the developer installs;
- the repo and the template carry the sandbox switch, the protected gate-state path, the permission denies and a SessionStart check that reports when the sandbox is not active or a non-negotiable key is missing;
- a guide for teams adopting the pattern, covering the managed file and the user fallback;
- cloud sessions rely on checks of the result, since none of these files reach them.
