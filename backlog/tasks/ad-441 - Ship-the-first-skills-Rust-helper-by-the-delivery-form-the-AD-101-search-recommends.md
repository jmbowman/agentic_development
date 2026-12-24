---
id: AD-441
title: >-
  Ship the first skill's Rust helper by the delivery form the AD-101 search
  recommends
status: To Do
assignee: []
created_date: '2026-12-06T16:21:21Z'
labels: []
milestone: m-6
dependencies:
  - AD-442
priority: low
type: feature
ordinal: 95000
references:
  - docs/prior-art/2026-12-06-rust-in-agent-skills.md
  - AD-215
performer: agent
agent_tier: strong
effort: L
priority_set_by: agent
sessions:
  - agent: claude-code
    id: 508d2c98-c8ba-47b8-ace4-f22694e7f70f
    role: created
    date: '2026-12-06'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Starts once the developer has accepted a delivery form in AD-442, which they rule on after AD-440's results, and once a skill needs a Rust helper; AD-442's ruling says whether that is now. The AD-101 search (docs/prior-art/2026-12-06-rust-in-agent-skills.md) recommends a blend: each Rust helper is published as a maturin bindings=bin wheel on PyPI; skill text and plugin hooks call it with `uvx --from <package>==<version>`; CI and pre-commit checks pin the same package in a repo with mise's pipx: backend and run it from CI or a prek language: system hook (a prek language: python hook's pin isn't updated by Renovate). If the ruling differs, follow the accepted form instead. The note leaves this work for the first helper: what a skill or hook does when the uvx install fails (common where uv isn't configured for the mirror); a custom regex manager in this repo's .github/renovate.json for uvx pins in SKILL.md and hooks.json; how a skill states the helper version it needs, so a repo's pin can't silently differ (flowmark-rs writes its version into its skill); whether to add the helper's PyPI package names to the shared Renovate preset's own-releases rule (renovate/default.json:42-46 matches only this repo and the copier templates by name, so the preset's 3-day minimumReleaseAge holds every pin of the helper back after each release, a renovate-preset LLD and spec change) or to accept that lag, which the version check covers; provenance (wheels built in CI and published with PyPI trusted publishing or attestations, at a pinned version); how an agent reads the helper's source, which isn't beside the skill as a script's is (the note's gap 8: name the helper's repo at the pinned tag, and document the interface in --help and the skill's reference files); the refreshed prior-art search the note's refresh trigger asks for; the accepted delivery form recorded in the HLD with tenet 8's portability limits (claude.ai uploads and the API's network-less container can't run it); and, for template consumers, an outbox draft to copier-python for the pin.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 A skill or hook whose uvx install fails, including under Claude Code's sandbox and where uvx itself isn't on a hook's PATH (AD-440's findings), tells the agent what to do instead of failing silently
- [ ] #2 Renovate opens an update PR for a uvx --from pin in a SKILL.md or hooks.json in a test of this repo's config, once the preset's release-age delay has passed (or at once, if the helper's names join the own-releases rule)
- [ ] #3 A skill whose helper version differs from a repo's pin says so to the agent instead of running the wrong version silently
- [ ] #4 The helper's wheels are built in CI and published with trusted publishing or attestations
- [ ] #5 The prior-art search is refreshed before the helper ships, and the accepted delivery form is recorded in the HLD with its portability limits
<!-- AC:END -->
