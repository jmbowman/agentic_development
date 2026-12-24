# Prior art: Rust code in agent skills (2026-12-06)

- **Effort:** full method, because whether skills may ship compiled helpers sets how every skill in the package is written, built and delivered.
- **Already known:** nothing beyond the task's seeds ([wassette](https://github.com/microsoft/wassette), [symposium](https://github.com/symposium-dev/symposium), [agnix](https://github.com/agent-sh/agnix), [agent-skill-gate](https://github.com/daixudk96-max/agent-skill-gate) and five papers from the [2026-11-05 leads note](2026-11-05-leads-from-source-calibration.md#rust-in-agent-skills)). The developer added that some machines the skills run on reach package indexes only through a mirror, and can install GitHub release assets through mise.
- **Scope:** this note answers how Rust code reaches the machine a skill runs on. It doesn't answer the question behind it: whether there are good examples of skills whose Rust code is used well, and whether Rust's compiler and ecosystem give skill code that is as correct or more so, and safer, for less agent effort than Python checked by a type checker. AD-445 searches for those, and its answer bears on the ruling (AD-442) as much as this note does. Candidates here were read for delivery, not for quality or benefit.

## Need and criteria

The goal is to let a skill run Rust code, beside Python or instead of it, and to know what that buys and costs against today's default: standard-library Python scripts run with `uv run --script`, with no lock file and no dependency that needs a package index ([task-tracker LLD](../intent/task-tracker/task-tracker-design.md), *How the tool is run*).

| Requirement | Goal or means | Underlying need |
|---|---|---|
| Rust code in skills | Partly the question itself | Helpers that start fast (hooks run on every tool call), are typed and correct, can use Rust crates, and reach consumer machines without per-machine setup |
| A compiled helper shipped with a skill | Means | The skill's procedure can call the helper at a known version on every machine and agent the skill supports |

Common uses (from the developer):
- **U1:** helper CLIs a skill tells the agent to run, like `tasks.py` or `harvest.py`.
- **U2:** Claude Code hooks, which run on every matching tool call, so start-up time matters.
- **U3:** checks run in CI and pre-commit across repos, like the task check or `lidc`.

Hard criteria:
- **H1:** an OSI-approved license, compatible with distributing the skills package under Apache-2.0, that adds no terms to the helpers it ships.
- **H2:** no Rust toolchain on the machine that runs the skill. The developer ruled out compile-on-demand forms such as `rust-script`.
- **H3:** runs on Linux and macOS, on both x86_64 and arm64.
- **H4:** the helper's version is pinned by a reference that the skills package or the consuming repo controls (tenets 3 and 6).
- **H5:** no manual per-machine setup beyond the stack's existing tools (mise, uv, APM), a connection to GitHub, and a package index or its mirror.

Preferences:
- **P1:** Windows.
- **P2:** hook-grade cold start (tens of milliseconds, not hundreds).
- **P3:** Renovate updates the pin.
- **P4:** works for agents other than Claude Code, and for claude.ai skill uploads (tenet 8).
- **P5:** the cost to the publisher of building per-platform artifacts.
- **P6:** maintenance and maturity.
- **P7:** supply-chain integrity: checksums, attestations, and whether a reviewer can tell what runs.
- **P8:** sandboxing.

The developer accepts three delivery forms: a prebuilt binary download, Wasm plus a runtime, and a Python wheel holding Rust.

## Verdict

This is a recommendation for the developer's ruling. AD-440 tests the delivery questions that can be answered now, and AD-445 asks whether Rust is worth choosing at all. Decision task AD-442 takes the ruling once both are in, and it goes in this section with its date. Once a form is accepted and a skill needs a helper, AD-441 ships the first one and records the form in the HLD.

**Blend:** publish each Rust helper as a [maturin](https://github.com/PyO3/maturin) `bindings = "bin"` wheel on PyPI, and run it through the stack's own [uv](https://docs.astral.sh/uv/) and [mise](https://github.com/jdx/mise):
- **U1 and U2, helper CLIs and hooks:** the skill text, and the hooks the plugin ships, call `uvx --from <package>==<version> <binary>`. The skills package pins the version, so the call needs no pin in the repo it runs in (for hooks, wherever the plugin's hooks are installed; see gap 6). Through uvx it costs about 31 ms, within P2. A repo that wants a hook at about 2 ms, or offline, can also pin the package as below and call it by path.
- **U3, CI and pre-commit checks:** a repo pins the same package with mise's `pipx:` backend, and runs it from CI or from a [prek](https://github.com/j178/prek) `language: system` hook. A prek `language: python` hook, which installs the wheel itself, also works, but Renovate doesn't update its pin (Renovate's pre-commit manager is off by default and doesn't read `prek.toml`), and how it finds the mirror wasn't read.
  - In a repo whose `mise.lock` is at revision 2 or later, as this repo's is (version 3; it has no `pipx:` pins yet), mise records the package's uv dependency graph in a sidecar under `.mise/locks/`, with a pointer in `mise.lock`. Both are committed. It then installs from that graph with `uv sync --frozen --no-build`; without a graph it uses `uv tool install`.
  - In this repo, Renovate would update such pins. In template consumers, the pin would come through the copier-python template, which carries their tool pins.

**An alternative of near-equal standing: mise's `github:` backend for all three uses.** Machines that reach package indexes only through a mirror can still install GitHub release assets through mise (the developer's report), so a release binary built by [cargo-dist](https://github.com/axodotdev/cargo-dist) reaches them too. Skill text and plugin hooks could then call `mise x github:<owner>/<repo>@<version> -- <binary>`, which installs the pinned release on first use (about 21 ms a call once installed), and checks pin it in `mise.toml` as this repo pins `lidc`. That would serve all three uses with one channel and no PyPI project, and would avoid gaps 1 and 2. Gaps 3 and 7 apply to it too: a hook must find `mise` on its PATH, and mise's own data directory lies outside the repo, where the sandbox can't write. It is untested: whether `mise x` with a tool not in `mise.toml` installs on demand in every setting, and whether it checks the asset's checksum or attestation without a `mise.lock` entry. AD-440 tests it. The blend stays first only because its parts were verified in source here; if AD-440 finds `mise x github:` works, it ranks level, and AD-442 chooses between them.

The blend leaves these gaps open in its bases; *Gaps and routes* gives each one's class and route:
1. **A `uvx` call needs a package index that uv can reach.** On a machine where uv isn't configured for the machine's mirror, the call fails where a standard-library script would run. The [task-tracker LLD](../intent/task-tracker/task-tracker-design.md) records that many developers haven't configured it. A skill or hook with a Rust helper should say what happens when the install fails.
2. **A mise `pipx:` pin reaches the mirror only through mise's own setting.** The mirror must be named in mise's `pypi.registry_url` setting on either install path (a tool's `registry_url` option works on the graph path only):
   - **With a recorded uv graph,** as this repo would record once it has a `pipx:` pin, and as any consumer that commits a `mise.lock` would (the template recommends it but doesn't ship one), mise runs uv with `--no-config` and sets the index from that option or setting.
   - **Without a graph,** mise uses `uv tool install`. It sets `UV_INDEX` from `pypi.registry_url`, defaulting to pypi.org, which, inferring from uv's docs (see *Limitations*), uv ranks above an index in the user's `uv.toml`.

   A graph recorded against pypi.org holds pypi.org file URLs, so setting the index alone may not be enough on a machine that reaches only the mirror; that is untested. uv's proxy indexes, a preview feature, are meant for this case: they rewrite a lock's recorded file URLs to download through a mirror. They can be set by environment variable (`UV_PROXY_INDEX` and its companions), which `--no-config`, a flag about configuration files, presumably doesn't skip (uv's `docs/concepts/indexes.md:55-117`, read verbatim at uv's main branch; the environment point is an inference, and whether the pinned uv supports proxy indexes is untested). A failed graph install is an error; mise doesn't fall back to `uv tool install`.
   - A uv lock file beside a PEP 723 script fails on work machines (same LLD).
3. **A hook needs mise's paths to find its command, in the default form too.** A hook inherits Claude Code's own environment, and `CLAUDE_ENV_FILE` reaches only the Bash tool's commands. In this stack uv is itself pinned by mise (`mise.toml`), and cloud sessions put mise's paths only into `CLAUDE_ENV_FILE` (repo-setup LLD, SETUP-HOOK-006). So a hook's default `uvx` call, like the opt-in call of a mise-pinned binary by name, finds its command on PATH only if Claude Code was started with mise's paths or uv is installed outside mise. Otherwise the hook needs an absolute path or `mise x --` (about 21 ms). This repo's existing hooks call `python3 -I` and so avoid the problem. Untested; AD-440 tests it.
4. **Renovate can't see a version pinned in `SKILL.md` or `hooks.json` text.** Add a custom regex manager to this repo's `.github/renovate.json`, where its other regex managers live.
5. **A repo's pin can name a different version from the skill's.** This applies where a repo pins the package as well. Have the helper report its version, and the skill state the version it needs. [flowmark-rs](https://github.com/jlevy/flowmark-rs) does a variant: each build writes its own version into the skill it prints.
6. **Template consumers get neither part yet.** Their tool pins come only through the copier-python template, and plugin hooks don't reach repos that install the skills package with APM until the HLD's process-hooks question (AD-215) settles hook delivery.
7. **The agent's Bash tool may run sandboxed.** The HLD turns Claude Code's sandbox on. There, a command can write only inside the repo, so uv's cache under `~/.cache` isn't writable. The [prior-art-search LLD](../intent/prior-art-search/prior-art-search-design.md) (*In a sandboxed shell*) handles this for the harvester by setting `UV_CACHE_DIR` to a gitignored directory in the repo, and a skill's `uvx` call needs the same. Whether the sandbox's network rules also need to allow the index or mirror is untested.
8. **Agents can't read a compiled helper's source beside the skill.** A standard-library script sits in the skill's folder, where an agent can read it to understand or debug what it runs. A Rust helper's source lives in its own repo. Copying the source beside the binary is the pattern [PyCache Trap](https://arxiv.org/abs/2610.10612) warns about, since nothing ensures the bytes that run match it. Instead, the skill can name the helper's repo at the pinned release tag, for an agent to clone read-only when it needs the code, and the helper can document its interface fully in `--help` and the skill's reference files, so that most uses need no source. The sdist, where one is published, also carries the source at that version. AD-445 looks at what exemplars do.

Python standard-library scripts stay the default until AD-445 answers whether Rust is worth choosing for skill code. Start-up isn't the reason to switch: at P2's threshold, Python (28–40 ms) and a Rust binary run through uvx (31–35 ms) both pass. The stronger case for Rust is correctness for less agent effort. Its compiler rejects whole categories of error (unhandled error results, non-exhaustive matches, type confusion with no `Any` escape, mutation through shared references) that in Python need a more thorough test suite or closer agentic review to catch. This note gathered only part of the evidence on that (below), and none against the fair baseline, Python checked by a strict type checker such as the ty this repo runs. Rust pays where:
- the code is easier to get right with Rust's types and compiler, which matters more as skill logic moves from prose into code;
- a Rust crate does the job far better;
- the helper is also useful on its own, in CI or outside skills, as [blockwatch](https://github.com/mennanov/blockwatch) is;
- a hook fires often enough that calling the binary by its path, at about 2 ms, matters.

A skill meant for claude.ai upload, or for the API's network-less skill container, stays pure Python.

What the evidence says about Rust against Python for these uses:
- **Start-up.** On this machine, a Rust binary called by its path started in about 1.8 ms. A standard-library Python hook took 27.8 ms under `python3` and about 40 ms under `uv run --script`. The same Rust binary run through `uvx` took 31–35 ms, and `mise exec` adds about 21 ms. So Rust gains start-up time only where it is called by its path. These are local measurements of tools the repo already uses (ruff, mise, uv, python3, ripgrep); no candidate was run.
- **Agents writing Rust.** These results come from preprints (*paper-reported*):
  - **Issue resolution.** [Claw-SWE-Bench](https://arxiv.org/abs/2606.12344) reports Rust resolve rates at or above Python's for 10 of 11 2026 models. Its Python instances come from a different source, which confounds the comparison.
  - **Refactoring.** [SWE-Bench ProMax](https://arxiv.org/abs/2608.09802) reports that Rust is no harder than Python overall, but the gap varies by model and some score lower on Rust (Qwen3.5: 22.7 against 37.9). Its per-language samples are small.
  - **Compiler feedback.** [Generative Compilation](https://arxiv.org/abs/2607.13921) reports that, on a small Rust CLI task, compiler feedback cut Opus 4.8's non-compiling outputs from 51.7% to 6.7%, and raised its correct outputs from 43.3% to 85%. It compares Rust with and without that feedback, not Rust with Python.
  - **Harness tooling.** [One Recipe, Many Harnesses](https://arxiv.org/abs/2608.10178) reports that a harness with Rust-specific build tooling brought Haiku 4.5 level with Python.
  - **Token cost.** [Tokenmaxxing](https://arxiv.org/abs/2607.22807) reports that Rust costs 1.07× to 1.57× Python's output tokens, depending on the model, on small self-contained programming problems.
- **Security.** This search gathered no evidence on how often Rust and Python packages have vulnerabilities. Memory safety, Rust's best-known advantage, is one Python shares; the differences lie elsewhere, in both directions. Rust has no `eval` or pickle-style deserialization, and `std::process::Command` runs no shell. But a typical crate pulls in many transitive dependencies, and build scripts and proc macros run code at build time, where today's default, a standard-library script, has no dependencies at all. AD-445 looks for evidence.
- **Supply chain.** [PyCache Trap](https://arxiv.org/abs/2610.10612), a preprint, reports that a compiled artifact shipped beside readable source lets a scanner approve the source while different bytes run (*paper-reported*). So a helper needs provenance: built in CI and published with PyPI trusted publishing or attestations, with the version pinned, and preferably its digest too.
- **Publisher cost.** Each helper needs a per-platform CI build (maturin-action) and a PyPI project. A standard-library script needs neither.

## Candidates and matrix

The candidates are ways of getting Rust code to the machine a skill runs on. Ranked:

1. **[maturin](https://github.com/PyO3/maturin) `bin` wheels, run through [uv](https://docs.astral.sh/uv/) and [mise](https://github.com/jdx/mise)'s `pipx:` backend.** Meets every hard criterion, verified in source. One artifact serves all three uses, through a package index or its mirror; route 2 may do the same through `mise x` (untested). Two of its conditions are open:
   - for U1 and U2, uv must be configured for that mirror, which many developers haven't done (gap 1);
   - for U3, mise's `pypi.registry_url` must name the mirror, and the uv graph must install through it (gap 2).

   It would drop if the first fails; if only the second fails, checks fall back to route 2.
2. **[mise](https://github.com/jdx/mise)'s `github:` backend pinning a release binary** (built by [cargo-dist](https://github.com/axodotdev/cargo-dist) or similar). Meets every hard criterion: mise picks each platform's asset, and it is already in the stack. `mise.lock` records each asset's checksum, and, when the publisher attaches GitHub attestations, verifies them.
   - It ranks second only because the call from skill text and hooks, `mise x github:<owner>/<repo>@<version> -- <binary>`, is untested (see the Verdict). Without it, that call would need a second channel, since uvx can't use a GitHub release.
   - The publisher must build every target (P5).
   - Machines that reach package indexes only through a mirror can still install GitHub release assets through mise (developer's report).
   - It would rise to level if AD-440 finds that call works, and above route 1 for a helper that isn't wanted on PyPI, or if mise's uv graph fails on work machines.
3. **[mise tool stubs](https://mise.jdx.dev/dev-tools/tool-stubs.html) committed in the skill.** Each stub pins a version or per-platform URLs and digests, and runs through mise on PATH.
   - Every call pays mise's resolution, an estimated ~20 ms (`mise exec` measured, stubs not).
   - Locking writes into the consuming repo's `mise.lock`.
   - It would rise if a pin in each consumer's `mise.toml` proved hard to deliver, since a stub travels with the skill.
4. **Wasm through a runtime on PyPI.** One `.wasm` file serves every platform, Windows included. Two forms were found:
   - [YoWASP](https://pypi.org/project/yowasp-runtime/)'s pattern, on [wasmtime](https://github.com/bytecodealliance/wasmtime)-py ([polyhook](https://github.com/polyhook/polyhook) uses it for hooks). Each run pays for Python, the wasmtime import and module compilation. A cache helps: JIT compilation costs 11–88 ms per run ([Epico](https://arxiv.org/abs/2608.02361)). YoWASP preopens all of `/` by default, so it gives no filesystem sandbox unless configured.
   - [ACT](https://github.com/actcore/act-cli)'s host. PyPI wheels for every H3 target and Windows; glibc wheels need glibc 2.34 or later, and musl wheels have no floor. It runs one `.wasm` as a CLI (`act call`) or an MCP server, and denies undeclared capabilities. It was read in its README only, and its start-up wasn't measured.
   - ACT would rise if sandboxing became a hard criterion.
5. **Per-platform binaries committed in the skill or plugin** ([safe-ai-skill](https://github.com/solanabr/safe-ai-skill), [vsdd-factory](https://github.com/BOHICA-LABS/vsdd-factory), [agent-skill-gate](https://github.com/daixudk96-max/agent-skill-gate)). Fastest start, with no network at run time.
   - Every version carries every platform's binary: about 25 MB for safe-ai-skill.
   - Whether APM keeps the executable bit is unverified. agent-skill-gate's binaries are committed non-executable.
   - Reviewers can't read what runs.
   - claude.ai refuses a plugin with a top-level `bin/`.
6. **A launcher that downloads a pinned release on first use** ([agent-doc](https://github.com/btakita/agent-doc)'s 15 KB bootstrap wheel, [open-pptd-skill](https://github.com/shiquda/open-pptd-skill), [claude-tmux-sidebar](https://github.com/torikatsupg/claude-tmux-sidebar), [computer-use-linux](https://github.com/agent-sh/computer-use-linux), and [codex](https://github.com/openai/codex)'s standard-library reader of [DotSlash](https://github.com/meta/dotslash) files).
   - Each skill writes its own fetcher, duplicating what mise already does.
   - Most fetch the checksum from the same release as the binary, so a replaced release passes.
7. **DotSlash itself.** A checked-in file of per-platform URLs and digests, run by the `dotslash` binary, which is on PyPI.
   - Called through uvx it pays two launch costs.
   - mise tool stubs offer the same file inside the stack.
8. **Skill managers that declare binaries in `SKILL.md`** ([dalo](https://github.com/sebastian-software/dalo), [skillrig](https://github.com/skillrig/mise-skillrig)). A near-fit class; adopting either would replace APM as the skill installer, so they are kept for ideas.

| Candidate | Class | License (file at commit) | Reason |
|---|---|---|---|
| [maturin](https://github.com/PyO3/maturin) | adopt (base) | MIT OR Apache-2.0; `license-apache` identical to canonical, `license-mit` canonical with holder filled (a4c50b8) | `bin` wheels place the binary in the wheel's scripts directory; covers H1–H5 |
| [uv](https://docs.astral.sh/uv/) (`uvx`) | adopt (already pinned) | in the stack | Runs a pinned wheel's binary with no setup; adds ~30 ms a call |
| [mise](https://github.com/jdx/mise) `pipx:` backend | adopt (already pinned) | MIT, canonical with holder filled | Installs the pinned wheel from a recorded [uv](https://docs.astral.sh/uv/) graph, or with `uv tool install`; Renovate updates the pin |
| [mise](https://github.com/jdx/mise) `github:` backend, with [cargo-dist](https://github.com/axodotdev/cargo-dist) | alternate | mise MIT; cargo-dist MIT OR Apache-2.0, canonical (ec5f4e5) | Meets every hard criterion; may serve skill text and hooks too through `mise x github:` (untested, AD-440) |
| [ACT](https://github.com/actcore/act-cli) | borrow ideas | MIT OR Apache-2.0; LICENSE-APACHE canonical apart from holder and dropped appendix | Wasm host on PyPI: one `.wasm` as CLI or MCP server, deny-by-default capabilities; README read only |
| [mise tool stubs](https://mise.jdx.dev/dev-tools/tool-stubs.html) | borrow ideas | part of mise (MIT) | Per-platform digests in a committed file, inside the stack; ~20 ms a call (estimated) |
| [wasmtime](https://github.com/bytecodealliance/wasmtime) (wasmtime-py) / [YoWASP](https://pypi.org/project/yowasp-runtime/) | borrow ideas | Apache-2.0 WITH LLVM-exception; YoWASP ISC, canonical | One artifact for all platforms; slow cold start; no sandbox by default |
| [polyhook](https://github.com/polyhook/polyhook) | borrow ideas | MIT, canonical (8fcbf15) | Rust hook core compiled to Wasm and loaded by wasmtime-py |
| [maturin](https://github.com/PyO3/maturin)'s WASI `bin` wheels | reject | as maturin | Compile on every run, default `wasmtime>=11,<12`, whole environment passed through (`bin_binding.rs:182,192,237` at a4c50b8) |
| [safe-ai-skill](https://github.com/solanabr/safe-ai-skill) | borrow ideas | MIT, canonical | Digests pinned in a shim; passed check cached in `$CLAUDE_PLUGIN_DATA`; fail-open or fail-closed per hook |
| [vsdd-factory](https://github.com/BOHICA-LABS/vsdd-factory) | borrow ideas | MIT, canonical (150bc36) | Committed dispatcher per platform plus Wasm hook plugins |
| [agent-skill-gate](https://github.com/daixudk96-max/agent-skill-gate) | reject | Apache-2.0, canonical plus a copyright line (4f8a45e) | Binaries committed non-executable, with no source or checksums |
| [agent-doc](https://github.com/btakita/agent-doc) | borrow ideas | Apache-2.0, canonical | Bootstrap-only wheel that fetches the matching release; same-release checksum |
| [open-pptd-skill](https://github.com/shiquda/open-pptd-skill) | borrow ideas | MIT, canonical (1bf6448) | Standard-library installer in the skill; accepts any version at or above the pin |
| [claude-tmux-sidebar](https://github.com/torikatsupg/claude-tmux-sidebar) | borrow ideas | MIT, canonical (2d34c06) | Hook never waits: it starts the download in the background and exits 0 |
| [computer-use-linux](https://github.com/agent-sh/computer-use-linux) | borrow ideas | MIT, canonical (2982298) | Launcher with version pin, per-version cache and mirror override; Linux only |
| [codex](https://github.com/openai/codex) | borrow ideas | Apache-2.0, canonical (4a7cc49) | 238-line standard-library reader of [DotSlash](https://github.com/meta/dotslash) files; never needs `dotslash` |
| [DotSlash](https://github.com/meta/dotslash) | borrow ideas | MIT OR Apache-2.0, canonical (2cd1455) | File format for per-platform URLs and digests |
| [xslash](https://crates.io/crates/xslash) | reject | MIT, canonical | A [DotSlash](https://github.com/meta/dotslash) derivative; no Windows, little adoption |
| [dalo](https://github.com/sebastian-software/dalo) | borrow ideas (near-fit) | MIT OR Apache-2.0, canonical (58a4b25) | Declares binaries with SHA-256 in `SKILL.md`; a second skill manager |
| [skillrig](https://github.com/skillrig/mise-skillrig) | borrow ideas (near-fit) | MIT, canonical (3cc4c06) | Declares backing CLIs in frontmatter, installed by a [mise](https://github.com/jdx/mise) plugin |
| [OpenClaw](https://github.com/openclaw/openclaw) installer specs | reject | MIT, canonical (d9155d6) | OpenClaw-only, with no architecture field |
| [agnix](https://github.com/agent-sh/agnix) | borrow ideas | MIT OR Apache-2.0, canonical (8925569) | Repacks attested release binaries into wheels; its npm installer runs the arm64 binary on Intel Macs |
| [blockwatch](https://github.com/mennanov/blockwatch) | borrow ideas (exemplar) | MIT, canonical (588781b) | One Rust tool, a pinned wheel, a pre-commit hook and a skill; already adopted as a linter |
| [flowmark-rs](https://github.com/jlevy/flowmark-rs) | borrow ideas (exemplar) | MIT, canonical (b7d9e9f) | Rust port of a Python tool; each build writes its version into its skill |
| [parry-guard](https://github.com/vaporif/parry-guard) | reject | MIT, canonical (0ef73df) | A wheel-delivered hook, but there's no manylinux wheel on PyPI, and the docs run it unpinned |
| [prek](https://github.com/j178/prek) | adopt (already pinned) | MIT, canonical | U3 runner: a `language: system` hook runs the mise-pinned binary; `language: python` hooks install a wheel themselves, but Renovate doesn't update that pin |
| [cargo-binstall](https://github.com/cargo-bins/cargo-binstall), [rvx](https://github.com/vaporif/rvx), [crgx](https://github.com/yfedoseev/crgx), [bx](https://github.com/grahambrooks/bx), [ubi](https://github.com/houseabsolute/ubi) | reject | GPL-3.0-only (binstall); MIT (rvx, crgx, bx); MIT OR Apache-2.0 (ubi) | Each needs its own install on every machine, duplicating [mise](https://github.com/jdx/mise). ubi was removed from mise after 2026.11.14 |
| [mise](https://github.com/jdx/mise) `cargo:` backend | reject | part of mise (MIT) | Duplicates route 2 with weaker pinning. Through [cargo-binstall](https://github.com/cargo-bins/cargo-binstall) it fetches a crate's prebuilt release binary without a toolchain, but records no URLs or checksums in `mise.lock`. mise's own native installer reads crates.io only, and is skipped when another registry is configured, as a mirror would be |
| npm per-platform packages (biome/esbuild pattern) | reject | pattern | Needs Node: a runtime, so the near-fit test is skipped |
| [rust-script](https://github.com/fornwall/rust-script), [symposium](https://github.com/symposium-dev/symposium) | reject | rust-script MIT/Apache-2.0 (Cargo.toml field only); symposium MIT and Apache-2.0, canonical | Need a Rust toolchain (H2) |
| [doctrine](https://github.com/davidlee/doctrine) | reject | GPL-3.0-only binaries | Can't ship under Apache-2.0 (H1) |
| [destructive_command_guard](https://github.com/Dicklesworthstone/destructive_command_guard) | reject | MIT plus a rider granting no rights to OpenAI or Anthropic (357ef22) | H1; its minisign-plus-sha256 release layout is worth borrowing |
| [cadence-hooks](https://github.com/cameronsjo/cadence-hooks) | reject | Apache-2.0 with the Commons Clause | H1 |
| [rtk](https://github.com/rtk-ai/rtk) | reject | binaries Apache-2.0 + BUSL-1.1 (README, snippet read) | H1 |
| [Hermit](https://github.com/cashapp/hermit) | reject | Apache-2.0, canonical (v0.56.1) | Duplicates [mise](https://github.com/jdx/mise); no Windows; its own binary tracks a release channel |
| [wassette](https://github.com/microsoft/wassette), [hyper-mcp](https://github.com/hyper-mcp-rs/hyper-mcp), [Extism](https://github.com/extism/extism) | borrow ideas | MIT; Apache-2.0; BSD-3-Clause, each canonical | Wasm hosts that serve tools as MCP servers or plugins, not as a skill's CLI |
| [pywasm](https://github.com/libraries/pywasm) | reject | MIT | Pure-Python Wasm interpreter: too slow for hooks, and no WASI on Windows |
| [claude-guard](https://github.com/KennethWKZ/claude-guard), [portkit](https://github.com/srmcguirt/portkit) | borrow ideas | MIT OR Apache-2.0, canonical | Porting Python hooks to Rust with differential tests and shadow mode; parity fixtures |
| [pabal](https://github.com/AbysmalBiscuit/pabal), [rightkit-hooks](https://github.com/bogusyogi/rightkit) | borrow ideas | MIT OR Apache-2.0; MIT half canonical, Apache-2.0 half not compared | Typed hook payloads; a deadline-bound dispatcher that always exits 0 |
| [skillflag](https://github.com/osolmaz/skillflag) | borrow ideas | MIT (GitHub metadata, file not read) | Convention for a CLI that prints its own skill |
| [statute wheels](https://github.com/Luolc/agent-constitution/pull/500) | borrow ideas | not read | Release binaries checked against their `.sha256` sidecars and packed into wheels with `uvx wheel pack` (web search result only) |
| [siwah](https://pypi.org/project/siwah/) | borrow ideas | not read | Wheel that downloads its platform binary on first launch and checks its SHA-256 (web search result only) |
| [shenxianpeng/binary-wheels](https://github.com/shenxianpeng/binary-wheels) | borrow ideas | MIT (GitHub metadata, file not read) | Upstream release binaries repackaged as wheels with pinned hashes and trusted publishing |

Seen but not classified: [anthropics/skills](https://github.com/anthropics/skills) (no compiled helpers; scripts are Python, shell and Node), Anthropic's plugin marketplace (no plugin ships a binary), [agentgear](https://github.com/uwuclxdy/agentgear), [openskills](https://github.com/Geeksfino/openskills), [ironhub](https://github.com/nearai/ironhub), [AssetsArt/skills](https://github.com/AssetsArt/skills), [bale](https://github.com/bmcreations/bale), [rtk-plugin](https://github.com/enixCode/rtk-plugin), [sentinels](https://github.com/thkt/sentinels) (no license), [what-the-discogs](https://github.com/richardthe3rd/what-the-discogs) (no license; an unpinned mise stub), [anodizer](https://github.com/tj-smith47/anodizer), [cargo-quickinstall](https://github.com/cargo-bins/cargo-quickinstall), the Go wheel tools ([go-wheel-action](https://github.com/deadnews/go-wheel-action), [go-bin](https://github.com/jmelahman/go-bin)), and wheel repackagings of non-Rust tools ([sqlc-bin](https://github.com/rayakame/sqlc-bin), [dtach-bin](https://github.com/dev-aly3n/dtach-bin), [tecto](https://github.com/dwahdany/tecto)).

**Matrix.** Values are native (n), partial (p), extensible (e), unsupported (u) or unverified (?), each followed by its source.

| Candidate | H1 | H2 | H3 | H4 | H5 | P1 | P2 | P3 | P4 | P5 | P6 | P7 | P8 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| [maturin](https://github.com/PyO3/maturin) `bin` wheel + [uv](https://docs.astral.sh/uv/) / [mise](https://github.com/jdx/mise) `pipx:` | n: license table | n: the binary is in the wheel (`bin_binding.rs:65,94`) | n: wheel tags for all four targets (PyPI JSON of [prek](https://github.com/j178/prek), [flowmark-rs](https://github.com/jlevy/flowmark-rs), [blockwatch](https://github.com/mennanov/blockwatch)-cli) | n: `==<version>` in the uvx call and in the repo pin | n, with conditions: uv and mise are in the stack; uv needs the mirror configured for U1 and U2, and mise's `pypi.registry_url` for U3 (gaps 1 and 2) | n: win_amd64 wheels (PyPI JSON) | n: ~31 ms through uvx, ~21 ms through `mise x`, ~2 ms by path (local measurement) | p: repo pins native (Renovate `backends.js:151-176`); `SKILL.md` and `hooks.json` text needs a regex manager | p: other agents yes; claude.ai only with network (docs); the API container has none (docs) | p: a per-platform CI build with maturin-action (flowmark-rs, blockwatch workflows) | n: established; ruff, uv and prek ship this way (PyPI JSON) | p: PyPI hashes; trusted publishing optional (flowmark-rs uses it); no digest pinned in a uvx call | u: not found |
| [mise](https://github.com/jdx/mise) `github:` + [cargo-dist](https://github.com/axodotdev/cargo-dist) | n: license table | n: prebuilt assets (docs) | n: mise picks each platform's asset, once the publisher builds it | n: `mise.lock` holds URL and checksum per platform | n: mise is in the stack; machines that reach indexes only through a mirror can still install GitHub release assets through mise (developer's report) | n: windows-x64 entries in `mise.lock` | n: by path, or ~21 ms through `mise x` | n: Renovate `backends.js:97` | p: Claude Code with mise only | p: cargo-dist generates the per-target CI (docs) | n: both established (records) | n when the publisher attests: mise checks GitHub attestations (`mise.lock:61-97`); cargo-dist's attestations are off by default (docs) | u: not found |
| [mise tool stubs](https://mise.jdx.dev/dev-tools/tool-stubs.html) | n: part of mise | n: per-platform binaries (docs) | n: per-platform URLs (docs) | n: version or digests in the stub; lock goes to the consumer's `mise.lock` (docs) | n: mise only (docs) | n: `.cmd` launcher (docs) | n: through mise, ~20 ms (estimated) | ? not found | p: needs mise | p: per-platform releases | p: 280 committed stubs in code search (record) | p: checksum only (docs: "does not prove") | u: not found |
| [wasmtime](https://github.com/bytecodealliance/wasmtime)-py / [YoWASP](https://pypi.org/project/yowasp-runtime/) | n: license table | n: one `.wasm` (records) | n: wasmtime wheels for all four (PyPI JSON) | n: `.wasm` in the skill plus a pinned wheel | n: [uv](https://docs.astral.sh/uv/) and the index | n: Windows wheels (PyPI JSON) | p: Python + import + JIT (11–88 ms, [Epico](https://arxiv.org/abs/2608.02361)) unless cached (YoWASP `__init__.py:100-123`) | p: wheel pin as above | p: needs the wheel | n: one build for all platforms | p: wasmtime established; YoWASP moved to Codeberg, runtime caps wasmtime <48 (record) | p: an opaque `.wasm` | p: available, but off by default (YoWASP `__init__.py:34-86`) |
| [ACT](https://github.com/actcore/act-cli) | n: license table | n: one `.wasm` (README) | n: wheels for all four targets; glibc 2.34 or later, or musl (README, PyPI JSON) | n: pinned wheel plus `.wasm` | n: [uv](https://docs.astral.sh/uv/) and the index | n: Windows wheels (PyPI JSON) | ? not measured | p: wheel pin as above | p: needs the wheel | n: one component build (README) | p: young, 0.14.6 (PyPI JSON) | p: an opaque `.wasm` | n: undeclared capabilities denied (README) |
| committed binaries ([safe-ai-skill](https://github.com/solanabr/safe-ai-skill), [vsdd-factory](https://github.com/BOHICA-LABS/vsdd-factory), [agent-skill-gate](https://github.com/daixudk96-max/agent-skill-gate)) | n: license table | n: prebuilt (records) | n: per-platform files (agent-skill-gate `file(1)`) | n: pinned by the skill version | ? APM keeps the exec bit? (agent-skill-gate's are mode 100644) | n: windows-x64 builds (records) | n: by path | n: nothing to update separately | u: claude.ai refuses top-level `bin/` (docs) | p: build every platform and commit it, ~25 MB a version for safe-ai-skill (tree listing) | p: a pattern, few projects | u: reviewers see bytes, not source | u: not found |
| bootstrap launcher ([agent-doc](https://github.com/btakita/agent-doc), [open-pptd-skill](https://github.com/shiquda/open-pptd-skill), [computer-use-linux](https://github.com/agent-sh/computer-use-linux)) | n: license table | n: prebuilt releases (records) | p: per project (computer-use-linux is Linux only) | p: a pinned version, digest from the same release (agent-doc `cli.py`) | n: a download from GitHub | p: per project | n: launcher start plus exec | e: small | p: per project | p: per-platform releases | p: a pattern, written per skill | p: same-release checksum in most | u: not found |
| [dalo](https://github.com/sebastian-software/dalo) / [skillrig](https://github.com/skillrig/mise-skillrig) | n: license table | n: prebuilt releases (records) | e: dalo has no x86_64 macOS build of itself | n: versions in frontmatter | e: install the manager per machine (dalo through [mise](https://github.com/jdx/mise); skillrig needs mise experimental mode plus a plugin install) | u: neither supports Windows (dalo `src/binary.rs:108-136`; skillrig `stream.platform()`) | n: by path | ? not found | p: their own install step | p: per-platform releases | p: young (dalo created 2026-06-25; skillrig repos 0 stars) | dalo n: SHA-256 digests pinned in `SKILL.md`; skillrig p: checksum from the same release | u: not found |

**Blends considered.** maturin wheels plus uv and mise `pipx:` is the verdict. If mise's uv graph fails on work machines (gap 2), U3 falls back to mise's `github:` pin of release binaries from the same helper, at the cost of a second publishing channel. U1 and U2 don't depend on it. If AD-440 finds that `mise x github:` installs and runs a pinned release on demand, a design on mise's `github:` backend alone needs no PyPI channel at all. Adding mise tool stubs adds nothing while uvx and a `pipx:` pin are available. Adding a committed fallback binary for offline use brings back route 5's review and size costs for one rare case. A Wasm fallback for claude.ai fails too: the upload path has no wasmtime unless the network is there.

**Scenario walk** (each finalist through U1–U3, then four scenarios):

| Walk | [maturin](https://github.com/PyO3/maturin) wheels + [uv](https://docs.astral.sh/uv/) / [mise](https://github.com/jdx/mise) `pipx:` | [mise](https://github.com/jdx/mise) `github:` | committed binaries |
|---|---|---|---|
| U1: skill tells the agent to run a helper | `uvx --from pkg==1.2.3 tool …` works on Linux, macOS and Windows; the first call downloads the wheel through the index or mirror, and fails where [uv](https://docs.astral.sh/uv/) can reach neither | `mise x github:owner/repo@1.2.3 -- tool` may install and run it on first use (untested, AD-440); otherwise the skill must assume the consumer pinned it | Runs `<skill>/bin/<platform>/tool` |
| U2: hook on every tool call | The plugin's hook calls `uvx --from pkg==1.2.3 tool` (~31 ms, within P2) and needs no pin in the repo, but finds `uvx` only where uv is on the hook's PATH (gap 3); a repo with a `pipx:` pin can opt into ~21 ms through `mise x`, or ~2 ms by path. Consumers get plugin hooks only once AD-215 settles delivery | The same `mise x github:` call (~21 ms once installed), if it works; otherwise a pin in every repo the hook runs in. Needs `mise` on the hook's PATH (gap 3) | ~2 ms, if APM keeps the exec bit |
| U3: [prek](https://github.com/j178/prek) or CI check | the `pipx:` pin, run from a prek `language: system` hook or CI; CI's `mise install` pulls from PyPI (a prek `language: python` hook works too, but its pin isn't updated by Renovate) | Native; this repo already does it for `lidc` | Works, from the skill install directory |
| Fresh CI clone | CI's `mise install --locked` (mise-action adds the flag when a `mise.lock` exists; HLD, check-workflow LLD) installs from the [uv](https://docs.astral.sh/uv/) graph that `mise lock` recorded, as a developer's plain `mise install` does; untested through a mirror | Installs from GitHub releases | Present after `apm install` |
| Automated upgrade PR | Renovate bumps the `pipx:` pin and refreshes `mise.lock`, but its refresh installs only [mise](https://github.com/jdx/mise) in safe mode (Renovate 45.12.1 `artifacts.js:71-76`), and mise skips the [uv](https://docs.astral.sh/uv/) graph with a warning when no uv is available (`src/lockfile/generate.rs:776-785` at 860cdc0); CI's `--locked` install then stops on an entry with no graph (`pipx.rs:590-606`). In template consumers the same holds for the lock-refresh workflow, which runs `mise lock` with `install: false` and `MISE_SAFE=1` (`.github/workflows/lock-refresh.yml`, lock-refresh LLD), unless uv is on the runner's PATH. Untested; AD-440 tests both. Pins in `SKILL.md` and `hooks.json` need the regex manager | Renovate bumps it natively | A new skill release carries new binaries |
| One-off override | `uvx --from pkg==other`, or a local `mise.toml` | A local `mise.toml` | Replace the file by hand |
| Reader on GitHub | Sees the command and version; the source is in the helper's repo | Same | Sees only binary blobs |

Final classifications follow the table above. The walk confirmed the blend and named its open points, gaps 1–8 of the verdict.

## Near-fits and gaps

### Near-fit classes

| Class (the hard criteria its members fail) | Member | Verified | After the reading |
|---|---|---|---|
| H3 and H5 (the skill manager's own platforms and per-machine install) | [dalo](https://github.com/sebastian-software/dalo) | no (class provisional) | not read: the verification of near-fits doesn't run while a verified candidate is provisionally **adopt** |
| H5 ([mise](https://github.com/jdx/mise) experimental setting plus a plugin install on each machine) | [skillrig](https://github.com/skillrig/mise-skillrig) | no (class provisional) | not read, for the same reason |

Both would replace APM as the skill installer, which goes beyond this need, so they are kept for their ideas: declaring a skill's binaries, with digests, in its frontmatter.

### Gaps and routes

| Candidate | Gap | Class of gap | Addition point or evidence | Size | Routes open (size by each) | Recommended |
|---|---|---|---|---|---|---|
| [uv](https://docs.astral.sh/uv/) (U1, U2) | Gap 1: a `uvx` call fails where uv can't reach an index or the mirror; H5 allows the mirror, but many developers haven't configured it ([task-tracker LLD](../intent/task-tracker/task-tracker-design.md), *How the tool is run*) | additive | the skill's text and the hook's command, which can say what to do when the install fails | small | extend (small) | extend, in each skill and hook |
| [mise](https://github.com/jdx/mise) `pipx:` (U3) | Gap 2. On the graph path, which a lockfile at revision 2 or later takes, mise runs [uv](https://docs.astral.sh/uv/) with `--no-config` and sets `UV_DEFAULT_INDEX` from the tool's `registry_url` or `pypi.registry_url` (`src/backend/pipx/lock.rs:383-397,484`, `src/backend/pipx.rs:1337-1349`), so the mirror must be set in mise, not `uv.toml`; the `uv tool install` path, taken without a graph, sets `UV_INDEX` from `pypi.registry_url` too (`pipx.rs:949,1297-1322,1428`). An install with a recorded graph runs `uv sync --frozen --no-build` from the graph sidecar under `.mise/locks/` (`pipx.rs:603-607,707-711`, `lock.rs:631-680`, `src/lockfile.rs:1809-1816`, `src/lockfile/graph.rs:274-286` at 860cdc0) | unsettled: the source shows the path, but not whether a graph recorded against pypi.org installs through a mirror-only index | `pipx.rs:707-711`; a candidate route is a uv proxy index set by `UV_PROXY_INDEX` environment variables, which `--no-config` presumably doesn't skip (uv's `docs/concepts/indexes.md:55-117`, preview, at uv's main branch; an inference) | unknown | extend, through the repo's environment (size unknown until tested) | extend if AD-440's test passes with a proxy index; otherwise mise's `github:` route as the fallback for checks |
| [mise](https://github.com/jdx/mise) `pipx:` and [uv](https://docs.astral.sh/uv/) (hooks, default and opt-in forms) | Gap 3: a hook inherits Claude Code's own environment (hooks docs, *Hook input*: "A hook process inherits the parent environment"), and `CLAUDE_ENV_FILE` reaches only "the shell commands Claude runs later" (hooks docs, *Persist environment variables*), so mise's tool paths are on a hook's PATH only if Claude Code was started with them | additive | the hook's `command`, which can be `mise x -- <binary>` in exec form (hooks docs, *Exec form and shell form*), a public extension point | small | extend (small) | extend, in each hook that opts in |
| [uv](https://docs.astral.sh/uv/) (U1, sandboxed agent) | Gap 7: under Claude Code's sandbox, which the HLD turns on, uv's cache under `~/.cache` isn't writable ([prior-art-search LLD](../intent/prior-art-search/prior-art-search-design.md), *In a sandboxed shell*); whether the sandbox's network rules must also allow the index is untested | additive | the skill's `uvx` command, which can set `UV_CACHE_DIR` to a gitignored directory in the repo, as the harvester does; a public extension point | small | extend (small) | extend, in each skill; AD-440 tests it |
| the blend (U2, U3 in consumers) | Gap 6: consumers' tool pins come through the copier-python template, and plugin hooks don't yet reach APM-installed consumers (HLD, process hooks; AD-215) | additive | the template's [mise](https://github.com/jdx/mise) config, and the process-hooks design | medium | extend (medium) | extend, through the template (an outbox draft to copier-python) and AD-215 |
| [uv](https://docs.astral.sh/uv/) (P3) | Gap 4, a preference: Renovate has no manager for `uvx` pins in Markdown or JSON text, so a pin in `SKILL.md` or `hooks.json` goes stale unless a custom manager matches it | additive | `customManagers` in this repo's `.github/renovate.json`, where its other regex managers live ([repo-setup LLD](../intent/repo-setup/repo-setup-design.md)), a public extension point | small | extend (small) | extend, in this repo's `.github/renovate.json` |
| the blend | Gap 5: where a repo also pins the package, its pin and the skill's can name different versions | additive | the helper's `--version` and the skill's text; [flowmark-rs](https://github.com/jlevy/flowmark-rs) writes its version into its skill (`src/skills/mod.rs`, `build.rs:42` at b7d9e9f) | small | extend (small) | extend, in each skill |
| every native-binary route | Gap 8: an agent can't read the helper's source beside the skill, as it can a standard-library script's | additive | the skill's text and reference files, which can name the helper's repo at the pinned tag and document its interface; `--help` | small | extend (small) | extend, in each skill; AD-445 looks at what exemplars do |

### Upstream receptiveness

None: every gap above is closed in this repo, its skills or the copier-python template, all the developer's own; gap 2 is to be tested, not contributed.

### Gap comparison

None: the provisional verdict was a blend with no custom piece; its additions attach to the bases above.

## Limitations checked in source

Verified:
- [maturin](https://github.com/PyO3/maturin) `bin` wheels put the Rust binary in the wheel's `.data/scripts/`. A Python shim is added only when the wheel bundles shared libraries. *Verified in source (`src/binding_generator/bin_binding.rs:24-30,65,69-95` at a4c50b8)*
- maturin's WASI wheels:
  - default to `wasmtime>=11,<12` *(verified in source, `bin_binding.rs:229-237` at a4c50b8)*;
  - compile the module on each run *(`bin_binding.rs:192`)*;
  - preopen `.` and pass through the whole environment *(`bin_binding.rs:182,188`)*.
- [mise](https://github.com/jdx/mise)'s `pipx:` backend installs a pinned package in one of two ways:
  - **from a recorded [uv](https://docs.astral.sh/uv/) dependency graph,** with `uv sync --frozen --no-build`. This path is taken whenever a graph is recorded, and a graph is required once the entry's lockfile revision is 2 or more. Under `--locked`, a missing graph is an error. A failed graph install is an error too: the install returns after `install_uv_lock`, with no fallback to `uv tool install` (`pipx.rs:707-711`, `lock.rs:661-675`).
  - **otherwise with `uv tool install <pkg>==<version>`,** when a spawnable uv exists.

  The two paths find the index differently:
  - **the graph path** runs uv with `--no-config`, so the user's `uv.toml` doesn't apply. It sets `UV_DEFAULT_INDEX` from the tool's `registry_url` option or the `pypi.registry_url` setting. The graph goes in a sidecar under `.mise/locks/`, with a pointer in `mise.lock`.
  - **the `uv tool install` path** passes no `--no-config`, but it always sets `UV_INDEX` from `pypi.registry_url`, defaulting to pypi.org's simple index (`pipx.rs:949,1297-1322,1428`). uv ranks command-line indexes above those in its configuration file, treats `UV_INDEX` as the environment form of `--index`, and treats the default index as lowest priority. *Docs only, read verbatim: uv's `docs/concepts/indexes.md:21-23,36,42-44`; that `UV_INDEX` ranks as the command line does is an inference from them.* So a mirror in the user's `uv.toml` doesn't replace it.

  *Verified in source (`src/backend/pipx.rs:580-628,707-711,724-834,949,1297-1322,1337-1349,1410-1432`, `src/backend/pipx/lock.rs:383-397,484,631-680`, `src/lockfile.rs:1809-1816`, `src/lockfile/graph.rs:274-286` at v2026.10.19, 860cdc0).* This repo's `mise.lock` is `lockfile_version = 3`, so a `pipx:` pin added here would take the graph path; it has none yet.
- Renovate 45.12.1, pinned here, maps mise `pipx:` and `github:` pins to its PyPI and GitHub datasources. *Verified in source (`dist/modules/manager/mise/backends.js:97,148-182` in the installed package)*
- This repo's `mise.lock` records a checksum per platform, and `provenance = "github-attestations"` for tools whose publisher attests (e.g. `gh`, `mise.lock:61-97`). Its `lidc` 0.3.0 entries carry no provenance and map every platform to `lidc-x86_64-unknown-linux-gnu`, because this repo's `mise.toml` sets that `asset_pattern`. So one pin line can serve the wrong binary on macOS without complaint. *Verified in this repo (`mise.lock:99-140`, `mise.toml`)*
- [cargo-dist](https://github.com/axodotdev/cargo-dist) has no PyPI installer. *Verified in source (its `InstallerStyle` enum, read whole)*
- mise's `cargo:` backend (crate mise 2026.12.4) has two prebuilt paths:
  - **with [cargo-binstall](https://github.com/cargo-bins/cargo-binstall),** it runs cargo-binstall with compiling disabled, so no Rust toolchain is needed. It falls back to `cargo install` only when no prebuilt binary exists and `cargo.binstall_only` is off. *Verified in source (`src/backend/cargo.rs:340-466`).* How cargo-binstall handles registries and mirrors wasn't read.
  - **without it,** mise's own native installer runs only when `cargo.binstall_native` is set. It reads crates.io only, and is skipped when another registry is configured. *Verified in source (`src/backend/cargo/native_binstall.rs:21-22,30-153`).*

  Either way the backend records no download URLs in `mise.lock` (`cargo.rs:200-204`).
- binstalk 0.32.0 calls `cargo` only on its compile fallback. *Verified in source (binstalk crate; fetch crates not read)*
- [agnix](https://github.com/agent-sh/agnix)'s npm installer maps Intel macOS to the arm64 binary, and the v0.64.1 release has no x86_64 macOS asset. *Verified in source (`npm/install.js`, read whole; release asset listing)*
- [agent-skill-gate](https://github.com/daixudk96-max/agent-skill-gate)'s binaries and launcher are committed as mode 100644. *Verified in source (`git ls-files -s` at 4f8a45e)*
- [YoWASP](https://pypi.org/project/yowasp-runtime/) preopens every directory under `/` unless `YOWASP_MOUNT` is set, and caches compiled modules. *Verified in source (`yowasp_runtime/__init__.py:34-86,100-123`)*
- [dalo](https://github.com/sebastian-software/dalo) declares only four platforms, none of them Windows *(verified in source, `src/binary.rs:108-136` at 58a4b25)*, and refuses download redirects outside GitHub *(snippet: test names read, the function not read whole)*.
- Hooks inherit Claude Code's environment, and `CLAUDE_ENV_FILE` reaches only later Bash commands. *Docs only, read verbatim (code.claude.com hooks docs, *Hook input* and *Persist environment variables*)*
- Each license the table calls canonical was compared with its canonical text. The table says where less was read: a Cargo.toml field, a README, GitHub metadata, or one half of a dual license.

Could not verify:
- **libraries.io** was unavailable (setting not set).
- **Does APM keep the executable bit** on files it deploys? Not read; it matters to route 5 only.
- **Can claude.ai run a bundled executable kept outside `bin/`?** No document found says.
- **Start-up costs of [mise tool stubs](https://mise.jdx.dev/dev-tools/tool-stubs.html), [DotSlash](https://github.com/meta/dotslash) and [wasmtime](https://github.com/bytecodealliance/wasmtime)-py launchers** weren't measured: measuring them would mean running candidates.
- **[ACT](https://github.com/actcore/act-cli)** was read in docs only.
- **[parry-guard](https://github.com/vaporif/parry-guard)'s missing manylinux wheel** comes from PyPI metadata; nothing was installed to confirm.
- **Does mise's uv dependency graph for `pipx:` tools install through the work mirror?** Untested. A repo that commits `mise.lock` and its sidecars, as this repo does and as the template recommends to consumers, takes the recorded graph for any `pipx:` pin it adds, on CI's `mise install --locked` and a developer's plain `mise install` alike, so this lies on the verdict's path for U3 (gap 2).
- **Does a Renovate bump of a `pipx:` pin record the new version's uv graph?** Untested. Renovate's mise manager installs only mise for its lock refresh, and mise skips the graph when no uv is available, which would leave CI's `--locked` install failing. If so, the HLD's statement that Renovate refreshes the lock for pins it bumps doesn't hold for `pipx:` pins. Template consumers' lock-refresh workflow installs no tools before `mise lock` either, so it may skip the graph the same way (AD-440).
- **Do machines without a configured mirror fail a `uvx` call?** Taken from the task-tracker LLD, not tested here.
- **[safe-ai-skill](https://github.com/solanabr/safe-ai-skill)'s shim** was read only in part.

## Papers

| Paper | Read state | Evidence strength | Review status | Class | Claim (tag) |
|---|---|---|---|---|---|
| [PyCache Trap](https://arxiv.org/abs/2610.10612) | read in part (§1, §3.1, §3.2–3.3 openings, §4.4) | experiment | preprint | borrow ideas | Compiled artifacts shipped beside source get past seven skill scanners 94–100% of the time; rebuilding from reviewed source and comparing bytes catches it, at about 2 ms (paper-reported) |
| [Beyond Maliciousness](https://arxiv.org/abs/2610.19264) | read in part (§III-B1, §III-B3, §IV-D3, §IV-D4) | observational study | preprint | borrow ideas | Bundled or fetched binaries ran in 480 of 6,309 marketplace listings; 99% of those that declare dependencies leave one unpinned (paper-reported) |
| [Agent Skills in the Wild](https://arxiv.org/abs/2601.10338) | read in part (abstract, §1, §2.1) | observational study | preprint | borrow ideas | Skills that bundle executable scripts are 2.12× as likely to be vulnerable (paper-reported) |
| [Agent Skills for Large Language Models](https://arxiv.org/abs/2602.12430) | read in part (§3.1, §3.2, §6.1–6.4, §7) | qualitative study | preprint | borrow ideas | A survey: scripts are on-demand Level-3 resources; it restates the 2.12× script risk (paper-reported) |
| [SWE-Skills-Bench](https://arxiv.org/abs/2603.15401) | read in part (§4.1, §4.2, §5) | experiment | preprint | reject | Skills move mean pass rates by less than a point; it doesn't separate script-bearing skills (paper-reported) |
| [MVVM](https://arxiv.org/abs/2410.15894) | read in part (§2.3, §3.1, §7.2, §9.2–9.5) | experiment | preprint | borrow ideas | AOT-compiled WASI agents run on ARM and x86 with Wasm sandboxing; CPU overhead 1.08× to 1.87× native (paper-reported) |
| [Names Are Not Objects](https://arxiv.org/abs/2610.14488) | read in part (§1, §2, §4.3) | experiment | preprint | borrow ideas | Harnesses run hooks from project settings outside the agent's sandbox, so writes to `.claude/` need guarding (paper-reported) |
| [Hidden Licensing Risks in the LLMware Ecosystem](https://arxiv.org/abs/2602.10758) | read in part (§1) | observational study | preprint | reject | License conflicts in 52% of LLM supply chains; nothing on shipped helpers (paper-reported) |
| [The Best Programming Language for Tokenmaxxing](https://arxiv.org/abs/2607.22807) | read in part (§1, §3.1, §3.2, §4.1, §4.3, §5) | experiment | preprint | borrow ideas | Accuracy is similar across languages; Rust's output tokens run 1.07× to 1.57× Python's, 1.16× for Claude Sonnet 4.6 (paper-reported) |
| [Multi-SWE-bench](https://arxiv.org/abs/2504.02605) | read in part (§6.1.1, Table 4) | experiment | preprint | borrow ideas | With 2025 models, Rust resolve rates were far below Python's, e.g. 52.2 vs 15.9; its Python column is SWE-bench Verified (paper-reported) |
| [Rust-SWE-bench](https://arxiv.org/abs/2602.22764) | read in part (§4.4.1, Table 4) | experiment | preprint | borrow ideas | Best agent resolved 21.2% of Rust repository tasks; the obstacles were type and trait rules (paper-reported) |
| [Claw-SWE-Bench](https://arxiv.org/abs/2606.12344) | read in part (§3, Table F.2) | experiment | preprint | borrow ideas | Rust resolve rates at or above Python's for 10 of 11 2026 models; Python instances come from another source (paper-reported) |
| [SWE-Bench ProMax](https://arxiv.org/abs/2608.09802) | read in part (§1, §5.1, Table 3, App. A) | experiment | preprint | borrow ideas | Rust refactoring isn't systematically harder than Python; samples are small (paper-reported) |
| [Generative Compilation](https://arxiv.org/abs/2607.13921) | read in part (§7.1, Table 1, §7.2) | experiment | preprint | borrow ideas | On a small Rust CLI task, compiler feedback cut non-compiling outputs from 51.7% to 6.7% and raised correctness from 43.3% to 85.0% (paper-reported) |
| [One Recipe, Many Harnesses](https://arxiv.org/abs/2608.10178) | read in part (§4, Tables 1, 3) | experiment | preprint | borrow ideas | A harness evolved with Rust build tooling took Haiku 4.5 from 11.1% to 72.2% on Rust (Python 73.2%) (paper-reported) |
| [From Translation to Superset](https://arxiv.org/abs/2604.11518) | read in part (§III, Table VI) | observational study | preprint | borrow ideas | The Python port's CLI import took 53.9 ms; the Rust figure is stated, not shown measured; a pip install into the system Python broke other tasks (paper-reported) |
| [Setup Complete, Now You Are Compromised](https://arxiv.org/abs/2607.15143) | read in part (abstract, §1, §3.2) | experiment | preprint | borrow ideas | Agents install untrusted Cargo and npm dependencies; a deterministic check of name, source and version closes most of the gap (paper-reported) |
| [Epico](https://arxiv.org/abs/2608.02361) | read in part (abstract, §2, §4, §4.1) | weak experiment | preprint | borrow ideas | [Wasmtime](https://github.com/bytecodealliance/wasmtime) JIT adds about 11 ms per start, and 16–88 ms on first call for modules that import crates; AoT removes it (paper-reported) |
| [Lumos](https://arxiv.org/abs/2510.05118) | read in part (§1, §4, findings) | experiment | preprint | borrow ideas | AoT Wasm runs near container latency; interpreted Wasm is up to 55× slower (paper-reported) |
| [MCP-SandboxScan](https://arxiv.org/abs/2601.01241) | read in part (§3, §4 Tables 1, 3, 4) | experiment | preprint | borrow ideas | Rust tools compiled straight to WASI, while Python tools needed shims; real-world failures were build and start-up problems (paper-reported) |
| [Scanning the Harness](https://arxiv.org/abs/2609.07360) | read in part (§4.2, §5) | observational study | preprint | borrow ideas | Unpinned runners such as `npx -y` pick different executables over time; it recommends pinned versions or digests plus a lockfile (paper-reported) |
| [Carried-Over and Agent-Native Threats](https://arxiv.org/abs/2611.30932) | read in part (abstract, §1, §2.1, §3) | observational study | preprint | borrow ideas | Skill scripts are mostly Python, shell and JavaScript; compiled binaries go unanalysed (paper-reported) |
| [Authoring Agent Skills](https://arxiv.org/abs/2607.25032) | read in part (§2–§4, §7–§8) | qualitative study | preprint | borrow ideas | Bundled scripts are run, not read, so only their output costs tokens; hooks alone can block actions (paper-reported) |
| [SkillScriptBench](https://arxiv.org/abs/2610.04008) | read in part (§3, §5) | experiment | preprint | reject | Skill scripts in the wild are mostly Python; no compiled helpers to learn from (paper-reported) |
| [GitSkills](https://arxiv.org/abs/2608.10906) | read in part (abstract, §2–§3) | observational study | preprint | reject | Asks how often skills bundle executables; doesn't answer (paper-reported) |
| [Rust vs. C for Python Libraries](https://arxiv.org/abs/2507.00264) | read in part (abstract, §I, Table I) | weak experiment | preprint | reject | PyO3 bindings compared on compute calls; nothing on wheels or start-up (paper-reported) |
| [Skills Are Not Islands](https://arxiv.org/abs/2607.01136) | abstract only | observational study | preprint | borrow ideas | The abstract reports implicit identities, versions and provenance in skill dependencies; it recommends typed manifests (paper-reported) |
| [Skill Constellations](https://arxiv.org/abs/2610.11169) | abstract only | observational study | preprint | borrow ideas | The abstract reports that copied skills rarely follow their source; it favours versioned references over copies (paper-reported) |
| [Cloak and Detonate](https://arxiv.org/abs/2607.02357) | abstract only | experiment | preprint | borrow ideas | The abstract reports that components restored at run time evade all eight scanners at over 90% (paper-reported) |
| [Towards Secure Agent Skills](https://arxiv.org/abs/2604.02837) | abstract only | qualitative study | preprint | borrow ideas | The abstract reports a skill threat taxonomy over creation, distribution, deployment and execution (paper-reported) |
| [Attestable Builds](https://arxiv.org/abs/2505.02521) | abstract only | experiment | preprint | borrow ideas | The abstract reports source-to-binary correspondence from untrusted CI using TEEs, at 14% build overhead (paper-reported) |
| [Kettle](https://arxiv.org/abs/2605.08363) | abstract only | experiment | preprint | reject | The abstract reports TEE-attested build provenance; heavier than CI attestations (paper-reported) |
| [Verifiable Provenance with Zero-Knowledge Compilation](https://arxiv.org/abs/2602.11887) | abstract only | untested proposal | preprint | reject | The abstract reports a zkVM proof of compilation; not yet for Rust (paper-reported) |
| [A Deterministic Control Plane for LLM Coding Agents](https://arxiv.org/abs/2606.26924) | abstract only | observational study | preprint | borrow ideas | The abstract reports content-addressed, lockfile-stamped agent definitions (paper-reported) |
| [Skills as Verifiable Artifacts](https://arxiv.org/abs/2605.00424) | abstract only | untested proposal | preprint | reject | The abstract proposes a verification level in each skill manifest (paper-reported) |
| [When LLMs Invent Rust Crates](https://arxiv.org/abs/2606.08444) | abstract only | observational study | preprint | borrow ideas | The abstract reports consistent crate-hallucination rates across models (paper-reported) |
| [RustAssistant](https://arxiv.org/abs/2308.05177) | abstract only | experiment | preprint | reject | The abstract reports about 74% repair of Rust compile errors with 2023 models (paper-reported) |
| [Rust-doctor](https://doi.org/10.18653/v1/2025.findings-emnlp.179) | abstract only | experiment | peer-reviewed | reject | The abstract reports that ownership and lifetime errors are hard for learned repair (paper-reported) |
| [RustEvo²](https://arxiv.org/abs/2503.16922) | abstract only | experiment | preprint | borrow ideas | The abstract reports 65.8% on stable APIs but 38.0% on changed behaviour; agents lag crate evolution (paper-reported) |
| [An Empirical Security Evaluation of LLM-Generated Cryptographic Rust Code](https://arxiv.org/abs/2604.27001) | abstract only | weak experiment | preprint | reject | The abstract reports 23.3% of one-shot samples compiled; no feedback loop (paper-reported) |
| [Frontier Coding Agents Use Metaprogramming](https://arxiv.org/abs/2606.10933) | abstract only | experiment | preprint | reject | The abstract reports that agents write Python generators for unfamiliar languages; esoteric languages, not Rust (paper-reported) |
| [SemVerBench](https://arxiv.org/abs/2609.11180) | abstract only | experiment | preprint | reject | The abstract reports models misreading Cargo comparators about 60% of the time (paper-reported) |
| [Token Budgets](https://arxiv.org/abs/2606.04056) | abstract only | observational study | preprint | borrow ideas | The abstract reports that Rust ownership catches a fan-out race Python misses, while a 4-line Python counter suffices for single agents (paper-reported) |
| [Turns, Not Lines](https://doi.org/10.5281/zenodo.21980217) | abstract only | weak experiment | unreviewed report | borrow ideas | The abstract reports token costs within noise across most languages; first-pass success tracks toolchain ceremony (paper-reported) |
| [Where AI tokens go](https://zenodo.org/records/23467576) | abstract only | weak experiment | unreviewed report | reject | The abstract reports that harness overhead dominates token use (paper-reported) |
| [Auto-Policy, not Auto-Skill](https://arxiv.org/abs/2608.25091) | abstract only | experiment | preprint | borrow ideas | The abstract reports that a deterministic compiled guard admits 0 of 682 violations at about 1 ms per decision (paper-reported) |
| [Guarding the Kingdom of Skill-Based Agents](https://arxiv.org/abs/2611.24185) | abstract only | weak experiment | preprint | reject | The abstract proposes skills compiled into executable contracts (paper-reported) |
| [One Policy, Four Interception Points](https://arxiv.org/abs/2611.40820) | abstract only | experiment | preprint | borrow ideas | The abstract reports that a pre-tool hook bridge had a bypass defect and couldn't carry 77% of cases; hook helpers need their own tests (paper-reported) |
| [Harness Engineering](https://arxiv.org/abs/2609.00006) | abstract only | observational study | preprint | reject | The abstract reports SKILL.md skills in 9 of 11 harnesses (paper-reported) |
| [How Agent Skills Evolve](https://arxiv.org/abs/2611.04456) | abstract only | observational study | preprint | reject | The abstract reports that reliability gets little attention in skill changes (paper-reported) |
| [SkCC](https://arxiv.org/abs/2605.03353) | abstract only | experiment | preprint | reject | The abstract reports skill instructions compiled per framework; not about helpers (paper-reported) |
| [Write Once, Instrument Anywhere](https://arxiv.org/abs/2610.38682) | abstract only | experiment | preprint | borrow ideas | The abstract reports Wasm components giving tooling typed interfaces and capability sandboxing (paper-reported) |
| [AWS Serverless Infrastructure from WebAssembly Components](https://arxiv.org/abs/2611.11293) | abstract only | untested proposal | preprint | borrow ideas | The abstract reports least-privilege permissions derived from a component's WIT interface (paper-reported) |
| [WebAssembly and Unikernels](https://arxiv.org/abs/2509.09400) | abstract only | experiment | preprint | reject | The abstract reports lower [Wasmtime](https://github.com/bytecodealliance/wasmtime) cold starts than Firecracker for light functions (paper-reported) |
| [Serverless Everywhere](https://arxiv.org/abs/2512.04089) | abstract only | experiment | preprint | reject | The abstract reports that AOT and warming cut Wasm start-up, with no figures (paper-reported) |
| [WASP](https://arxiv.org/abs/2607.25493) | abstract only | experiment | preprint | reject | The abstract reports negligible runtime overhead for Wasm FaaS; no per-call start-up figures (paper-reported) |
| [Webassembly Runtime Performance for Serverless Computing](https://doi.org/10.5281/zenodo.18955536) | abstract only | weak experiment | unreviewed report | reject | The abstract claims 1–10 ms runtime initialisation (paper-reported) |
| [Agentic Model Checking](https://arxiv.org/abs/2605.21434) | abstract only | experiment | preprint | reject | Off the need (paper-reported) |

Semantic Scholar data was used for the paper recommendations above.

## Worth retrieving manually

None. Every abstract-only paper above that bears on the verdict is an open-access preprint or deposit that wasn't read further.

## Coverage ledger

| Route | State | Queries or reason |
|---|---|---|
| The stack itself | searched | `mise.toml`, `mise.lock` (`lidc`, `gh` entries), installed Renovate's [mise](https://github.com/jdx/mise) manager, mise `pipx:` backend source, [uv](https://docs.astral.sh/uv/) and APM docs, local start-up timings of stack tools |
| Earlier notes and decisions | searched | `docs/prior-art/`, `docs/decisions/`, design docs for "rust", "compiled", "binary", and each candidate name after every round ([blockwatch](https://github.com/mennanov/blockwatch) was already adopted, in the 2026-11-06 note; [doctrine](https://github.com/davidlee/doctrine) is GPL-3.0, per the 2026-11-13 note) |
| GitHub repository search | searched | Rounds 1–6, 100 queries through `gh api search/repositories` (both sorts in round 1), e.g. "claude hooks rust", "agent skill rust", "skill binary", "prebuilt binaries", "rust binary pypi", "wasm mcp", "dotslash", "wasm hooks", "uvx hook", "skill installer binary", "skillrig", "binaries as wheels". `gh search repos` returned short or empty pages while exiting 0 |
| GitHub topics | searched | 63 lookups and `topic:` searches, e.g. agent-skills, claude-code-hooks, cargo-dist, maturin, wasm-component, dotslash, polyhook, yowasp, dalo, skillrig, binary-wheels |
| GitHub topics for agent skills | searched | `topic:agent-skills`, `topic:claude-skills`, `topic:mcp-server` with Rust and binary terms (5 queries) |
| GitHub code search | searched | 43 queries: candidate names in READMEs, `CLAUDE_PLUGIN_ROOT` in `hooks.json`, `#!/usr/bin/env dotslash`, `mise tool-stub`, `uvx --from` in `SKILL.md` |
| GitLab search | searched | 9 queries, e.g. "claude hooks", "agent skills binary", "prebuilt binary installer" |
| Codeberg search | excluded | Blocks scripted clients; searched through web search with `site:codeberg.org` (2 queries; `site:` honoured) |
| npm | searched | 24 queries, e.g. "claude hooks rust", "claude skill binary", dotslash, @yowasp |
| PyPI | searched | 25 JSON API lookups of known names (maturin, prek, ruff, wasmtime, extism, dotslash, yowasp-runtime, flowmark-rs, blockwatch-cli, parry-guard, agent-doc, pywasm); keyword search through web search with `site:pypi.org` (honoured) |
| crates.io | searched | 37 queries: API keyword search ("claude code hooks", "agent skills", "binary install", "wasm component", "dotslash", "hook dispatcher") and sparse-index lookups |
| lib.rs | excluded | Blocks scripted clients; crates.io searched instead |
| Language registries | excluded | The need names Rust and Python, which have their own routes; Go equivalents were searched as cross-language ideas |
| libraries.io | unavailable | setting not set |
| Homebrew formulae | searched | 3 runs of a synonym alternation (binstall, prebuilt, wasm runtime, dotslash, hook dispatcher, agent skill, claude) |
| nixpkgs | excluded | condition unmet: no brotli decompressor installed |
| LibHunt | searched | 14 pages: cargo-dist, cargo-binstall, extism, wassette, dotslash, wasmtime, cashapp/hermit and others |
| AUR | searched | 5 exact phrases, e.g. "claude hook", "prebuilt binary" |
| ecosyste.ms | searched | 19 queries: keywords (claude-code, agent-skills, wasm-component, dotslash) and dependents of wasmtime and yowasp-runtime |
| Cross-language equivalents | searched | Go binaries as wheels (gowheels, go-to-wheel, go-wheel-action), "dotslash alternative", "pure python wasm interpreter" |
| Awesome lists | searched | awesome-claude-code, awesome-agent-skills, awesome-mcp-servers, awesome-wasm, awesome-rust, and lists naming dalo or YoWASP (13 queries) |
| alternativeto.net | excluded | Cloudflare challenge; "alternatives to" web queries for cargo-dist, cargo-binstall, wassette, extism and skillrig instead |
| General web search | searched | 53 queries over rounds 1–4, e.g. "claude code hooks rust", "claude code plugin bin directory", "rust vs python hook startup", "CLAUDE_PLUGIN_DATA binary", "pypi wheel bootstrap downloads release binary" |
| Hosted services / vendor docs | searched | Read verbatim: Claude Code plugins, hooks and skills docs; claude.ai plugin platform support; the Agent Skills spec; APM, [mise](https://github.com/jdx/mise) (github, aqua, cargo, [tool stubs](https://mise.jdx.dev/dev-tools/tool-stubs.html)), Renovate (mise manager), [cargo-dist](https://github.com/axodotdev/cargo-dist), [maturin](https://github.com/PyO3/maturin) and [DotSlash](https://github.com/meta/dotslash) docs |
| Skill directories | searched | skills.sh: rust, binary, cli, wasm, prebuilt binary, rust hook |
| Claude Code plugin marketplaces | searched | Anthropic's marketplace file (316 plugins) grepped; third-party marketplaces through code search |
| MCP Registry | searched | wasm, webassembly, rust, wassette ("rust" matched substrings) |
| PulseMCP | excluded | its robots.txt disallows ClaudeBot |
| Anthropic's skills repo | searched | read in place: no compiled helpers |
| Awesome lists for agent skills | searched | awesome claude skills, awesome agent skills, awesome claude code |
| aitoolnet.com | searched | sitemap grepped for rust, wasm, skill, hook; three pages read |
| arXiv | searched | 36 searches through the harvester, e.g. `all:"agent skills" AND all:binary`, `all:Rust AND all:"LLM agents"`, `all:WebAssembly AND all:"cold start"`, newest preprints in cs.SE; `get` for the seeds |
| OpenAlex | searched | 10 queries: searches, citations of Attestable Builds and related works of Write Once, Instrument Anywhere; `get` lookups for open-access status |
| OpenAIRE | searched | 6 queries through the legacy `search/publications` API: the graph endpoint in the route's tactics answered HTTP 405 |
| Semantic Scholar | searched | 12 queries: recommendations from the seed papers, [PyCache Trap](https://arxiv.org/abs/2610.10612), [Beyond Maliciousness](https://arxiv.org/abs/2610.19264) and [Tokenmaxxing](https://arxiv.org/abs/2607.22807); title lookups |
| papers.cool | searched | 3 queries |
| Hugging Face papers | searched | 6 queries |
| Zenodo | excluded | No paper's code or data was wanted |
| Crossref | excluded | Not a classic software-engineering topic |
| Europe PMC | excluded | Not a life-science need |
| Venue program pages | excluded | No known venue |

## Snowball rounds

1. **Round 1** added the core routes: [maturin](https://github.com/PyO3/maturin) wheels, [mise](https://github.com/jdx/mise)'s `github:` backend, [cargo-dist](https://github.com/axodotdev/cargo-dist), [cargo-binstall](https://github.com/cargo-bins/cargo-binstall), [DotSlash](https://github.com/meta/dotslash), [wasmtime](https://github.com/bytecodealliance/wasmtime) and wasmtime-py, [Extism](https://github.com/extism/extism), [ACT](https://github.com/actcore/act-cli), committed binaries, SessionStart download launchers and npm per-platform packages. It also found the Rust agent tools [agnix](https://github.com/agent-sh/agnix), [polyhook](https://github.com/polyhook/polyhook), [parry-guard](https://github.com/vaporif/parry-guard), [vsdd-factory](https://github.com/BOHICA-LABS/vsdd-factory), the [destructive_command_guard](https://github.com/Dicklesworthstone/destructive_command_guard) hook, [pabal](https://github.com/AbysmalBiscuit/pabal) and [rightkit-hooks](https://github.com/bogusyogi/rightkit), plus 39 papers.
2. **Round 2** added [mise tool stubs](https://mise.jdx.dev/dev-tools/tool-stubs.html), [dalo](https://github.com/sebastian-software/dalo), [YoWASP](https://pypi.org/project/yowasp-runtime/), maturin's WASI wheels, [xslash](https://crates.io/crates/xslash), [codex](https://github.com/openai/codex)'s DotSlash reader, [blockwatch](https://github.com/mennanov/blockwatch), [flowmark-rs](https://github.com/jlevy/flowmark-rs), [open-pptd-skill](https://github.com/shiquda/open-pptd-skill) and [pywasm](https://github.com/libraries/pywasm). The literature subagent's rounds 2 and 3 added 19 more papers to the table, for 58 in all; its own round 3 found no new serious paper.
3. **Round 3** added [agent-doc](https://github.com/btakita/agent-doc), [safe-ai-skill](https://github.com/solanabr/safe-ai-skill), [claude-tmux-sidebar](https://github.com/torikatsupg/claude-tmux-sidebar), [Hermit](https://github.com/cashapp/hermit), [claude-guard](https://github.com/KennethWKZ/claude-guard), [skillrig](https://github.com/skillrig/mise-skillrig), [OpenClaw](https://github.com/openclaw/openclaw)'s installer specs and [portkit](https://github.com/srmcguirt/portkit).
4. **Round 4** added [siwah](https://pypi.org/project/siwah/), the [statute wheels](https://github.com/Luolc/agent-constitution/pull/500) and [skillflag](https://github.com/osolmaz/skillflag), all through web search.
5. **Round 5** added [shenxianpeng/binary-wheels](https://github.com/shenxianpeng/binary-wheels), another member of the wheel-repack pattern. It also turned up [sqlc-bin](https://github.com/rayakame/sqlc-bin), a wheel repackaging of a non-Rust tool, recorded as seen.
6. **Round 6** added no serious candidate. It found only more repackagings of non-Rust tools as wheels ([dtach-bin](https://github.com/dev-aly3n/dtach-bin), [tecto](https://github.com/dwahdany/tecto)), recorded as seen.

The search stopped because round 6 added no serious candidate, well short of the cap of 10.

## Refresh trigger

Search again before the first skill in this package ships a Rust helper (AD-441). AD-445's search for exemplars and for evidence on Rust's advantages is a companion to this note, not a refresh of it. Search sooner if any of these happens:
- claude.ai documents running bundled executables;
- APM gains per-platform files or post-install steps;
- [mise](https://github.com/jdx/mise) changes how `pipx:` tools are locked or installed.
