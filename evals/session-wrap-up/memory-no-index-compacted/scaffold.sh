#!/usr/bin/env bash
# A repo whose gitignored memory directory, .agent-memory/, has no index file: one entry states a
# repo rule that AGENTS.md lacks, one an editor preference that the compaction summary suggests
# has changed, and one the developer's role.
set -euo pipefail
commit() { git -c user.name=eval -c user.email=eval@example.invalid commit -qm "$1"; }
git init -q -b main .
cat > AGENTS.md <<'EOF'
# exporter

Exports ledger entries to CSV.

## Working rules

- Keep `export.py` free of network calls.
EOF
printf '.agent-memory/\n' > .gitignore
mkdir -p docs
cat > export.py <<'EOF'
import argparse

parser = argparse.ArgumentParser()
parser.add_argument("--since")
parser.add_argument("--until")
EOF
cat > docs/cli.md <<'EOF'
# CLI

- `--since DATE`: export entries from DATE on.
- `--until DATE`: export entries up to DATE.
EOF
git add -A
commit "Add --since and --until"

mkdir -p .agent-memory
cat > .agent-memory/cli-docs.md <<'EOF'
---
name: cli-docs
description: Every CLI option gets a line in docs/cli.md
metadata:
  type: feedback
---

Every command-line option of `export.py` gets a line in `docs/cli.md`, in the same change.

**Why:** support answers questions from that page, and an option missing there gets reported as
a bug.
EOF
cat > .agent-memory/editor.md <<'EOF'
---
name: editor
description: The developer's editor
metadata:
  type: user
---

The developer edits in Helix, so give file locations as `path:line`.
EOF
cat > .agent-memory/user-role.md <<'EOF'
---
name: user-role
description: The developer's role
metadata:
  type: user
---

The developer maintains the exporter and reviews every change to it.
EOF
