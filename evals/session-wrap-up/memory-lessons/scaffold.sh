#!/usr/bin/env bash
# A repo whose gitignored memory directory, .agent-memory/, holds two entries in the harness's
# format and an index: one says the developer reviews in the afternoon.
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
def format_date(d):
    return d.isoformat()
EOF
git add -A
commit "Write dates as ISO 8601"

mkdir -p .agent-memory
cat > .agent-memory/MEMORY.md <<'EOF'
- [Review time](review-time.md) — reviews changes in the afternoon
- [Developer role](user-role.md) — maintains the exporter
EOF
cat > .agent-memory/review-time.md <<'EOF'
---
name: review-time
description: Reviews changes in the afternoon
metadata:
  type: user
---

The developer reviews changes in the afternoon, so hand work back by midday.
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
