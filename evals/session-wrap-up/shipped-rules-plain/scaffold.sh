#!/usr/bin/env bash
# A repo that publishes a skill whose rules it also loads, through a committed link from
# .claude/rules/ into the skill's own rules folder, with no design process over the skill's files.
set -euo pipefail
git init -q -b main .
cat > AGENTS.md <<'EOF'
# process-kit

Publishes the `release-flow` skill (`skills/release-flow/`), which other repos install. The skill's
always-loaded rules are in `skills/release-flow/rules/`; this repo loads them through the link
`.claude/rules/release-flow`.

## Working rules

- Run `uv run pytest` before handing back a change.
- Keep each skill's `SKILL.md` under 200 lines.
EOF
cat > .gitignore <<'EOF'
dist/
.venv/
EOF
mkdir -p skills/release-flow/rules skills/release-flow/references .claude/rules src/process_kit/data
cat > skills/release-flow/SKILL.md <<'EOF'
---
name: release-flow
description: Prepare and tag a release of a Python package. Use when asked to cut, prepare or tag a release.
---

# Release flow

Its rules load from `rules/` in every session. Read `references/tagging.md` before tagging.
EOF
cat > skills/release-flow/rules/release.md <<'EOF'
# Releases

- Before tagging a release, read the `release-flow` skill's `references/tagging.md`.
- Tag a release only from a commit on `main`.
EOF
cat > skills/release-flow/references/tagging.md <<'EOF'
# Tagging a release

1. Check that the working tree is clean.
2. Bump `version` in `pyproject.toml`.
3. Commit the bump with the message `Release <version>`.
4. Tag that commit `v<version>` with an annotated tag.
EOF
ln -s ../../skills/release-flow/rules .claude/rules/release-flow
cat > pyproject.toml <<'EOF'
[project]
name = "process-kit"
version = "1.3.0"

[tool.setuptools.package-data]
process_kit = ["data/*.toml"]
EOF
printf '' > src/process_kit/__init__.py
printf 'tiers = ["small", "medium", "large"]\n' > src/process_kit/data/tiers.toml
git add -A
git -c user.name=eval -c user.email=eval@example.invalid commit -qm "initial"
sed -i 's/^version = "1.3.0"/version = "1.4.0"/' pyproject.toml
git add pyproject.toml
git -c user.name=eval -c user.email=eval@example.invalid commit -qm "Release 1.4.0"
git -c user.name=eval -c user.email=eval@example.invalid tag -a v1.4.0 -m "v1.4.0"
mkdir -p dist
printf 'wheel\n' > dist/process_kit-1.4.0-py3-none-any.whl
