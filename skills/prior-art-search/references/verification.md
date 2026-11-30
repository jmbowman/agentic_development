# Verification

How to read licenses and source, how to tag limitations, and the records subagents return.

## Licenses

Read the license from evidence the author controls, using the first of these that exists:
1. the license file: `LICENSE`, `LICENSE.md`, `LICENSE.txt`, `LICENSE-MIT`, `COPYING` and similar;
2. the license field in the package manifest: `pyproject.toml`, `Cargo.toml`, `package.json`, `PKG-INFO` and similar;
3. the README, or file headers.

Cite the file and line you used. A forge badge or the forge API's license field is only a pointer to where to look; never record a license from it alone. GitHub's license API, for one, reports `NOASSERTION` both for a standard MIT or Apache text with a note appended and for a license that isn't OSI-approved, and names only one license of a dual license.

- **Pin it.** Record the license at the commit you read, and for the paths you use. In a monorepo, a package's own license file takes precedence over the one at the repo root.
- **Choices.** When a license offers a choice ("MIT OR Apache-2.0", or separate `LICENSE-MIT` and `LICENSE-APACHE` files), record every option.
- **Vendored code.** When a candidate vendors code under another license (`vendor/`, `_vendor/`, `third_party/`), flag the directory and its license; it can fail the license criterion on its own.
- **No license.** Cite the file listing that showed none, read at `full` depth (a summary of the repo page doesn't count). A candidate with no license can be borrowed from as an idea, but never adopted or built on.
- **Source-available licenses** are judged against the hard criteria from step 2, for how the host repo will use and distribute the result.
- **Compare it with the standard text.** Registries, badges and the file's own heading can say "MIT" for a file that adds terms below the standard text, so check the whole file, in a quick pass too. When it claims a standard license, request that license's canonical text unless you fetched it earlier in the run (a text recalled from memory doesn't count) (`gh api licenses/<spdx-id> --jq .body`, or the SPDX license list's text), and compare the whole file, fetched unchanged, with it, ignoring whitespace and filling in the template's year and copyright holder (`[year]`, `[fullname]`). Read each difference. The comparison counts as a `full` reading of the license, and an exact match shows no added terms, with nothing left to read. Where the request gets no canonical text, read the whole file at `full` depth (see [Read depth](#read-depth)), search it for added terms (`grep -niE "commons clause|rider|additional terms|restrict" LICENSE*`) and read each hit; standard texts carry some of those words too (Apache-2.0's "additional terms", the AGPL's "Notwithstanding"). Wording of the standard text itself, such as MIT's "without restriction", and an exception on SPDX's exception list, such as a GPL linking exception, aren't added terms. Record any added terms as part of the license (for example "MIT plus the Commons Clause"), treat it as source-available, and name the added terms in the report.
- **Unread is unverified.** A license read only at `snippet` depth leaves the license criterion `unverified`, and a candidate whose license is `unverified` is never classified **adopt** or **build on**.

## Lookalike copies

Results sorted by update time surface copies of real tools that aren't marked as forks. Check a serious candidate when it has the same description or license copyright holder as another project while its own owner isn't that holder, or has a README that tells users to download and run an installer instead of building the code, whoever the owner is. Search for the original by name, taking first the repo whose owner matches the license's copyright holder, then the repo the tool's package registry entry or official site links to, then the earliest-created repo with that name and description.
- **Original found:** reject the copy with the original named as the reason, and add the original as a serious candidate in the current round if it fits the need.
- **No original found:** evaluate the candidate on its merits, flag it in the report as a possible copy, and don't classify it **adopt** or **build on** without the developer's review (in a non-interactive run, the report asks for that review).

While you look, apply [Repo requests](#repo-requests) to every repo you ask a forge for. An original still unreachable after its second request counts as not found, so its copies and forks are evaluated on their merits and flagged as above.

**Telling copies apart.** Byte-identical license files support, without settling, that two repos carry the same project; they don't say which is the original, which the order above decides. Compare the license file's blob ID without downloading either repo: in a new, empty scratch directory, `git init -q "$dir"`, then for each repo `git -C "$dir" fetch --depth 1 --filter=blob:none <url> HEAD` and `git -C "$dir" ls-tree FETCH_HEAD LICENSE`. A matching version in two package manifests doesn't show that a copy is current with the original; the dates of their latest commits do.

## Repo requests

These apply to every request for a candidate's repo, whether you're reading a candidate, verifying it in source or looking for an original.
- **Renames.** `gh api repos/<owner>/<repo>` follows a rename without saying so. Compare the `full_name` in the answer with the path you asked for: when they differ, the two paths are one repo, neither two candidates nor a copy of each other.
- **Unreachable repos.** A forge can answer 404 for a repo that its package registry, packagers or search results still list as live, and answer again the next day. Ask for such a repo again later in the run (in a later round, or before you report), and do the same after a network error, a timeout or a 5xx status. A 404 for a repo that nothing lists as live means it's gone: don't ask again. List each repo still unreachable after the second request under "Could not verify" with the date of each attempt, and classify its candidate from what you did read of it (its registry entry, its source archive), leaving `unverified` each criterion that can't settle. Being unreachable changes no classification and no verdict by itself, apart from an original counting as not found (see [Lookalike copies](#lookalike-copies)).

## Read depth

A reading is `full` only when you had the text itself: from a clone, the forge's contents API, a local file, or a raw file or verbatim endpoint (a `.md` docs page, `llms-full.txt`, docs.github.com's article API, jsDelivr's `gh/` route for a README or license) fetched with a tool that returns it unchanged, such as `curl`. A fetch tool that summarizes or truncates the page (Claude Code's WebFetch does both) gives `snippet` depth whatever URL it fetched, and so do web search results. `full` describes the reading as well as the fetch: a reading whose record claims more of the text than you looked at is `snippet`, such as a whole README recorded after you read only its first lines and grepped the rest. A reading of the complete function or section a claim concerns is `full` for that claim. The rule holds for your readings and your subagents' alike. A paper is *read in full* only when its whole body text was read at `full` depth.

## Reading source

When you verify a candidate in source (step 9), read its code from the first of these that's available:
1. **The repo's own reference-clone convention,** if the repo's instructions name one. Read the clone at the commit it holds; don't update it.
2. **The forge's contents API,** for a few files: GitHub's needs authentication (`gh api repos/<owner>/<repo>/contents/<path>?ref=<sha>`); GitLab's works for public projects without it (`https://gitlab.com/api/v4/projects/<url-encoded project path>/repository/files/<url-encoded file path>/raw?ref=<sha>`).
3. **A scratch shallow clone,** into a new, empty directory under your scratch or temp directory, never inside the repo you're working in:

   ```bash
   dir="$(mktemp -d)/<repo>"
   GIT_LFS_SKIP_SMUDGE=1 git clone --depth 1 --no-recurse-submodules <url> "$dir"
   git -C "$dir" rev-parse HEAD
   ```

   For a large repo, clone without file contents and check out only what you need:

   ```bash
   dir="$(mktemp -d)/<repo>"
   GIT_LFS_SKIP_SMUDGE=1 git clone --depth 1 --no-recurse-submodules --filter=blob:none --sparse <url> "$dir"
   git -C "$dir" sparse-checkout set <path> [<path> ...]
   git -C "$dir" rev-parse HEAD
   ```
4. **The package registry's published source archive,** for a candidate with no reachable forge. Download it and extract it into a new, empty scratch directory (`tar -xzf <archive> -C "$(mktemp -d)"`, or `unzip -d`). Never build or install it, and never run its `setup.py`, build scripts or hooks.

Record the resolved commit SHA, or the archive's version, for every reading, so each `path:line` you cite is pinned. Cleaning up scratch clones is optional.

A shallow clone carries no tags. To list a repo's tags, newest version first, run `git ls-remote --tags --refs --sort=-v:refname <url>`, which spends no GitHub API calls (`--refs` drops the repeated `^{}` lines of annotated tags). It gives names, not dates: for a tag's date, run `git -C "$dir" fetch --depth 1 origin tag <tag>` in the shallow clone, then `git -C "$dir" log -1 --format=%cI <tag>` (the tagged commit's date), or read that version's publish date from its package registry. Don't take a GitHub repo's latest release from jsDelivr: its `resolved?specifier=main` answered `version: null` for GitHub repos, and the first tag it lists can lag the latest release.

## Limitation tags

Tag each limitation you report:
- *verified in source (path:line at commit)*, when you read the code that causes it;
- *docs only*, when you have only documentation, an issue or a changelog;
- *paper-reported*, for a claim drawn from a paper, unless you checked it in the paper's published artifact (its code, dataset or supplementary material), when it can be *verified in source*.

A hosted service or closed-source candidate's limitations are always *docs only*. A native feature is verified against the installed code, or the docs for its pinned version.

**What verifies.** Only a full read supports *verified in source* or counts a candidate as verified in step 9: the files the claim concerns, read from start to end (for a long file, the complete cited function or section and its callers on the claim's path). A claim that something is absent ("no clone step anywhere in `references/`") is `listing` evidence: cite the search command you ran and its scope, such as `grep -rn "git clone" references/` at a commit. A listing counts as a full read for an absence claim only when it meets the rules in [Absence claims](#absence-claims) that apply to the claim.

A reading at snippet depth is a lead, never a basis for a *verified in source* tag: the agent makes the full read itself, or has a subagent make it, before the claim is tagged verified. That holds whether the snippet reading was yours or a subagent's.

## Absence claims

"No command prints a view", "writes nothing to the repo", "never merges without the developer": an absence claim is the easiest to get wrong, because a listing that misses the one place the thing lives looks exactly like one that shows it isn't there. A listing supports one only when it meets each of these that applies to the claim:
- **Its output is whole.** Nothing cut it short: no `| head`, `| tail` or `-m`, and no tool's output limit. If the output was cut, rerun it narrower or into a file and read that.
- **You looked at every entry.** A search for a pattern serves a claim about what that pattern matches ("never calls `git commit`": `grep -rn -e "git commit"`). A claim about a capability whose name you don't know ("no command prints a view") needs a listing of everything in scope, every entry of it read, since a search for the names you expected misses the one you didn't think of.
- **A missing command or option: read the whole reference.** Read the tool's whole command and option reference: every page of its CLI reference docs, its man page, or the whole of the code that defines its commands and options. The feature can sit under a name you didn't expect, or further down the same help text. Take the reference from docs or source; never run the tool, not even with `--help`.
- **"Never does X": cover the claim's path.** Besides the tool's code, list the skills, prompts and agent instruction files it ships, which can tell an agent to do what the code never does, and the calls into dependencies on the claim's path that could have the effect (writing files, sending requests, starting processes). Read each such dependency function at the version the tool's lock file resolves, or, with no lock file, the version it pins or else the newest its range allows, and record which. Follow a call it makes only where it passes the effect on; stop at code that can't have the effect, or at the standard library or the operating system. Where a call could pass the effect on and you don't follow it, narrow the claim to what you read ("its own code writes nothing; the dependencies it calls weren't read") and record the rest `unverified`.

A search pattern that starts with `-` goes after `-e` (`grep -rn -e "--force"`): `grep` can be another implementation, such as ugrep, that reads it as an option.

## Subagent records

A subagent that searches routes or reads a candidate returns only these records (evidence, ledger, paper and undone records), never prose conclusions.

**Evidence record:** `{candidate, url, criterion, claim, support, evidence, evidence_kind, read_depth, commit, as_of}`
- `support`: `native`, `partial`, `extensible`, `unsupported` or `unverified`.
- `evidence`: a URL, or a `path:line`.
- `evidence_kind`: `source`, `manifest`, `docs`, `metadata` or `listing`.
- `read_depth`: `full` or `snippet`. A `listing` is `full` only when it meets the rules in [Absence claims](#absence-claims) that apply to its claim; otherwise it is `snippet`.
- `commit`: the commit SHA or archive version read.
- `as_of`: an ISO date.

**Ledger record:** `{route, state, queries, reason, as_of}`
- `state`: `searched`, `excluded` or `unavailable`.
- `queries`: the queries run, for a searched route.
- `reason`: the reason for an exclusion, or the diagnosis for an unavailable route.

**Paper record:** `{paper, doi, url, claim, read_state, evidence_strength, review_status, as_of}`
- `read_state`: `read in full`, `read in part` (naming the sections), `abstract only` or `not retrievable`. It is the paper's read state, which is not the evidence record's `read_depth`.
- `evidence_strength`: `experiment`, `weak experiment`, `observational study`, `qualitative study` or `untested proposal`.
- `review_status`: `peer-reviewed`, `preprint`, `thesis` or `unreviewed report` (a vendor report is an unreviewed report).
- `url`: the paper's best link: its open-access page, otherwise its DOI link, otherwise its publisher's or preprint server's page.

**Undone record:** `{work, reason, as_of}`, one for each piece of its assigned work a subagent stopped before finishing, for any reason (a context or turn limit, an error). Treat each as work not yet done: do it yourself, give it to another subagent, or show the gap in the ledger and the report. One that asks for a repo again after a 404 or a failed request is always done, never shown as a gap: make that second request under [Repo requests](#repo-requests) later in the run, yourself or through a subagent, and only after it does "Could not verify" apply.

No record, query or URL carries a setting's value. A subagent follows the same rules as the main agent, which puts them in each subagent's prompt from the list in SKILL.md's "Working in parallel" section, rate limits included.
