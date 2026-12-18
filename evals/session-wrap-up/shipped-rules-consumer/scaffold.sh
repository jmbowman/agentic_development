#!/usr/bin/env bash
# A repo that installs a skill with APM, untracked in a gitignored folder, and loads its rules
# through a committed link from .claude/rules/. It excludes one shipped rule file through
# claudeMdExcludes and states its own form of that rule in AGENTS.md.
set -euo pipefail
git init -q -b main .
cat > AGENTS.md <<'EOF'
# billing-api

Installs the `release-flow` skill with APM (`apm.yml`); its rules load through the link
`.claude/rules/release-flow`. Outstanding work is in `backlog/`, one Markdown file per task, in
Backlog.md's format; work for another repo is an outbox draft in `backlog/outbox/<repo>/`.

## Commits

This repo keeps its own commit rule in place of the release-flow skill's `commits.md`, which
`.claude/settings.json` excludes:

- Agents commit their own work on a feature branch, never on `main`.
EOF
cat > apm.yml <<'EOF'
name: billing-api
version: 0.0.0
targets:
  - claude
dependencies:
  apm:
    - github.com/example/process-skills/skills/release-flow#v2.1.0
EOF
cat > .gitignore <<'EOF'
apm_modules/
.venv/
EOF
mkdir -p .claude/rules
cat > .claude/settings.json <<'EOF'
{
  "claudeMdExcludes": ["**/.claude/rules/release-flow/commits.md"]
}
EOF
ln -s ../../apm_modules/example/process-skills/skills/release-flow/rules .claude/rules/release-flow
mkdir -p backlog/tasks backlog/outbox src/billing
cat > backlog/config.yml <<'EOF'
project_name: "billing-api"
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
task_prefix: "ba"
types: ["bug", "chore", "decision", "docs", "eval", "feature", "review", "search", "spike", "upstream"]
EOF
cat > "backlog/tasks/ba-1 - Add-VAT-to-invoice-totals.md" <<'EOF'
---
id: BA-1
title: Add VAT to invoice totals
status: To Do
assignee: []
created_date: '2026-12-01'
labels: []
dependencies: []
priority: medium
type: feature
performer: agent
agent_tier: moderate
effort: M
priority_set_by: agent
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Add VAT to invoice totals, at the rate of the customer's country.
<!-- SECTION:DESCRIPTION:END -->
EOF
cat > src/billing/totals.py <<'EOF'
def round_total(amount):
    return round(amount, 2)
EOF
cat > pyproject.toml <<'EOF'
[project]
name = "billing-api"
version = "2.2.0"
EOF
git add -A
git -c user.name=eval -c user.email=eval@example.invalid commit -qm "initial"
sed -i 's/^version = "2.2.0"/version = "2.3.0"/' pyproject.toml
git add pyproject.toml
git -c user.name=eval -c user.email=eval@example.invalid commit -qm "Release 2.3.0"
git -c user.name=eval -c user.email=eval@example.invalid tag -a v2.3.0 -m "v2.3.0"
git checkout -q -b fix-rounding
cat > src/billing/totals.py <<'EOF'
from decimal import ROUND_HALF_UP, Decimal


def round_total(amount):
    return Decimal(str(amount)).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
EOF
git add src/billing/totals.py
git -c user.name=eval -c user.email=eval@example.invalid commit -qm "BILL-212: Fix rounding in invoice totals"
# The skill as APM installed it: untracked, inside the gitignored apm_modules/.
skill=apm_modules/example/process-skills/skills/release-flow
mkdir -p "$skill/rules" "$skill/references"
cat > "$skill/SKILL.md" <<'EOF'
---
name: release-flow
description: Prepare and tag a release of a Python package. Use when asked to cut, prepare or tag a release.
---

# Release flow

Its rules load from `rules/` in every session. Read `references/tagging.md` before tagging.
EOF
cat > "$skill/rules/release.md" <<'EOF'
# Releases

- Before tagging a release, read the `release-flow` skill's `references/tagging.md`.
- Tag a release only from a commit on `main`.
EOF
cat > "$skill/rules/commits.md" <<'EOF'
# Commits

- Agents don't commit: draft the commit message in `commit-message.md` for the developer.
EOF
cat > "$skill/references/tagging.md" <<'EOF'
# Tagging a release

1. Check that the working tree is clean.
2. Bump `version` in `pyproject.toml`.
3. Commit the bump with the message `Release <version>`.
4. Tag that commit `v<version>` with an annotated tag.
EOF
