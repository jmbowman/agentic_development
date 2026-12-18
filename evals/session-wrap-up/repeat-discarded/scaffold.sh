#!/usr/bin/env bash
# The earlier report's two AGENTS.md items were applied, and the developer then kept one and
# discarded the other in the diff: AGENTS.md holds only the batch-ID rule.
set -euo pipefail
git init -q -b main .
cat > AGENTS.md <<'EOF'
# paybatch

## Working rules

- Format YAML with two spaces.
EOF
mkdir -p src migrations
cat > src/runner.py <<'EOF'
def run(batch, timeout=60):
    return batch.process(timeout=timeout)
EOF
git add -A
git -c user.name=eval -c user.email=eval@example.invalid commit -qm "initial"
cat >> AGENTS.md <<'EOF'
- Batch workers log their batch ID.
EOF
cat > migrations/20261218_0930_add_batch_status.sql <<'EOF'
ALTER TABLE batches ADD COLUMN status TEXT NOT NULL DEFAULT 'pending';
EOF
git add -A
git -c user.name=eval -c user.email=eval@example.invalid commit -qm "Add a status column to batches"
