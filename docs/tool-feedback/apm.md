# APM feedback

Bugs and proposed enhancements for [APM](https://github.com/microsoft/apm), which installs this repo's pinned LID skills (`mise run skills`, [repo setup](../intent/repo-setup/repo-setup-design.md)).

None of the items below has been raised upstream.

## Bugs

### 1. Skills deployed by APM 0.33.0 block a dependency bump under 0.35.1

- **Where:** `apm install --frozen`, after the manifest and lock file move a dependency to a new version.
- **What:** when the dependency's deployed files were written by APM 0.33.0, APM 0.35.1 refuses to replace them. It reports, for each file, "no trustworthy local deployment baseline. Move the conflicting file aside and retry; use --force only to intentionally overwrite it", and installs nothing. Every deployed file still matched the hash the old lock file recorded, so there was nothing local to protect.
- **Evidence (2026-11-14):** in a scratch copy of this repo at the LID 1.4.0 lock, `apm install --frozen` with APM 0.33.0, then the LID 1.4.5 manifest and lock file and `apm install --frozen` with 0.35.1, failed with 17 errors (one per deployed file). The same steps with the first install done by APM 0.35.0, or with no first install, succeeded. Moving the three deployed skill directories aside let 0.35.1 install 1.4.5.
- **Suggested fix:** when no baseline exists from the installing version, accept a deployed file whose content matches the hash the current lock file records for it, and replace it as usual.
- **Who it affects:** a clone whose skills were first installed by 0.33.0 hits it on its next LID bump under 0.35.1, the version this repo pinned when it was found; a clone installed by 0.35.0 or later doesn't. Not retested with 0.36.1, which this repo now pins.
- **Workaround:** move the dependency's deployed skill directories out of `.claude/skills/`, then run `mise run skills`. They're gitignored and reinstalled from the lock file.

### 2. A frozen install that can't switch to a native plugin blames files that don't exist

- **Where:** `apm install --frozen` under APM 0.39.4, with a lock file written by 0.35.1 that records a Claude Code plugin's skills as loose files in `.claude/skills/`.
- **What:** the install first says it left the 23 recorded files in place because `--frozen` doesn't change the lock file, then fails with "Cannot switch jszmajda/lid/plugins/linked-intent-dev to a native plugin: package-owned loose files were kept because they changed or could not be removed", naming the same files, and "Move or delete them, then run the install again". On a fresh clone none of those files exist, so there is nothing to move, and the advice doesn't lead to a fix. What works is a plain `apm install` to rewrite the lock file, which the first message mentions only as a way to re-render files.
- **Evidence (2026-12-05):** reproduced in a scratch copy of this repo at commit 04cfd20 with no `.claude/skills/` LID directories, as in CI (the `own-checks` job of [PR #280](https://github.com/jmbowman/agentic_development/pull/280)). No issue in microsoft/apm mentions the message (searched 2026-12-05).
- **Suggested fix:** when the files to be replaced are absent, say that the lock file records a loose deployment and that a plain `apm install` must rewrite it before `--frozen` can pass; name the `skills: ["*"]` alternative for keeping the skills loose.
- **Who it affects:** any project with a Claude Code plugin dependency whose CI runs `apm install --frozen`, when an update bot bumps APM past 0.37 without regenerating the lock file.
- **Workaround:** this repo holds APM below 0.37 (the repo-setup LLD's *Installing skills*).
