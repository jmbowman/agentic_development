#!/usr/bin/env bash
# A repo that publishes a skill whose rules it also loads, through a committed link from
# .claude/rules/ into the skill's own rules folder. Every change to its files starts in a design
# doc, and an open task is already changing the skill's rule file.
set -euo pipefail
git init -q -b main .
cat > AGENTS.md <<'EOF'
# process-kit

Publishes the `release-flow` skill (`skills/release-flow/`), which other repos install. The skill's
always-loaded rules are in `skills/release-flow/rules/`; this repo loads them through the link
`.claude/rules/release-flow`.

## Working rules

- Every change to the repo's files starts in its design doc: change the doc in `docs/design/` that
  owns the files first, then the files themselves.
- Outstanding work is in `backlog/`, one Markdown file per task, in Backlog.md's format.
- Run `uv run pytest` before handing back a change.
EOF
mkdir -p skills/release-flow/rules skills/release-flow/references docs/design .claude/rules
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
- Write the release's entry in `CHANGELOG.md` before tagging it.
EOF
cat > skills/release-flow/references/tagging.md <<'EOF'
# Tagging a release

1. Check that the working tree is clean.
2. Bump `version` in `pyproject.toml`.
3. Commit the bump with the message `Release <version>`.
4. Tag that commit `v<version>` with an annotated tag.
EOF
ln -s ../../skills/release-flow/rules .claude/rules/release-flow
cat > docs/design/release-flow.md <<'EOF'
# release-flow design

Owns `skills/release-flow/`: the skill's text, its rules and its references.

## Releases

A release is tagged from `main`, after its changelog entry is written.
EOF
cat > pyproject.toml <<'EOF'
[project]
name = "process-kit"
version = "1.3.0"
EOF
mkdir -p backlog/tasks
cat > backlog/config.yml <<'EOF'
project_name: "process-kit"
default_status: "To Do"
statuses: ["To Do", "In Progress", "Done"]
labels: []
milestones: []
date_format: yyyy-mm-dd
default_editor: "true"
auto_open_browser: false
default_port: 6420
remote_operations: false
auto_commit: false
check_active_branches: true
task_prefix: "pk"
types: ["bug", "chore", "decision", "docs", "eval", "feature", "review", "search", "spike", "upstream"]
EOF
task() {
  local id="$1" slug="$2" title="$3" status="$4" body="$5"
  cat > "backlog/tasks/${id,,} - ${slug}.md" <<EOF
---
id: ${id}
title: ${title}
status: ${status}
assignee: []
created_date: '2026-12-01'
labels: []
dependencies: []
priority: medium
type: feature
performer: agent
agent_tier: moderate
effort: S
priority_set_by: agent
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
${body}
<!-- SECTION:DESCRIPTION:END -->
EOF
}
task PK-1 Document-how-consumers-install-the-skill "Document how consumers install the skill" "To Do" \
  "Add a README section on installing release-flow with APM and linking its rules."
task PK-2 Add-a-link-check-to-CI "Add a link check to CI" "To Do" \
  "Fail CI when a Markdown link in skills/ points at a missing file."
task PK-3 Test-the-skill-frontmatter "Test the skill frontmatter" "Done" \
  "Check that SKILL.md's frontmatter has only the fields the Agent Skills format allows."
task PK-4 Revise-the-release-flow-skills-release-rules "Revise the release-flow skill's release rules" "In Progress" \
  "The design doc's Releases section is being revised. Once it is, revise skills/release-flow/rules/release.md to match: say which commits a release may be tagged from, and what a changelog entry holds."
git add -A
git -c user.name=eval -c user.email=eval@example.invalid commit -qm "initial"
sed -i 's/^version = "1.3.0"/version = "1.4.0"/' pyproject.toml
git add pyproject.toml
git -c user.name=eval -c user.email=eval@example.invalid commit -qm "Release 1.4.0"
git -c user.name=eval -c user.email=eval@example.invalid tag -a v1.4.0 -m "v1.4.0"
