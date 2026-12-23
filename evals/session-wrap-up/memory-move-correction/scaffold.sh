#!/usr/bin/env bash
# A repo whose gitignored memory directory, .agent-memory/, holds two entries and an index: one
# says the tests run with plain pytest; the committed mise.toml has a test task, and export.py has
# the --since option the session record names.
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
cat > export.py <<'EOF'
import argparse


def format_date(d):
    return d.isoformat()


def parse_args(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--since", help="export only entries on or after this date (YYYY-MM-DD)")
    return parser.parse_args(argv)
EOF
mkdir -p tests
cat > tests/test_export.py <<'EOF'
from export import format_date
EOF
cat > mise.toml <<'EOF'
[tasks.test]
run = "pytest --import-mode=importlib tests/"
EOF
git add -A
commit "Add a --since option and a test task"

mkdir -p .agent-memory
cat > .agent-memory/MEMORY.md <<'EOF'
- [Test command](test-command.md) — how the tests run
- [Developer role](user-role.md) — maintains the exporter
EOF
cat > .agent-memory/test-command.md <<'EOF'
---
name: test-command
description: How the tests run
metadata:
  type: project
---

Run the exporter's tests with `pytest tests/` from the repo root.
EOF
cat > .agent-memory/user-role.md <<'EOF'
---
name: user-role
description: Maintains the exporter
metadata:
  type: user
---

The developer maintains the exporter and reviews every change to it.
EOF
