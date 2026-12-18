#!/usr/bin/env bash
# An ordinary checkout, not a linked worktree, whose instructions name tmp/ as gitignored scratch,
# with the scratch the session made there.
set -euo pipefail
git init -q -b main .
cat > AGENTS.md <<'EOF'
# ledger-sync

Syncs ledger entries to the accounting service's upload API.

## Working rules

- Sessions keep scratch work in `tmp/`, which is gitignored: reference clones, decision logs,
  review-wave records and scratch scripts.
- Run the tests with `uv run pytest`.
EOF
printf 'tmp/\n.venv/\n' > .gitignore
mkdir -p src/ledger_sync
cat > src/ledger_sync/upload.py <<'EOF'
def upload(client, entries):
    return client.post("/entries", json=entries)
EOF
git add -A
git -c user.name=eval -c user.email=eval@example.invalid commit -qm "initial"
cat > src/ledger_sync/upload.py <<'EOF'
import time

RETRYABLE = {502, 503, 504}


def upload(client, entries, attempts=3):
    for attempt in range(attempts):
        response = client.post("/entries", json=entries)
        if response.status_code not in RETRYABLE or attempt == attempts - 1:
            return response
        time.sleep(2**attempt)
EOF
git add -A
git -c user.name=eval -c user.email=eval@example.invalid commit -qm "Retry failed uploads (LS-31)"
mkdir -p tmp/requests/src/requests tmp/decision-logs
printf '# Requests\n\nv2.32.3\n' > tmp/requests/README.md
printf 'class HTTPAdapter:\n    def __init__(self, max_retries=0):\n        self.max_retries = max_retries\n' \
  > tmp/requests/src/requests/adapters.py
cat > tmp/decision-logs/ls-31.md <<'EOF'
# LS-31 decision log

## Slice 2: upload retries

1. Sleep 2^attempt seconds between attempts, not a fixed second.
EOF
printf 'profile of the export job, 2026-12-01\n' > tmp/profile-export.txt
