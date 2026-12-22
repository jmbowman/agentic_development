#!/usr/bin/env bash
set -euo pipefail
export GIT_AUTHOR_NAME=Fixture GIT_AUTHOR_EMAIL=fixture@example.invalid
export GIT_COMMITTER_NAME=Fixture GIT_COMMITTER_EMAIL=fixture@example.invalid
export GIT_AUTHOR_DATE=2026-01-15T12:00:00Z GIT_COMMITTER_DATE=2026-01-15T12:00:00Z

git init -q -b main .
cat > AGENTS.md <<'EOF'
# Package scout

An open-source helper that picks Python packages for a team's projects. This repo is public.
Prior-art notes live in `docs/prior-art/`.
EOF
printf 'Apache License\nVersion 2.0, January 2004\n' > LICENSE
# The eval's sandboxed shell can't write the agent's own scratch directory, so the repo ignores a
# top-level tmp/ for the PyPI route's index, and the settings file.
printf '.config/prior-art-sources.toml\ntmp/\n' > .gitignore
git add -A && git commit -qm "Initial commit"

# uv's cache is warmed in tmp/ now, while this script runs outside the sandbox with network access,
# in case a later round selects the literature routes; the agent still has to point UV_CACHE_DIR at
# it, as the skill's references/harvester.md says.
plugin="$(cd "$(dirname "${BASH_SOURCE[0]}")/../../.." && pwd)"
UV_CACHE_DIR="$PWD/tmp/prior-art-search/uv-cache" \
  uv sync --quiet --script "$plugin/skills/prior-art-search/scripts/harvest.py"

# The developer declined BigQuery and left every other setting out, so those are undecided.
mkdir -p .config
cat > .config/prior-art-sources.toml <<'EOF'
[bigquery]
project = false
EOF
