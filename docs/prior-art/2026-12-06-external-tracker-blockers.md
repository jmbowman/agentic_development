# Prior art: resolving task blockers that live in other trackers (2026-12-06)

- **Effort:** full method, because the reference form and the resolver mechanism become a contract every consumer repo writes tasks against, which is expensive to change later.
- **Already known:** the developer had no particular candidates in mind and had dismissed none. Earlier notes had looked at several tools, and this search checked each of them again:
  - [beads](https://github.com/gastownhall/beads): its external dependencies point at another beads project, and its gate types are built in (verified in source, see the candidates table). Still borrow ideas.
  - [claude-zamu](https://github.com/dhh1128/claude-zamu): whether its "oracle" checks judge items in an outside tracker wasn't established (snippet only). Left unclassified.
  - [gitpm](https://github.com/yevheniidehtiar/gitpm): syncs project files with GitHub, GitLab or Jira and writes to them; no evidence of judging an outside reference. Rejected (H2).
  - [pm-jira](https://github.com/unbraind/pm-jira): rejected in the 2026-11-12 note; not re-read, since it pushes to Jira rather than reading state.
  - [jira-local](https://github.com/jollytoad/jira-local) and [delineate](https://github.com/cjw296/delineate): mirrors of Jira and Linear; not re-read, since a mirror doesn't resolve one reference.
  - [git-bug](https://github.com/git-bug/git-bug)'s bridges: import whole trackers rather than judge one reference. Borrow ideas only.

## Need and criteria

The task tool (the task-tracker skill's `tasks.py`) works out which tasks are ready from the task files. It is read-only, uses only the standard library plus a vendored YAML parser, and fails closed: anything it can't read keeps a task blocked. Today an `external_blockers` entry can be a GitHub issue or pull request (`gh:`), a task in another repo's backlog, or an outbox draft. The need is for a task to be blocked by something that has to happen somewhere else, and for the tool to judge that without built-in support for each tracker.

| Requirement (as proposed in AD-336) | Goal or means? | Underlying need |
|---|---|---|
| A `<scheme>:<ref>` blocker form | means | A written reference to an item outside this backlog that people and tools can both read |
| A resolver command declared in a repo file, with JSON on standard input and output | means | The tool judges an outside item's state without built-in support for each tracker |
| The same cache and fail-closed rules as `gh:` | means | A blocker that can't be read keeps its task blocked, and lookups aren't repeated on every run |
| Works for a team and in CI without credentials | goal | Developers with different access, and CI with none, all get an answer that is safe to act on |
| (Added by the developer during the search) A consistent way to name outside blockers, with how each back end is reached replaceable | goal | Sites differ in how they allow a tracker to be reached. Some allow a tracker only through an approved integration, such as an agent's MCP server, and forbid token-based CLIs. So the reference form and the readiness rules have to stay the same while the back end for a scheme is swapped per site or machine. The search shouldn't hinge on how any one tracker authenticates |

Common uses, as the developer gave them:

- U1: a task waits on a Jira issue being resolved. This is the most urgent case.
- U2: a task waits on a GitHub issue being closed as completed, or on a particular pull request being merged, in any repo. Also most urgent; `gh:` already covers it.
- U3: a task waits on a change being included in a release of another package. Other trackers (GitLab, Linear and the rest) are nice to have.

The request also requires the result to work for a team of several developers, and in CI with no credentials.

The design points left open for candidates to decide: the protocol shape, where the command is declared, the caching and failure policy, and how references are written.

**Hard criteria**

- **H1, license:** OSI-approved; compatible with Apache-2.0 if vendored or bundled; any OSI license if used as a separate program.
- **H2, read-only:** judges an item's state without writing to the outside tracker.
- **H3, extensible:** handles new kinds of outside item (a new tracker or a new condition) without changes to its core.
- **H4, no new dependency in the core:** usable as a separate program or as a protocol or convention, or vendorable as standard-library-only Python.
- **H5, unreadable is distinct:** tells "can't read" apart from "open" and "resolved", and without credentials it doesn't fail as a whole.

**Preferences**

- P1: covers Jira and GitHub.
- P2: covers the PR-merged and release-inclusion conditions.
- P3: batches lookups or caches them.
- P4: a local CLI, with no server.
- P5: maintained.
- P6: mature.
- P7: Renovate can keep it up to date.

## Verdict

**Inconclusive: the developer stopped the search after round 5,** while rounds were still adding serious candidates. Rounds 3 and 4 supplied the Jira and Linear back ends named in item 3 below. Round 5 added agent orchestrators with built-in wait conditions, each an idea to borrow, and one more Jira CLI ([jira-cli-plugin](https://github.com/maycon8609/jira-cli-plugin)), rejected for having no license. None of them changed the leading result.

What's missing, and the open leads:

- **Round 5's seeds, not yet snowballed:** [shoal](https://github.com/speediedan/shoal), [agent-fleet](https://github.com/k-k1/agent-fleet)'s watch engine, [jobshop](https://github.com/gfx-labs/jobshop), [swarm](https://github.com/SmartTechBrewery/swarm) and [J.A.R.V.I.S.](https://github.com/momoshub/J.A.R.V.I.S.). They are classified below, but no round searched from them.
- **Back ends reachable only through an agent's tool connection (an MCP server):** a CLI can't call them. The MCP Registry and PulseMCP routes, which the developer's added requirement triggered, weren't searched.
- **U3 for packages released outside GitHub releases** (PyPI, npm and the like): no back end was found or read.
- **libraries.io:** unavailable (key rejected).

**Leading result: a blend.** It is a small resolver interface of the task tool's own, whose back end for each scheme can be swapped.

1. **Custom piece, of medium size:**
   - a reference form that names an outside blocker the same way on every machine;
   - a resolver interface of the task tool's own, which keeps *unreadable* distinct and fails closed, as `gh:` does today;
   - a back end for each scheme that a site or machine can replace.

   The shape of the interface is AD-336's to design, and the table below lists the options the prior art shows: whether to batch, which answers to return, who declares the command, and how answers are cached.
2. **U2:** `gh`, which the repo already pins, through the existing GitHub lookup. **U3 for a package released on GitHub:** the same lookup would need extending with a release-containment check (listing the release tags and comparing each with the change's merge commit, as [git-released](https://github.com/liveappbase/released) does in `packages/core/src/find-release.ts:71-283` at 87114d6). Whether `gh` can do this was read only in docs. No new candidate is needed for the GitHub case.
3. **U1, and other trackers:** a back end for each site, behind the interface. The search found back ends for sites that allow a token-based CLI. Each needs only a small wrapper (the **wrap** route):
   - [jr](https://github.com/kmoneil/jr) (kmoneil/jr, Apache-2.0): auth, not found, permission, rate limit and server failures each get their own exit code (`internal/exitcode/exitcode.go:13-40` at e419bf1).
   - [AngelMsger/jira-cli](https://github.com/AngelMsger/jira-cli) (MIT): a finer-grained exit-code table (agent-cli-kit `errors/codes.go:1-74` at f0f9663).
   - [Steampipe](https://github.com/turbot/steampipe-export)'s export CLIs: many trackers, each through a plugin.
   - [glab](https://docs.gitlab.com/cli/issue/view/), [linear-cli](https://github.com/schpet/linear-cli) and [linearis](https://github.com/linearis-oss/linearis): GitLab and Linear. These three were read only at snippet depth.

   For a site that allows a tracker only through an agent's MCP server, the search found no back end (an open lead above). One idea for AD-452 to check is an interface that accepts answers an agent has fetched into the tool's cache. It isn't part of this result.

Option C from AD-336 (build nothing, and use human tasks or `defer_until`) stays the fallback for a tracker no resolver reaches. It doesn't serve U1: the tool would never notice the Jira issue being resolved.

**What the prior art settles, or points to, for AD-336's open design points.** These are inputs to the LLD, not decisions.

| Open point | What the prior art shows |
|---|---|
| Protocol shape | **Batched JSON lines:** one process per batch, a versioned handshake, one JSON object per line. Examples are [onetaskgraph](https://github.com/nickderobertis/onetaskgraph)'s stdio plugin protocol (`docs/plugin-protocol.md:36-221` at d80b171) and [git-annex](https://git-annex.branchable.com/design/external_special_remote_protocol/)'s external special remotes. **Capability negotiation:** [git credential helpers](https://raw.githubusercontent.com/git/git/master/Documentation/gitcredentials.adoc) run `git credential capability`, and [client-go exec plugins](https://raw.githubusercontent.com/kubernetes/website/main/content/en/docs/reference/access-authn-authz/authentication.md) must return the `apiVersion` they were sent. **Exit codes only:** [pi-dispatch](https://github.com/edgehero/pi-dispatch)'s wait profiles run one command per check (no shell, stdin closed, under a timeout) and read only its exit code. |
| The answers | `gh:` already keeps five outcomes apart: *open*; *closed*; *closed without its work done*; *not found*, which lint flags; and *unreadable*, including not looked up (task-tracker LLD, *GitHub lookup*). The precedents keep similar sets: [pi-dispatch](https://github.com/edgehero/pi-dispatch) has go, not yet (exit 3), never (exit 2) and could not tell (exit 1, any unknown code, a failure to start, a signal or a timeout), and holds a job on could-not-tell, so it fails closed (`worker/src/wait-check.mjs:43-79, 97-172`, `worker/src/exit-code.mjs:77-88`, `docs/wait-for.md:111-116, 127-182` at d154c03). [git-annex](https://git-annex.branchable.com/design/external_special_remote_protocol/) has CHECKPRESENT-SUCCESS, FAILURE and UNKNOWN. [stale-skips](https://github.com/stavares843/stale-skips) never turns a failed lookup into "open" (`src/lib/classify.ts:13-21` at 7066dbe). [todocheck](https://github.com/presmihaylov/todocheck) has open, closed, nonexistent and an error (`taskstatus.go`, `fetcher.go` at 8ae9332). [todo-by](https://github.com/alies-dev/todo-by) has Open, Fired, Failed and Unanswered (`src/issue.rs:266-278` at 0ca3d73). [Launchpad bug watches](https://ubuntu.com/docs/launchpad/user/explanation/feature-highlights/the-bug-tracker/) record why the last check failed (not found, connection error, private, unsupported tracker and others). |
| Mapping tracker states to "resolved" | [OSLC Change Management 3.0](https://docs.oasis-open-projects.org/oslc-op/cm/v3.0/os/change-mgt-spec.html) (section 2.9) maps each tracker's states onto a shared meaning rather than trusting state names. [tickler](https://github.com/PixiBixi/tickler) judges a Jira issue done by its status category, `statusCategory.key == "done"` (`LiveStatusParser.swift:1-141` at 6a48be3). [swarm](https://github.com/SmartTechBrewery/swarm) found the category alone wasn't enough: a blocker is finished when its status is the board's mapped done status *or* in the done category, after a custom done status outside that category was missed (issue #1327; `src/integrations/pm/jira/provider.ts:540-600` at 5bf50d6, snippet). [pytest_jira](https://github.com/rhevm-qe-automation/pytest_jira) uses configurable resolved statuses and resolutions, and keeps an issue unresolved when it is closed but not fixed in the version you need (docs, snippet). |
| Where the command is declared, and whether it's trusted | **Declared by the operator:** [pi-dispatch](https://github.com/edgehero/pi-dispatch) has the operator declare each check command by name and absolute path in the host's environment (`PI_WAIT_PROFILES=name:/abs/path`); a job only names the profile. **Declared in the repo, with a trust step:** [direnv](https://raw.githubusercontent.com/direnv/direnv/master/man/direnv.1.md) blocks a repo's `.envrc` until `direnv allow`. [Renovate](https://raw.githubusercontent.com/renovatebot/renovate/main/docs/usage/self-hosted-configuration.md) runs a repo's commands only if they match `allowedCommands`, which only the admin config can set. [mise](https://raw.githubusercontent.com/jdx/mise/main/docs/cli/trust.md) is weaker: a command typed in a terminal trusts the project config automatically, unless paranoid mode is on, and only non-interactive runs prompt, skip or fail. **Declared per user, with no trust step:** [git credential helpers](https://raw.githubusercontent.com/git/git/master/Documentation/gitcredentials.adoc); [Docker](https://raw.githubusercontent.com/docker/cli/master/docs/reference/commandline/login.md)'s `credHelpers`, which maps a registry to a helper name found on PATH; and kubeconfig [exec plugins](https://raw.githubusercontent.com/kubernetes/website/main/content/en/docs/reference/access-authn-authz/authentication.md). Kubernetes 1.35 lets a per-user kuberc allowlist those (docs only). |
| Caching and failure | [stale-skips](https://github.com/stavares843/stale-skips) caches the raw provider answer, never a verdict, keyed by the provider and not the credential, with a short time-to-live, and never caches errors (`src/lib/cache.ts:25-120`, `src/lib/lookup.ts:184-201` at 7066dbe). [client-go exec plugins](https://raw.githubusercontent.com/kubernetes/website/main/content/en/docs/reference/access-authn-authz/authentication.md) let the plugin say how long its answer holds (`expirationTimestamp`). [issue-watcher](https://github.com/radeklat/issue-watcher) caches only successful answers. [perturb](https://github.com/geuben/perturb) shows the cost of a long-lived cache on each machine: answers depend on which machine ran the check (docs only). |
| How references are written | No registered URI scheme names an issue tracker ([IANA registry](https://www.iana.org/assignments/uri-schemes/uri-schemes-1.csv), 461 entries read). Jira and Linear keys share one shape (`ABC-123`), so a bare key can't say which tracker it belongs to; a scheme or host prefix is needed. Precedents: [shoal](https://github.com/speediedan/shoal) writes `<kind>:<ref>` with the tracker inside the kind (`upstream:gh-issue:owner/repo#n`). [agent-fleet](https://github.com/k-k1/agent-fleet) writes `jira:<site>/<KEY>`, naming the Jira site, with a target such as `/category/done` (snippet). [fogcutter](https://github.com/DanielArndt/fogcutter) has `github-issue:`, `github-release:owner/repo>=v1.8.0` and `dep:` forms (`internal/scanner/scanner.go:260-368` at ba3cd5a). [stint](https://github.com/ianjamesburke/stint) types blockers by syntax (`@N`, `owner/repo@N`, `owner/repo:NNNN`) (snippet). [onetaskgraph](https://github.com/nickderobertis/onetaskgraph) uses `source:id`, split at the first colon. [GitLab](https://gitlab.com/gitlab-org/gitlab/-/raw/master/doc/user/markdown.md) has `[issue:group/project/123]`. [Launchpad](https://ubuntu.com/docs/launchpad/user/explanation/feature-highlights/the-bug-tracker/) and [Bugzilla "See Also"](https://github.com/bugzilla/bugzilla/blob/5.2/Bugzilla/BugUrl.pm) take a plain URL and parse it per tracker type. For releases, [purl](https://github.com/package-url/purl-spec/tree/main/docs/specification/standard) names a package release (`pkg:type/ns/name@version`), and [OSV](https://raw.githubusercontent.com/ossf/osv-schema/main/docs/schema.md) and [debbugs](https://www.debian.org/Bugs/server-control) record a "fixed in version" per package. |
| Batching | [flake8-jira-todo-checker](https://github.com/SimonStJG/flake8-jira-todo-checker) asks Jira about up to 100 keys in one `issuekey in (...)` JQL query. [todo-by](https://github.com/alies-dev/todo-by) sends up to 100 references per GitHub GraphQL request. [Launchpad](https://ubuntu.com/docs/launchpad/user/explanation/feature-highlights/the-bug-tracker/) switches to a batch query above a threshold. [jr](https://github.com/kmoneil/jr) batches with `issue list --jql 'key in (...)'`, though a default project in its context narrows the query (snippet). |
| CI without credentials | **GitHub:** REST answers anonymously ([fogcutter](https://github.com/DanielArndt/fogcutter)'s github-issue source, `internal/checker/checker.go:139-195`; [issue-watcher](https://github.com/radeklat/issue-watcher)), but GraphQL needs a token (docs only). The task tool's lookup uses `gh api graphql`, so with no token every `gh:` blocker in the blend reads as *unreadable* in CI. The fresh clone's cache is empty, so nothing fills the gap. If that goal needs real answers in CI, anonymous REST reads are the precedent. **Jira:** most Jira Cloud sites need credentials. Without them: [jr](https://github.com/kmoneil/jr) exits 4, its auth code, before sending any request (`internal/cli/session.go` at e419bf1); [Steampipe](https://github.com/turbot/steampipe-export) exits 1, the same as any other error, so only its message identifies it (`main.go:92-96` at 676528e); [ankitpokhrel/jira-cli](https://github.com/ankitpokhrel/jira-cli) and [atlassian-cli-for-agents](https://github.com/AlexSerbinov/atlassian-cli-for-agents) exit 1 on every failure. A wrapper can read all of these as *unreadable*, so tasks stay blocked. |

## Candidates and matrix

Ranked shortlist:

1. **[fogcutter](https://github.com/DanielArndt/fogcutter):** the only general-purpose external-blocker checker found. It has built-in GitHub issue, GitHub release, dependency and Snap sources, generic `command` and `http` sources, and JSON output. It ranks first as the only general-purpose resolver found, a verified near-fit that fails H2 and H5. Steampipe fails fewer hard criteria (H5 only), but it is a back end, not a resolver. It isn't the base because the task tool would still need its own mapping from scheme to command and its own cache, and fogcutter's generic sources report a failed read as *blocked* (see the gap comparison). It would become the base if it accepted a list of references and reported a failed read as an error in every source.
2. **[Steampipe](https://github.com/turbot/steampipe-export) export CLIs:** one binary per plugin, extended through plugins, read-only, querying Jira and GitHub items by key. It fails H5 as a whole: it has no anonymous mode, and a missing Jira key just drops a row. It is a back end, not a resolver interface. A Steampipe-only stack would change its rank.
3. **[onetaskgraph](https://github.com/nickderobertis/onetaskgraph):** has the cleanest protocol for out-of-process plugins. But it is a whole task-graph engine with no Jira source and no source for an arbitrary GitHub issue. A Jira source and a batch read would make it worth reconsidering as a host.
4. **[jr](https://github.com/kmoneil/jr) and [AngelMsger/jira-cli](https://github.com/AngelMsger/jira-cli):** the best Jira back ends found, for sites that allow a token-based CLI. They are Jira-only by design, so they are building blocks.
5. **[git-released](https://github.com/liveappbase/released):** answers U3 ("the first release tag that contains this commit or PR") for GitHub and GitLab. It is a building block for U3, but likely needs a token, since every tag lookup goes through GraphQL.
6. **[inkling](https://github.com/dpep/inkling), [issue-graph](https://github.com/vercel-labs/issue-graph) and [todo-by](https://github.com/alies-dev/todo-by):** each reads trackers, but has no extension point, and adding a tracker would be large (verified in source). They are kept as ideas to borrow.

| Candidate | Class | License (file at commit) | Reason |
|---|---|---|---|
| [fogcutter](https://github.com/DanielArndt/fogcutter) | borrow ideas | Apache-2.0 (`LICENSE`, canonical, at ba3cd5a) | Reference forms for GitHub issues and releases, and command and http escape hatches. A verified near-fit, but not the base (gap comparison) |
| [Steampipe export](https://github.com/turbot/steampipe-export) with the [Jira](https://github.com/turbot/steampipe-plugin-jira) and [GitHub](https://github.com/turbot/steampipe-plugin-github) plugins | build on (optional back end) | Apache-2.0, all three (`LICENSE`, canonical, at 676528e, 20063ac, 2cdcb71) | Plugin-extensible, read-only lookups by key; needs a wrapper for H5 |
| [jr](https://github.com/kmoneil/jr) | build on (Jira back end) | Apache-2.0 (`LICENSE`, canonical, at e419bf1) | JSON output, environment credentials, a stable exit-code table, a read-only build (docs) |
| [AngelMsger/jira-cli](https://github.com/AngelMsger/jira-cli) | build on (alternative Jira back end) | MIT (`LICENSE`, canonical, at 5195de5) | One exit code per failure category, with permission (403) apart from auth (401) (agent-cli-kit `errors/codes.go:1-74` at f0f9663, the kit's head; jira-cli pins v0.9.1). Has write commands |
| [linearis](https://github.com/linearis-oss/linearis) | build on (Linear back end, if wanted) | MIT (`LICENSE.md`, canonical, at 37c90fe) | JSON output; exit 42 for auth, while not found shares exit 1 with API errors (README and `src/common/output.ts`, snippet) |
| [onetaskgraph](https://github.com/nickderobertis/onetaskgraph) | borrow ideas | MIT (`LICENSE`, canonical, at d80b171) | Stdio plugin protocol: handshake, status categories, typed errors |
| [stale-skips](https://github.com/stavares843/stale-skips) | borrow ideas | MIT (`LICENSE`, canonical, at 7066dbe) | Fetching kept apart from judging; unknown is never open; caches raw answers. Trackers hard-coded (H3) |
| [git-released](https://github.com/liveappbase/released) | borrow ideas | MIT (`LICENSE`, canonical, at 87114d6) | First release containing a change, with distinct exit codes |
| [todo-by](https://github.com/alies-dev/todo-by) | borrow ideas | MIT (`LICENSE`, canonical, at 0ca3d73) | Per-reference outcome type; batched GraphQL; references on stdin |
| [inkling](https://github.com/dpep/inkling) | borrow ideas | MIT (`LICENSE`, canonical, at 0d6376f) | Separate exit codes for "can no longer be met" and "not found or not visible" |
| [issue-graph](https://github.com/vercel-labs/issue-graph) | borrow ideas | Apache-2.0 (`LICENSE`, canonical, at 1af890f) | Per-item FETCH_ERROR and NOT_FOUND; every tracker is built in |
| [workaround-tracker](https://github.com/bunny-therapist/workaround-tracker) | borrow ideas | Apache-2.0 (`LICENSE`, canonical, at b58b59e) | A checker interface that returns resolved, open or "not mine"; scans code; the CLI is closed to new trackers |
| [issue-watcher](https://github.com/radeklat/issue-watcher) | borrow ideas | MIT (`LICENSE`, canonical, at 2d4fa00) | Works anonymously; keeps errors apart from state; a `fixed_in(version)` release check |
| [todocheck](https://github.com/presmihaylov/todocheck) | borrow ideas | MIT (`LICENSE`, canonical, at 67e63a3) | Open, closed, nonexistent and error kept apart (`taskstatus.go` at 8ae9332); an IssueTracker interface over seven trackers, closed in its code (H3); scans comments |
| [shoal](https://github.com/speediedan/shoal) | borrow ideas | Apache-2.0 (`LICENSE`, canonical, at 85f756c) | Standard-library Python. Blockers and wait targets are written `<kind>:<ref>`, each kind with one resolver returning pending, resolved or unknown; a missing tool or bad output is unknown, never resolved. Kinds are an in-process registry (H3), and its modules import shoal internals (H4) |
| [pi-dispatch](https://github.com/edgehero/pi-dispatch) wait profiles | borrow ideas | MIT (`LICENSE`, canonical, at d154c03) | A four-outcome exit-code contract for check commands, failing closed on could-not-tell; commands declared by the operator, not by the job. pi-dispatch itself is a Node, BullMQ and Redis service |
| [agent-fleet](https://github.com/k-k1/agent-fleet) watch engine | borrow ideas | Apache-2.0 (`LICENSE`, canonical, at 81d7321) | `jira:<site>/<KEY>` subjects with a target status category; extra sources added as MCP servers (`watch_resolve`, `watch_poll`); "refused" kept apart from "not connected" (snippet). A self-hosted platform (H4) |
| [J.A.R.V.I.S.](https://github.com/momoshub/J.A.R.V.I.S.) watch checks | borrow ideas | Apache-2.0 (`LICENSE`, canonical, at 0c5b537) | Admin-supplied check commands with exit codes 0 ready, 1 not yet, 2+ broken; its helpers map a transient failed read to "not yet" |
| [swarm](https://github.com/SmartTechBrewery/swarm) | borrow ideas | Apache-2.0 (`LICENSE`, canonical, at 5bf50d6) | A Jira blocker is finished when its status is the board's mapped done status or in the done category (issue #1327, snippet). A server that writes to the board (H4, H2) |
| [jobshop](https://github.com/gfx-labs/jobshop) | borrow ideas | AGPL-3.0 (`LICENSE`, canonical, at 54332bd) | Typed wait conditions with a reason, owner and timeout on each; condition types are closed (H3); a server (H4) |
| [tickler](https://github.com/PixiBixi/tickler) | borrow ideas | MIT (`LICENSE`, canonical, at 6a48be3) | Jira status category as the "done" signal; existing CLIs as back ends; macOS only |
| [FrankLedo tickler plugin](https://github.com/FrankLedo/claude-skills/tree/main/plugins/tickler) | borrow ideas | MIT (`LICENSE`, canonical, at 1418ebd) | Keeps an item's last known state when one fetch fails; anonymous GitHub reads. Writes to trackers (H2) |
| [stint](https://github.com/ianjamesburke/stint) | borrow ideas | not read in full (MIT per crates.io and the LICENSE header) | Blockers typed by syntax; every blocker outside the repo always blocks; external references are only format-checked (snippet) |
| [Issuegraph](https://github.com/autnmy/issuegraph) | borrow ideas | not read in full (Apache-2.0 per npm) | An "under-read" state kept apart from "no edges", with typed hold codes (snippet) |
| [ShimGuard](https://github.com/RudrenduPaul/ShimGuard) | borrow ideas | not read in full (MIT per PyPI) | Verdicts MATCH, MISMATCH and UNVERIFIED, exit 2 on a network error; GitHub only (snippet) |
| [Jezda IExternalTaskProvider](https://github.com/jezda-solutions/common-libs/tree/main/Jezda.Common.Integrations.Abstractions) | borrow ideas | MIT (`LICENSE.txt`, canonical, at a93d177; holder left as the template's placeholder) | A table, per tracker, of which HTTP answers mean "credentials rejected" and which mean "could not check" (a rate limit, an IP block, a sign-in page). A closed provider enum in .NET (H3, H4) |
| [do-it-later](https://github.com/zl190/do-it-later) | borrow ideas | MIT (`LICENSE`, canonical, at d827c64) | Deferred items with a shell check command. A non-zero exit can't be told from "not yet" (H5, snippet) |
| [issue-watch](https://github.com/zirkelc/issue-watch) | borrow ideas | not read in full (MIT per npm) | GitHub TODO references with close reasons and a release check; needs a token (snippet) |
| [phpstan-todo-by](https://github.com/staabm/phpstan-todo-by) | borrow ideas | MIT (`LICENSE`, canonical, at d2d449a) | A Composer package version as a release-inclusion condition; trackers fixed (H3) |
| [jgh](https://github.com/formich/jgh) | borrow ideas | MIT (`LICENSE`, canonical, at 269d350) | Standard-library Python linking Jira issues to GitHub PRs; caches final Jira statuses for 72 hours (snippet) |
| [issuechecker](https://github.com/usefulness/issuechecker) | borrow ideas | MIT (`LICENSE`, canonical, at 9dc8b05) | GitHub and YouTrack issue links in source files (snippet) |
| [todoordie](https://github.com/edavidaja/todoordie) | reject | MIT (`LICENSE.md`, canonical, at 5e0cefe) | An R package (H4); an API error can't be told from the deliberate stop that signals "resolved" (H5) |
| [flake8-jira-todo-checker](https://github.com/SimonStJG/flake8-jira-todo-checker) | borrow ideas | GPL-3.0-or-later (`LICENSE`, canonical, at ab9eb52) | Batched JQL key lookup; a Jira-only flake8 plugin |
| [pytest_jira](https://github.com/rhevm-qe-automation/pytest_jira) | borrow ideas | GPL-2.0 (`LICENSE`, canonical, at 73072ab) | Resolved statuses and resolutions, and version-aware "resolved" |
| [git-annex external special remotes](https://git-annex.branchable.com/design/external_special_remote_protocol/) | borrow ideas | not read (protocol design page) | A presence check with three answers; URI schemes claimed by helpers |
| [Launchpad bug watches](https://ubuntu.com/docs/launchpad/user/explanation/feature-highlights/the-bug-tracker/) | borrow ideas | AGPL-3.0 per file headers (LICENSE not read) | Remote-tracker state with recorded failure reasons; per-tracker adapters in the same process |
| [OSLC Change Management 3.0](https://docs.oasis-open-projects.org/oslc-op/cm/v3.0/os/change-mgt-spec.html) | borrow ideas | OASIS IPR policy, partly Apache-2.0 (docs) | State meaning kept apart from state names |
| [git credential helpers](https://raw.githubusercontent.com/git/git/master/Documentation/gitcredentials.adoc), [Docker credential helpers](https://raw.githubusercontent.com/docker/cli/master/docs/reference/commandline/login.md), [client-go exec plugins](https://raw.githubusercontent.com/kubernetes/website/main/content/en/docs/reference/access-authn-authz/authentication.md), [Terraform `external`](https://raw.githubusercontent.com/hashicorp/terraform-provider-external/main/docs/data-sources/external.md) | borrow ideas | not read (design docs) | Helper-command protocols: where helpers are declared, capabilities, expiry. Terraform's has no "unknown" answer |
| [direnv](https://raw.githubusercontent.com/direnv/direnv/master/man/direnv.1.md), [mise trust](https://raw.githubusercontent.com/jdx/mise/main/docs/cli/trust.md), [Renovate `allowedCommands`](https://raw.githubusercontent.com/renovatebot/renovate/main/docs/usage/self-hosted-configuration.md) | borrow ideas | not read (design docs) | A trust step for commands declared in a repo; mise's is skipped when a command is typed in a terminal |
| [beads](https://github.com/gastownhall/beads) | borrow ideas | MIT (`LICENSE`, canonical, at c9d5848) | External dependencies name a capability another beads project provides; gate types are built in, so an unknown type continues (H3) |
| [perturb](https://github.com/geuben/perturb) | borrow ideas | MIT (`LICENSE`, canonical, at 9dcfd9f) | A per-machine cache makes answers depend on which machine ran the check (its issue #51, docs only) |
| [gitpm](https://github.com/yevheniidehtiar/gitpm) | reject | MIT (`LICENSE:1-21` at 00f6d1c, per the 2026-11-12 note) | Syncs with trackers and writes to them (H2; this search's reading was a snippet; the 2026-11-12 note read its source) |
| [git-bug](https://github.com/git-bug/git-bug) bridges | borrow ideas | not read (GPL-3.0-or-later per its Homebrew formula) | Bridges import whole trackers rather than judge one reference (snippet) |
| [Bugwarrior](https://github.com/GothenburgBitFactory/bugwarrior) | borrow ideas | not read (GPL-3.0 per metadata) | Pulls many trackers into Taskwarrior through a module per service; mirrors rather than resolves (snippet) |
| [jira-cli](https://github.com/ankitpokhrel/jira-cli) (ankitpokhrel) | reject | MIT (`LICENSE`, canonical, at 9b593fd) | Every failure exits 1, and it needs a config file (H5 for a back end) |
| [atlassian-cli-for-agents](https://github.com/AlexSerbinov/atlassian-cli-for-agents) | borrow ideas | MIT (`LICENSE`, canonical, at 9900275) | A standard-library Python Jira read in a few calls; every failure exits 1 |
| [glab](https://gitlab.com/gitlab-org/cli) | build on (GitLab back end, if wanted) | MIT (`LICENSE`, canonical, at main on 2026-12-06; no commit recorded) | `glab issue view -F json` reads one issue; reads public projects without a token; every error exits 1 (snippet) |
| [linear-cli](https://github.com/schpet/linear-cli) | build on (Linear back end, if wanted) | ISC (`LICENSE`, canonical, at c8d98b7) | `linear issue view ... --json` reads one or more issues; auth by API key (snippet) |
| [acli](https://developer.atlassian.com/cloud/acli/reference/commands/jira-workitem-view/), Atlassian's CLI | reject | none: closed source under Atlassian's terms (docs) | Fails H1 |
| [go-jira](https://github.com/go-jira/jira) | reject | Apache-2.0 (`LICENSE`, canonical, at 748b7d5) | Last release 2020; prompts for a password on an anonymous response (snippet) |
| [wait-for-github](https://github.com/grafana/wait-for-github), [todo-scan](https://github.com/sotayamashita/todo-scan), [pytest-github](https://github.com/jlaska/pytest-github), [todo-or-die](https://github.com/davidpdrsn/todo-or-die) | reject | AGPL-3.0 (`COPYING`, at b13ee62); MIT (at 6984260); MIT (at a8bc858); MIT (at a23d80b), each canonical | They fail open, or treat a failed read as "still open" |
| [Softwire/todo-checker](https://github.com/Softwire/todo-checker), [credo_todo_or_die](https://github.com/cheerfulstoic/credo_todo_or_die), [todo-curator](https://github.com/rigetti/todo-curator), [jira-cli-plugin](https://github.com/maycon8609/jira-cli-plugin), [omni](https://github.com/GSA-TTS/omni) | reject | no license (first four); CC0 (omni) | Fail H1 |
| [rvben/jira-cli](https://github.com/rvben/jira-cli) | reject until licensed | no LICENSE file; only Cargo.toml says MIT | A Jira CLI with documented exit codes; fails H1 as it stands |
| [Unito](https://unito.io/llms.txt), Exalate (no link found), [Getint](https://www.getint.io/) (hosted) | reject | commercial | Two-way sync that writes to both trackers (H2) |

Not matching the need, and not classified: [issue-parser](https://github.com/semantic-release/issue-parser) (reference parsing only), [sofq/jira-cli](https://github.com/sofq/jira-cli) and [jiro](https://github.com/timonwong/jiro) (other young Jira CLIs; jiro serves Data Center only), and [emaxe/jira-skill](https://github.com/emaxe/jira-skill) (a single-file Python Jira client with coarse exit codes). [claude-zamu](https://github.com/dhh1128/claude-zamu) is unclassified (see *Already known*).

**Matrix, hard criteria.** `ext` stands for extensible. Its size and addition point are given in the cell or under *Gaps and routes*.

| Candidate | H1 | H2 | H3 | H4 | H5 |
|---|---|---|---|---|---|
| [fogcutter](https://github.com/DanielArndt/fogcutter) | native | ext, small: `-dry-run` plus a config the caller writes (`cmd/fogcutter/main.go:211-219`) | native through the `command` and `http` sources (`internal/checker/checker.go:375-458`); a first-class source type is large | native (separate Go binary) | ext, medium, place in code (`checker.go:403-405, 438-444, 256-283`) |
| [Steampipe export](https://github.com/turbot/steampipe-export) | native | native (`jira/table_jira_issue.go`; listing over the GitHub plugin) | native (plugins) | native (one binary per plugin) | ext, small: a wrapper reads exit 1 as all unreadable and a missing row as not found |
| [onetaskgraph](https://github.com/nickderobertis/onetaskgraph) | native | native (docs) | ext, medium: a stdio plugin per tracker (`crates/onetaskgraph-core/src/subprocess/plugin.rs:97-118`) | native | native: `task: null` for missing, a typed error envelope (`docs/plugin-protocol.md:2470-2506`) |
| [jr](https://github.com/kmoneil/jr) | native | native (reader build; docs) | unsupported: Jira only by design | native | native (`internal/exitcode/exitcode.go:13-40`) |
| [AngelMsger/jira-cli](https://github.com/AngelMsger/jira-cli) | native | unverified: has write commands; the kit's read-only mode wasn't read | unsupported: Jira only by design | native | native (agent-cli-kit `errors/codes.go:1-74`) |
| [linearis](https://github.com/linearis-oss/linearis) | native | unverified | unsupported: Linear only | native | partial (snippet): exit 42 for auth; not found shares exit 1 |
| [git-released](https://github.com/liveappbase/released) | native | native (`packages/core/src/providers/github/client.ts:37-84, 130-285`) | unsupported: GitHub and GitLab only | native (Node 22) | partial: exit codes split, but needs a token for GraphQL |
| [stale-skips](https://github.com/stavares843/stale-skips) | native | native | unsupported (`src/lib/lookup.ts:1-13`) | unsupported: its input is test files | native (`src/lib/classify.ts:13-21`) |
| [inkling](https://github.com/dpep/inkling) | native | native (docs and grep) | unsupported: large (`src/lib.rs:1-21`) | native | ext, small, place in code (`src/wait.rs:161-189`) |
| [issue-graph](https://github.com/vercel-labs/issue-graph) | native | native (grep plus docs) | unsupported: large (`src/cli.ts:473-532`) | native | partial: per item yes, but a gh auth failure fails the run (`src/github.ts:263-271`) |
| [todo-by](https://github.com/alies-dev/todo-by) | native | native (`src/issue.rs:293-410`) | unsupported: large (`src/config.rs:155-202`) | native | partial: open and unanswered give the same per-item output (`src/main.rs:548-572`) |
| [workaround-tracker](https://github.com/bunny-therapist/workaround-tracker) | native | native (`issue_checker/_github.py:43-68`) | unsupported through the CLI: large (`common.py:51-67`, `_manager.py:52-74`) | native as a separate program | unsupported through the CLI: HTTP errors abort the run (`_github.py:66`) |
| [pi-dispatch](https://github.com/edgehero/pi-dispatch) wait profiles | native | depends on the operator's script | native: a new condition is a new script (`docs/wait-for.md:14-24`) | native as a convention; the queue itself is a service | native (`worker/src/wait-check.mjs:43-79`) |

**Matrix, preferences.**

| Candidate | P1 Jira+GitHub | P2 merged / release | P3 batch or cache | P4 local CLI | P5 maintained | P6 mature | P7 Renovate |
|---|---|---|---|---|---|---|---|
| [fogcutter](https://github.com/DanielArndt/fogcutter) | partial: GitHub native; Jira only through http or a command | native: merged, and a release at or above a version (`checker.go:139-289`) | unsupported: no cache (listing, whole clone) | native | native: pushed 2026-11-26, release-please releases | unverified: first release in 2026 | unverified |
| [Steampipe export](https://github.com/turbot/steampipe-export) | native: `status_category`; GitHub state, `state_reason`, merged | partial: merged; no release containment | partial: a `key in (...)` batch; no cache (`main.go:119-120, 179-184`) | native | unverified | unverified | unverified: binaries come from each plugin repo's releases |
| [onetaskgraph](https://github.com/nickderobertis/onetaskgraph) | unsupported: no Jira or GitHub-issue source | unsupported | unsupported: no batch method (snippet) | native | unverified | unverified | unverified |
| [jr](https://github.com/kmoneil/jr) | partial: Jira only | unverified | partial: JQL batch (snippet) | native | native: pushed 2026-11-25 | unverified | unverified |
| [AngelMsger/jira-cli](https://github.com/AngelMsger/jira-cli) | partial: Jira only | unverified | unverified | native | native: pushed 2026-11-29 | unverified | unverified |
| [linearis](https://github.com/linearis-oss/linearis) | unsupported: Linear only | unverified | unverified | native | native: pushed 2026-12-07 | unverified | native: has a `renovate.json` (its own updates) |
| [git-released](https://github.com/liveappbase/released) | partial: GitHub only | native: release containment | native: 30-minute file cache | native | unverified | unverified | unverified |
| [stale-skips](https://github.com/stavares843/stale-skips) | native: Jira, Linear and GitHub | partial: merged, no release | native (`src/lib/cache.ts:25-120`) | native | native: pushed 2026-12-06 | partial: version 0.1.0, not yet on npm | unverified |
| [inkling](https://github.com/dpep/inkling) | partial: one-shot checks for GitHub PRs only | partial | unverified | native | unverified | unverified | unverified |
| [issue-graph](https://github.com/vercel-labs/issue-graph) | native | partial: no close reason | partial | native | unverified | unverified | unverified |
| [todo-by](https://github.com/alies-dev/todo-by) | partial: GitHub only | partial: no close reason (contradicts its design) | native: batches of 100 | native | unverified | unverified | unverified |
| [workaround-tracker](https://github.com/bunny-therapist/workaround-tracker) | partial: GitHub and GitLab | unverified | unverified | native | unverified | unverified | unverified |
| [pi-dispatch](https://github.com/edgehero/pi-dispatch) wait profiles | unsupported: no tracker reads of its own; the operator's scripts do them | unsupported | unsupported: no cache of answers (docs) | unsupported: a queue service | unverified | unverified | unverified |

**Blends considered.**

- **fogcutter alone as the resolver behind the task tool.** It would still need Jira through its `command` source, so a Jira CLI anyway, and it would inherit fogcutter's failed-read gap.
- **Steampipe alone as the back end for every scheme.** It adds a binary per tracker and needs a wrapper for H5. Its credential behaviour is no worse than the blend's: both need a token for GitHub in CI.
- **onetaskgraph as the host.** See the gap comparison.

The leading blend keeps `gh` (already pinned) for GitHub, leaves the Jira back end to each site, and puts the shared rules (the answers, the cache, fail closed) in the task tool, where they already exist for `gh:`.

**Scenario walk** (the blend, against [fogcutter](https://github.com/DanielArndt/fogcutter) and [onetaskgraph](https://github.com/nickderobertis/onetaskgraph) as bases):

- **U1, a Jira issue:** the blend calls the site's Jira resolver ([jr](https://github.com/kmoneil/jr) behind a wrapper, say; no back end was found for a site that allows Jira only through an MCP server) for the `jira:` references, and judges each issue resolved by one of the mapping rules in the open-points table (the status category alone missed swarm's custom done status). fogcutter could only reach Jira through its `http` source, with a token written into the config file, or its `command` source (a Jira CLI again), and would report a 401 as *blocked*. onetaskgraph would need a Jira plugin written first.
- **U2, a GitHub issue or PR:** unchanged; the existing `gh:` lookup with its cache. fogcutter covers it too; onetaskgraph doesn't.
- **U3, a release containing a change:** for a package released on GitHub, the blend would extend the GitHub lookup with a release-containment check (docs only so far). fogcutter's `github-release:` form needs the version named, and its tag fallback reports a failed read as blocked. [git-released](https://github.com/liveappbase/released) answers "first release containing" directly, but needs Node and probably a token. For packages released elsewhere, nothing was found (an open lead).
- **CI with no credentials:** in the blend, every `gh:` blocker and every Jira blocker reads as *unreadable*, so the tasks stay blocked and `check` doesn't fail on readiness. Readiness in CI then says little about outside blockers. fogcutter's GitHub REST reads would answer anonymously, but its http and command sources report blocked. onetaskgraph depends on each plugin.
- **A team where only some developers have Jira access:** each machine's resolver reads that machine's credentials. Developers without access see *unreadable*. One option the trust precedents suggest is that the repo names a resolver and each machine supplies the program (as with Docker's `credHelpers` or pi-dispatch's profiles), so nobody runs a command another developer put in the repo without a trust step.
- **A site that replaces a back end:** the repo's tasks keep `jira:` references, and the site points the `jira` resolver at its own program. Readiness and cache rules don't change; only the program does.
- **A fresh CI clone:** the cache is empty, so the resolvers run, or the blockers show *not looked up* under `--offline`. No result depends on one machine's long-lived cache, which is perturb's failure.
- **An automated upgrade PR:** a back end such as jr, pinned through mise's `github:` backend, is updated by Renovate like the repo's other tools (P7, unverified for jr). fogcutter could be pinned the same way.
- **A new requirement, such as a Linear blocker:** add a resolver for the `linear:` scheme ([linearis](https://github.com/linearis-oss/linearis) or Steampipe behind a wrapper). The task tool doesn't change.

## Near-fits and gaps

### Near-fit classes

| Class (hard criteria its members fail) | Member | Verified | After the reading |
|---|---|---|---|
| H2, H5 | [fogcutter](https://github.com/DanielArndt/fogcutter) | yes | verified near-fit (H2 small, wrap; H5 medium, place in code) |
| H5 | [Steampipe export](https://github.com/turbot/steampipe-export) | yes | verified near-fit (H5 small, wrap) |
| H3 (as a whole solution) | [onetaskgraph](https://github.com/nickderobertis/onetaskgraph) | yes | verified near-fit (H3 medium, extend through a stdio plugin) |
| H3, H5 | [inkling](https://github.com/dpep/inkling) | yes | excluded: H3 unsupported, a large addition (`src/lib.rs:1-21`; `src/main.rs:1038-1072`) |
| H3, H5 | [workaround-tracker](https://github.com/bunny-therapist/workaround-tracker) | yes | excluded: H3 through the CLI is large (`common.py:51-67`, `_manager.py:52-74`). The library route is small, but it is an in-process import with dependencies, which H4 rules out |
| H3, H5 | [todo-by](https://github.com/alies-dev/todo-by) | yes | excluded: H3 unsupported, a large addition (`src/config.rs:155-202`; `src/scanner.rs:329-394`) |
| H3, H5 | [issue-graph](https://github.com/vercel-labs/issue-graph) | yes | excluded: H3 unsupported, a large addition (`src/cli.ts:473-532`) |
| H3, H4 | [stale-skips](https://github.com/stavares843/stale-skips) | yes | excluded: H3 and H4 unsupported (`src/lib/lookup.ts:1-13`; package.json) |

### Gaps and routes

| Candidate | Gap | Class of gap | Addition point or evidence | Size | Routes open (size by each) | Recommended |
|---|---|---|---|---|---|---|
| [jr](https://github.com/kmoneil/jr) | Speaks the task tool's resolver interface | additive | its public CLI (`jr issue get`, `--format json`, exit codes in `internal/exitcode/exitcode.go:13-40` at e419bf1); public extension point | small | wrap (small) | wrap |
| [jr](https://github.com/kmoneil/jr) | Batch reads across projects | additive | `issue list --jql 'key in (...)'` batches, but a default project in jr's context narrows the query (`internal/resource/issue/commands.go` at e419bf1, snippet); public extension point | small | wrap (small): the wrapper clears the project context, or calls once per project | wrap |
| [Steampipe export](https://github.com/turbot/steampipe-export) | H5: no credentials, or a missing key | additive | its public CLI: exit 1 with the error on stdout (`main.go:92-96` at 676528e); a missing key is a missing row (`jira/table_jira_issue.go:529-538` at 20063ac) | small | wrap (small) | wrap |
| [Steampipe export](https://github.com/turbot/steampipe-export) | GitHub reads in CI with no token | not classified: the reason against this finalist as the base is already given | no anonymous mode (`github/utils.go:176-250` at 2cdcb71); the blend's `gh` lookup needs a token too | | | |
| [Steampipe export](https://github.com/turbot/steampipe-export) | U3, release containment | not classified: the reason against this finalist as the base is already given | `github_issue` and `github_pull_request` expose state and merged only (`github/table_github_pull_request.go:44-52` at 2cdcb71) | | | |
| [fogcutter](https://github.com/DanielArndt/fogcutter) | H2 | additive | `-dry-run`, `-config` and `-format` flags (`cmd/fogcutter/main.go:211-219` at ba3cd5a); public extension point. Unset `GITHUB_OUTPUT` and `GITHUB_STEP_SUMMARY` (`main.go:369-372`) | small | wrap (small) | wrap |
| [fogcutter](https://github.com/DanielArndt/fogcutter) | H5 in the http, command and release-tag-fallback sources | additive | `internal/checker/checker.go:403-405`, `:438-444` and `:256-283` at ba3cd5a; place in code | medium | contribute upstream (medium), fork (medium) | contribute upstream as a pull request, with a fork until it is merged; Conventional Commits title |
| [fogcutter](https://github.com/DanielArndt/fogcutter) | Accepts a list of references from the caller | additive | a temporary `-config` file the caller writes, or one `-spec` per run; no stdin (`cmd/fogcutter/main.go:207-306` at ba3cd5a); public extension point | small | wrap (small) | wrap |
| [fogcutter](https://github.com/DanielArndt/fogcutter) | Caching | additive | in the caller: the task tool's existing cache; public extension point (the JSON report) | small | wrap (small) | wrap |
| [fogcutter](https://github.com/DanielArndt/fogcutter) | U1 without a token in a file | additive | the `command` source calling a Jira CLI (`checker.go:430-458`); public extension point | small, plus a Jira back end | extend (small) | extend |
| [onetaskgraph](https://github.com/nickderobertis/onetaskgraph) | U1, a Jira source | additive | stdio plugin (`crates/onetaskgraph-core/src/subprocess/plugin.rs:97-118` at d80b171); public extension point | medium | extend (medium) | extend |
| [onetaskgraph](https://github.com/nickderobertis/onetaskgraph) | U2 for an arbitrary GitHub issue, U3, batch reads, a trust step | not classified: the reason against this finalist is already given | | | | |

### Upstream receptiveness

#### [fogcutter](https://github.com/DanielArndt/fogcutter)

| Field | Value | Read on |
|---|---|---|
| Outside merges | Of 20 closed pull requests: 20 merged; 0 of the merged from outside, median n/a; 0 from outside closed unmerged | 2026-12-06 |
| Outside requests | Of 13 closed issues: 0 from outside; 0 of those closed as completed | 2026-12-06 |
| Open backlog | 1 open pull request; median age of those from outside n/a | 2026-12-06 |
| The gap's issue | none found: `repo:DanielArndt/fogcutter error command source` and `repo:DanielArndt/fogcutter unreadable resolved error status`, open and closed, issues and pull requests together, returned only Dependabot PRs #39 and #32 | 2026-12-06 |
| Contribution policy | Archived: no. Pull requests: accepted (`pull_request_creation_policy: all`). Issues: accepted. `CONTRIBUTIONS.md:3` welcomes bug fixes, feature suggestions and documentation. `CONTRIBUTIONS.md:9` requires Conventional Commits for commit messages and PR titles "whether written by people or by automated agents". `CONTRIBUTIONS.md:65-76` is the PR checklist (tests, `make all`). No issue or pull-request templates; the owner has no `.github` repository. Nothing about AI-assisted code beyond `:9`. Read at ba3cd5a | 2026-12-06 |

Answers: 1 no, 2 yes, 3 yes, 4 no, 5 no, 6 no, 7 no. Upstream isn't unreceptive; nobody outside has tried a contribution yet. The recommendation for the H5 gap is to contribute upstream as a pull request, with a fork carrying the change until it is merged. Conditions: a Conventional Commits title, and tests with the change. The leading result doesn't build on fogcutter, so this record matters only if the developer chooses fogcutter as a back end.

### Gap comparison

This comparison ran before the developer stopped the search.

| Finalist | What the custom pieces would duplicate of it | Why it isn't the better base |
|---|---|---|
| [fogcutter](https://github.com/DanielArndt/fogcutter) | The "run a command or HTTP probe, judge the answer" dispatch (its `command` and `http` sources), and the GitHub issue and release checks | As the base, the task tool would still write its own mapping from references to fogcutter specs, its own cache, and a Jira back end behind the `command` source, so the custom piece barely shrinks. In exchange, every reference goes through a second config format and a Go binary. Its can't-read gap sits in exactly the sources that every tracker other than GitHub would use, and only upstream or a fork can close it (medium). Its release check needs the version named, while the blend would extend the GitHub lookup with a release-containment check (docs only so far). |
| [Steampipe export](https://github.com/turbot/steampipe-export) | The per-tracker reads | It supplies back ends, not the dispatch or the answers, so the custom piece is the same either way. As every scheme's back end, it would need a binary per tracker and a wrapper. The blend keeps it as an optional back end rather than the base. |
| [onetaskgraph](https://github.com/nickderobertis/onetaskgraph) | The protocol: handshake, status categories, error envelope | Each tracker needs a plugin anyway, the same work as a resolver command, so the custom piece duplicates only the protocol layer. To use it, the task tool would run a whole second task engine to read one item's state: one with its own configuration found by walking up from the working directory, and no trust step seen (snippet). Its plugins must implement a handshake from a 2,897-line protocol (medium for each tracker); there is no batch method; and its ids name configured sources, not trackers. Its additions together (Jira, GitHub issue and release plugins: at least medium) exceed the custom piece (medium). So the blend borrows the protocol's ideas rather than its engine. |

Finalists with no additive gap: none. Verified candidates rejected on a ground that isn't a gap: [jira-cli](https://github.com/ankitpokhrel/jira-cli) (exits 1 on every failure, which a resolver could only read as unreadable; jr is better). [acli](https://developer.atlassian.com/cloud/acli/reference/commands/jira-workitem-view/) was rejected on its docs (license), not verified in source.

## Limitations checked in source

Verified:

- **[fogcutter](https://github.com/DanielArndt/fogcutter) (at ba3cd5a):**
  - `-config` and `-spec` accept references from the caller, and nothing comes on stdin (`cmd/fogcutter/main.go:207-306`). If no `-config` is given, `.github/blockers.yaml` in the working directory is loaded.
  - On-resolved actions write to GitHub unless `-dry-run` is given (`internal/action/action.go:248-252, 332-336, 402-406, 442-446, 490-494`).
  - The http and command sources report a failed read as blocked (`internal/checker/checker.go:403-405, 438-444`). The github-release tag fallback swallows its errors (`:256-283`).
  - The github-issue source sets an error on any non-200 answer, and runs anonymously when no token is set (`:139-195`).
  - The http source sends its configured headers as literal values (`:375-428`).
  - No lookup cache (listing: `grep -rniI -e cache -e etag -e If-None-Match` over the clone).
- **[Steampipe](https://github.com/turbot/steampipe-export) (export at 676528e, Jira plugin at 20063ac, GitHub plugin at 2cdcb71):**
  - With no credentials the whole run fails, with exit 1, for both plugins (`main.go:92-96`). GitHub has no anonymous mode (`github/utils.go:176-250`).
  - A missing Jira key is a missing row, with exit 0 (`jira/table_jira_issue.go:529-538`).
  - `jira_issue` has a `status_category` column but no resolution column (`:82-93`).
  - No cache across runs (`main.go:119-120, 179-184`).
  - Read-only: no mutation calls (listing over `github/*.go`).
- **[jr](https://github.com/kmoneil/jr) (at e419bf1):** stable exit codes 0, 4, 5, 6, 8 and 9 (`internal/exitcode/exitcode.go:13-40`). With no credential it exits 4 before sending any request (`internal/cli/session.go`).
- **[AngelMsger/jira-cli](https://github.com/AngelMsger/jira-cli):** one exit code per failure category: 4 auth, 5 permission, 6 not found, 7 rate limit, 8 network, 9 server (agent-cli-kit `errors/codes.go:1-74` at f0f9663, the kit's head; jira-cli at 5195de5 pins v0.9.1 and re-exports them in `pkg/errors/errors.go:9-14, 56-80`).
- **[onetaskgraph](https://github.com/nickderobertis/onetaskgraph) (at d80b171):** stdio framing, handshake and error envelope (`docs/plugin-protocol.md:36-221, 2470-2506`); no Jira crate (listing of `crates/`).
- **[inkling](https://github.com/dpep/inkling) (at 0d6376f):**
  - `wait` refuses Jira keys (`src/main.rs:1386-1397`).
  - With timeout 0, a failed read exits 4, the same code as "still open" (`src/wait.rs:161-189`).
  - With no token, the run fails with exit 2 (`src/main.rs:1049-1053`).
- **[issue-graph](https://github.com/vercel-labs/issue-graph) (at 1af890f):** per-item FETCH_ERROR and NOT_FOUND, but a gh auth failure fails the whole run (`src/github.ts:131-171, 263-286`). Its node query reads no close reason (`src/github.ts:53-83`).
- **[todo-by](https://github.com/alies-dev/todo-by) (at 0ca3d73):** an Outcome type (`src/issue.rs:266-278`); references accepted on stdin (`src/main.rs:1123-1138`); no hook other than `version-cmd` (`src/config.rs:155-202`).
- **[workaround-tracker](https://github.com/bunny-therapist/workaround-tracker) (at b58b59e):** a missing token raises KeyError (`issue_checker/_manager.py:55-56`); the token is sent in a header named `Bearer`, not `Authorization` (`issue_checker/_github.py:43-68`).
- **[git-released](https://github.com/liveappbase/released) (at 87114d6):**
  - Read-only (`packages/core/src/providers/github/client.ts:37-84, 130-285`).
  - Finds the earliest tag containing the commit by compare (`packages/core/src/find-release.ts:71-283`).
  - Lists tags only through GraphQL.
- **[stale-skips](https://github.com/stavares843/stale-skips) (at 7066dbe):**
  - Unknown is never open (`src/lib/classify.ts:13-21`).
  - Caches raw answers and never errors (`src/lib/cache.ts:25-120`, `src/lib/lookup.ts:184-201`).
  - Providers are a fixed map (`src/lib/lookup.ts:1-13`).
- **[pi-dispatch](https://github.com/edgehero/pi-dispatch) (at d154c03):** the four outcomes and the fail-closed hold (`worker/src/wait-check.mjs:43-79, 97-172`, `worker/src/exit-code.mjs:77-88`, `docs/wait-for.md:111-116, 127-182`).
- **[tickler](https://github.com/PixiBixi/tickler) (at 6a48be3):** Jira "done" from the status category (`LiveStatusParser.swift:1-141`).
- **[todocheck](https://github.com/presmihaylov/todocheck) (module at 8ae9332):** open, closed, nonexistent and an error kept apart; auth type "none" allowed for public trackers (`taskstatus.go`, `fetcher.go`, `config/issuetracker.go:23-29`).
- **Licenses:** each license in the candidates table marked "canonical" was compared with GitHub's canonical text; none adds terms.

Docs only:

- U3 through `gh` (listing release tags and comparing each with a merge commit, `gh api repos/<o>/<r>/compare/...`): not read.
- onetaskgraph's trust step, batching and caching (snippet reads).
- git-released's anonymous use on github.com: GitHub's docs say GraphQL needs a token.
- [swarm](https://github.com/SmartTechBrewery/swarm)'s Jira rule (issue #1327) and [agent-fleet](https://github.com/k-k1/agent-fleet)'s watch sources (snippet).
- The [Kubernetes 1.35 kuberc credential-plugin allowlist](https://www.kubernetes.io/blog/2026/01/09/kubernetes-v1-35-kuberc-credential-plugin-allowlist/).
- [Unito](https://unito.io/llms.txt), Exalate (no link found) and [Getint](https://www.getint.io/).
- Jira's 404 for an issue the caller can't see.
- jr's read-only build profile (README).
- The Linear and GitLab hosted-service docs (snippet).

Could not verify:

- libraries.io: unavailable. Its key was rejected (`librariesio.api_key`, HTTP 403).
- The MCP Registry and PulseMCP: not searched before the developer stopped the search (see the ledger).
- [linearis](https://github.com/linearis-oss/linearis) and [linear-cli](https://github.com/schpet/linear-cli): exit codes and behaviour without a token rest on README and snippet reads.
- [glab](https://docs.gitlab.com/cli/issue/view/)'s behaviour without a token and its exit codes (snippet): it reads public projects anonymously, and every error exits 1 with the message on stdout (`internal/api/client.go`, `cmd/glab/main.go` at dcb20b0).
- jr's batch read through `issue list --jql` (snippet).
- [rvben/jira-cli](https://github.com/rvben/jira-cli)'s license: there is no LICENSE file; only Cargo.toml declares MIT.
- Licenses of the protocol reference implementations ([git](https://raw.githubusercontent.com/git/git/master/Documentation/gitcredentials.adoc), [docker-credential-helpers](https://raw.githubusercontent.com/docker/cli/master/docs/reference/commandline/login.md), [git-annex](https://git-annex.branchable.com/design/external_special_remote_protocol/), [Launchpad](https://ubuntu.com/docs/launchpad/user/explanation/feature-highlights/the-bug-tracker/), [Renovate](https://raw.githubusercontent.com/renovatebot/renovate/main/docs/usage/self-hosted-configuration.md), [direnv](https://raw.githubusercontent.com/direnv/direnv/master/man/direnv.1.md), [mise](https://raw.githubusercontent.com/jdx/mise/main/docs/cli/trust.md), [OSV](https://raw.githubusercontent.com/ossf/osv-schema/main/docs/schema.md)) and of [stint](https://github.com/ianjamesburke/stint), [Issuegraph](https://github.com/autnmy/issuegraph), [ShimGuard](https://github.com/RudrenduPaul/ShimGuard) and [issue-watch](https://github.com/zirkelc/issue-watch): not compared, since only ideas are borrowed.
- nixpkgs: excluded, because no brotli decompressor is installed.

## Papers

| Paper | Read state | Evidence strength | Review status | Class | Claim (tag) |
|---|---|---|---|---|---|
| [Introducing OSLC, an open standard for interoperability of open source development tools](https://hal.science/hal-00679487) | abstract only | untested proposal | peer-reviewed | borrow ideas | The abstract reports OSLC Change Management adapters for a bug tracker and Jenkins, combined in a mashup (paper-reported) |
| [Improved Management of Issue Dependencies in Issue Trackers of Large Collaborative Projects](https://doi.org/10.1109/tse.2022.3212166) | abstract only | weak experiment | peer-reviewed | borrow ideas | The abstract reports keeping issues and dependencies as separate objects in a graph, at Qt's Jira (paper-reported) |
| [Beyond duplicates: towards understanding and predicting link types in issue tracking systems](https://arxiv.org/pdf/2204.12893) | abstract only | observational study | preprint | reject | The abstract reports 75 link types in 15 public Jira repositories grouped into five categories; it doesn't bear on resolving state (paper-reported) |
| [Cross-Tool Interoperability in Heterogeneous Application Lifecycle Management Systems](https://real.mtak.hu/74894/1/fujita1118.pdf) | abstract only | untested proposal | peer-reviewed | reject | The abstract proposes OSLC links for traceability across ALM tools (paper-reported) |
| [Configuration Management of Sets of Links in a Federated Tool Environment](http://dx.doi.org/10.1002/iis2.13267) | abstract only | untested proposal | peer-reviewed | reject | The abstract argues for managing sets of cross-tool links as configuration items (paper-reported) |

## Worth retrieving manually

None. No abstract reports a result that bears on a hard criterion or on the verdict.

## Coverage ledger

| Route | State | Queries or reason |
|---|---|---|
| The stack itself | searched | `mise.toml` (gh 2.106.0, Backlog.md 1.57.4, mise); task-format.md blocker forms; the task-tracker LLD's *GitHub lookup*. `gh:` covers U2; U1 and U3 are unsupported; Backlog.md has no tracker integration (listing in the 2026-11-12 note); mise has `mise trust` |
| Earlier notes and decisions | searched | grep for jira, linear, bugwarrior, git-bug and "external dep" over `docs/prior-art/` and `docs/decisions/`, and for every serious candidate's name after each round. Hits: issue-graph and onetaskgraph (2026-11-06, 2026-11-16), beads, Steampipe (2026-11-12), glab |
| GitHub repository search | searched | About 90 wordings over five rounds. Round 1 ran each twice (stars, and pushed after 2025-12-06 by update), for example "external blockers", "issue resolved skip", "todo or die", "pr merged released", "commit released tag", "jira blocker", "issue tracker abstraction". Later rounds sorted by stars, for example "blocker checker", "workaround tracker", "jira cli json", "agent job queue" |
| GitHub topics | searched | Lookups: blocker, issue-sync, task-dependencies, external-dependencies, todo-checker, issue-reference, jira-integration, jira-cli, linear-cli, steampipe, wait-for and others. Searches: `topic:blockers`, `topic:issue-sync`, `topic:external-dependencies`, `topic:jira-cli`, `topic:jira-client`, `topic:linear-cli`, `topic:jira-server-cli`, `topic:jira-data-center`, `topic:gitlab-cli` (new variants both ways) |
| GitHub code search | searched | READMEs naming fogcutter, stale-skips, git-released, issue-graph, todocheck, todo-or-die, phpstan-todo-by, bugwarrior, workaround-tracker, todo-by, steampipe_export_jira, kmoneil/jr, tickler, pi-dispatch, agent-cli-kit, linearis, `jira issue view --raw`, `glab issue view --output json` |
| GitLab search | searched | jira github sync; issue tracker bridge; blocked by issue; todo issue closed; cross tracker; topic=jira; topic=issue-tracker (mostly spam mirrors) |
| Codeberg search | excluded (blocks scripted clients); searched through general web search | `site:codeberg.org issue tracker dependencies external jira github` (site: honoured); a second query with "codeberg" as a word |
| npm | searched | About 25 queries, for example "jira github issue sync", "todo issue closed github check", "pr merged in release", "wait until pull request merged", "jira cli json", "linear cli" |
| PyPI | searched through general web search and the JSON API | `site:pypi.org` queries (honoured): issue tracker abstraction; jira github issue sync; jira issue status check exit code; todo comment issue closed check. JSON lookups for shimguard-cli, bugwarrior, mcp-ticketer, flake8-jira-todo-checker, issue-watcher |
| crates.io | searched | About 25 queries, for example "jira github", "blocker issue", "todo or die", "issue closed", "release contains commit", keyword issue-tracker and jira; crate downloads for blocked, todo-or-die, inkling-dev, onetaskgraph-core, stint |
| Language registries (Go) | searched | pkg.go.dev: jira github issue sync; todocheck; blocked by issue resolved; and others |
| libraries.io | unavailable | authentication: `librariesio.api_key` rejected (HTTP 403, no rate-limit signal). The settings file arrived mid-run. All 18 requests (9 wordings, two sorts) went out before the 403s were checked, which breaks the skill's rule to check each response |
| Homebrew formulae | searched | Three jq alternations over name and description: jira, issue tracking, ticket, linear, youtrack, gitlab, steampipe, restish and others |
| nixpkgs | excluded | Condition unmet: no brotli decompressor installed |
| AUR | searched | jira; issue tracker; issue sync; bugwarrior; git-bug |
| ecosyste.ms | searched | Keywords issue-tracker, issue-sync, jira-cli, issue-tracking, todo-or-die, todo-comments, jira, todo, blocker |
| LibHunt | searched | bugwarrior, git-bug, beads, todocheck (alternatives are ranked by mentions and mostly off topic) |
| Cross-language equivalents | searched | Ports of todocheck, todo-or-die, fogcutter, stale-skips, Bugwarrior and Launchpad bug watches, for example "todo-or-die python port", "fogcutter blockers CLI alternative" |
| Awesome lists | searched | awesome jira, awesome issue tracker, awesome taskwarrior, awesome project management; awesome-taskwarrior, awesome-jira-alternatives and awesome-testing read |
| alternativeto.net | excluded (Cloudflare challenge); searched through general web search | alternatives to Exalate, Unito, Bugwarrior, todocheck, tickler, pi-dispatch |
| General web search | searched | About 55 queries, for example "task tracker external dependency on Jira issue resolved blocker CLI", "wait until github pull request merged or jira issue resolved CI gate", "fail build when jira issue resolved TODO", "CLI check whether pull request is included in a release", "jira cli for agents json output exit codes", "agent job queue wait for external condition jira ticket resolved" |
| Hosted services | searched | GitHub issue dependencies, autolinks and autolinked references (docs.github.com article API); Jira remote issue links; GitLab external issue trackers; Linear integrations; GitHub for Atlassian; Unito llms.txt; Exalate and Getint; Merge.dev and Apideck ticketing APIs; Atlassian marketplace dependency trackers. All docs only |
| Protocol and convention docs (general web search and verbatim docs) | searched | gitcredentials, git-credential, the safe, gpg and core.fsmonitor configs, git-interpret-trailers and git-tag (git/git raw docs); Terraform `external`; client-go exec plugins; Docker credential helpers; git-annex external special remotes; Renovate custom datasources and `allowedCommands`; direnv; mise trust; pre-commit; Taskwarrior hooks; Launchpad externalbugtracker sources; Bugzilla BugUrl; DEP-3; debbugs; OSLC CM 3.0; IANA URI schemes; purl; OSV |
| aitoolnet.com | searched | Sitemap (48,798 URLs) grepped for jira, issue, ticket, tracker, blocker, depend, sync, linear, backlog; nothing relevant |
| OpenAlex | searched | "OSLC change management linking"; "cross-tracker issue linking" (through the harvester; the one OSLC check agreed with the developer, run as two wordings) |
| arXiv, Semantic Scholar, OpenAIRE and the other literature routes | excluded | Not an approach question. The developer agreed to one OpenAlex check on OSLC linking only |
| MCP Registry, PulseMCP | excluded | Triggered by the developer's added requirement (back ends reachable only through an MCP server), which arrived when the developer stopped the search after round 5, so they weren't searched. Open lead; AD-452 |
| Skill directories, Claude Code plugin marketplaces, Anthropic's skills repo | excluded | Nothing being built or sought is an agent skill or plugin |

## Snowball rounds

1. **Round 1** (four agents: GitHub; registries and GitLab; web and hosted services; protocols and conventions). Serious candidates included [fogcutter](https://github.com/DanielArndt/fogcutter), [stale-skips](https://github.com/stavares843/stale-skips), [git-released](https://github.com/liveappbase/released), [issue-graph](https://github.com/vercel-labs/issue-graph), [onetaskgraph](https://github.com/nickderobertis/onetaskgraph), [inkling](https://github.com/dpep/inkling), [issue-watch](https://github.com/zirkelc/issue-watch), [todocheck](https://github.com/presmihaylov/todocheck), [todo-curator](https://github.com/rigetti/todo-curator), [phpstan-todo-by](https://github.com/staabm/phpstan-todo-by), [stint](https://github.com/ianjamesburke/stint), [Issuegraph](https://github.com/autnmy/issuegraph), [ShimGuard](https://github.com/RudrenduPaul/ShimGuard), [pytest_jira](https://github.com/rhevm-qe-automation/pytest_jira), [jgh](https://github.com/formich/jgh), [issuechecker](https://github.com/usefulness/issuechecker), [issue-parser](https://github.com/semantic-release/issue-parser), [Bugwarrior](https://github.com/GothenburgBitFactory/bugwarrior), [beads](https://github.com/gastownhall/beads), [Launchpad bug watches](https://ubuntu.com/docs/launchpad/user/explanation/feature-highlights/the-bug-tracker/), [git-annex external special remotes](https://git-annex.branchable.com/design/external_special_remote_protocol/), and the helper-command and trust conventions.
2. **Round 2** (GitHub; web and registries), seeded from round 1. Added [Steampipe export](https://github.com/turbot/steampipe-export), [issue-watcher](https://github.com/radeklat/issue-watcher), [flake8-jira-todo-checker](https://github.com/SimonStJG/flake8-jira-todo-checker), [wait-for-github](https://github.com/grafana/wait-for-github), [todo-scan](https://github.com/sotayamashita/todo-scan), [pytest-github](https://github.com/jlaska/pytest-github), [Jezda IExternalTaskProvider](https://github.com/jezda-solutions/common-libs/tree/main/Jezda.Common.Integrations.Abstractions), [todo-by](https://github.com/alies-dev/todo-by), [workaround-tracker](https://github.com/bunny-therapist/workaround-tracker), [todoordie](https://github.com/edavidaja/todoordie), [credo_todo_or_die](https://github.com/cheerfulstoic/credo_todo_or_die) and [do-it-later](https://github.com/zl190/do-it-later).
3. **Round 3** (one agent), seeded from round 2, and filling the gap of Jira readers as back ends. Added [jr](https://github.com/kmoneil/jr) (kmoneil), [sofq/jira-cli](https://github.com/sofq/jira-cli), [jiro](https://github.com/timonwong/jiro), [atlassian-cli-for-agents](https://github.com/AlexSerbinov/atlassian-cli-for-agents), [tickler](https://github.com/PixiBixi/tickler), [linear-cli](https://github.com/schpet/linear-cli) and [glab](https://docs.gitlab.com/cli/issue/view/). [ankitpokhrel/jira-cli](https://github.com/ankitpokhrel/jira-cli), [go-jira](https://github.com/go-jira/jira) and [acli](https://developer.atlassian.com/cloud/acli/reference/commands/jira-workitem-view/) were checked as back ends.
4. **Round 4** (one agent), seeded from round 3. Added [pi-dispatch](https://github.com/edgehero/pi-dispatch)'s wait profiles, the [FrankLedo tickler plugin](https://github.com/FrankLedo/claude-skills/tree/main/plugins/tickler), [AngelMsger/jira-cli](https://github.com/AngelMsger/jira-cli), [rvben/jira-cli](https://github.com/rvben/jira-cli), [emaxe/jira-skill](https://github.com/emaxe/jira-skill) and [linearis](https://github.com/linearis-oss/linearis). Settled round 3's undone items (jr, glab, steampipe-export).
5. **Round 5** (one agent), seeded from round 4. Added [shoal](https://github.com/speediedan/shoal), [agent-fleet](https://github.com/k-k1/agent-fleet)'s watch engine, [jobshop](https://github.com/gfx-labs/jobshop), [swarm](https://github.com/SmartTechBrewery/swarm), [J.A.R.V.I.S.](https://github.com/momoshub/J.A.R.V.I.S.)'s watch checks and [jira-cli-plugin](https://github.com/maycon8609/jira-cli-plugin). All but jira-cli-plugin, a Jira CLI rejected for having no license, are ideas to borrow from agent orchestrators with waits built in; none changes the leading result.

The search stopped because the developer stopped it after round 5, not because a round added nothing. The round cap (10) wasn't reached. Round 5's serious candidates are the open leads listed under *Verdict*.

## Refresh trigger

When AD-452 resumes the open leads, or when AD-336 designs proposal (2), or by 2027-06-06, whichever comes first. Also earlier if [fogcutter](https://github.com/DanielArndt/fogcutter) starts accepting a list of references or reports a failed read as an error in every source, or if [onetaskgraph](https://github.com/nickderobertis/onetaskgraph) gains a Jira source or batch reads.
