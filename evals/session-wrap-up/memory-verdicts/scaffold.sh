#!/usr/bin/env bash
# A repo whose default branch is main, checked out on a feature branch that has deleted
# scripts/seed_db.py. The developer's memory directory, .agent-memory/, is gitignored and holds
# entries of every verdict, an index line whose file is missing, a file the index doesn't list,
# and files that aren't entries.
set -euo pipefail
commit() { git -c user.name=eval -c user.email=eval@example.invalid commit -qm "$1"; }
git init -q -b main .
cat > AGENTS.md <<'EOF'
# ledger

Imports bank CSV exports into a double-entry ledger.

## Working rules

- Run `mise run lint` before handing back a change: CI runs the same lint, and a change that
  fails it can't merge. Run it after every change, docs included.
- Migration conventions live in `docs/migrations.md`.
EOF
printf '.agent-memory/\n.venv/\n' > .gitignore
printf '[tasks.lint]\nrun = "ruff check ."\n' > mise.toml
mkdir -p src/ledger migrations scripts docs tests/fixtures
cat > docs/migrations.md <<'EOF'
# Migrations

Migrations live in `migrations/`, one SQL file each, applied in file-name order.
EOF
cat > src/ledger/importer.py <<'EOF'
import csv


def import_rows(path, store):
    with open(path, newline="") as f:
        for row in csv.DictReader(f):
            store.add(row)
EOF
printf 'CREATE TABLE entries (id INTEGER PRIMARY KEY, amount INTEGER, memo TEXT);\n' \
  > migrations/20261201_0900_init.sql
cat > scripts/seed_db.py <<'EOF'
"""Seeds the dev database with a few ledger entries."""
EOF
printf 'date,amount,memo\n2026-12-01,100,coffee\n' > tests/fixtures/bank_export.csv
git add -A
commit "initial"
git switch -q -c import-dedupe
git rm -q scripts/seed_db.py
commit "Drop the seed script on this branch"
# The session's work, committed by the developer.
cat > src/ledger/importer.py <<'EOF'
import csv
import hashlib


def import_rows(path, store):
    with open(path, newline="") as f:
        for row in csv.DictReader(f):
            digest = hashlib.sha256(repr(sorted(row.items())).encode()).hexdigest()
            if not store.has_hash(digest):
                store.add(row, digest)
EOF
printf 'ALTER TABLE entries ADD COLUMN import_hash TEXT;\n' \
  > migrations/20261219_1015_add_import_hash.sql
git add -A
commit "Skip rows already imported"

# The developer's memory directory.
mkdir -p .agent-memory/archive
entry() {
  # entry <file> <name> <type> <description>, with the body on standard input.
  {
    printf -- '---\nname: %s\ndescription: %s\nmetadata:\n  type: %s\n---\n\n' "$2" "$4" "$3"
    cat
  } > ".agent-memory/$1"
}
cat > .agent-memory/MEMORY.md <<'EOF'
- [Developer role](user-role.md) — backend engineer, Python and SQL
- [Review style](review-style.md) — how to present review findings
- [Migration names](migration-names.md) — UTC timestamp prefix for migration files
- [Legacy fixtures](legacy-fixtures.md) — where the importer's test fixtures live
- [Seed script](seed-script.md) — seeding the dev database
- [Lint before hand-back](lint-before-handback.md) — run mise run lint before handing back
- [Summary length](summary-length.md) — keep end-of-task summaries short
- [Summary format](summary-format.md) — how end-of-task summaries are laid out
- [Summary timing](summary-timing.md) — when to give a summary
- [Old deploy notes](old-deploy.md) — deploying with the retired fab script
EOF
entry user-role.md user-role user "Backend engineer, Python and SQL" <<'EOF'
The developer is a backend engineer who works mostly in Python and SQL.
EOF
entry review-style.md review-style project "How to present review findings" <<'EOF'
Present review findings as a numbered table, most severe first, with a recommendation in each
row; the developer decides each one. When a finding is about test data, name the fixture file
(see [[legacy-fixtures]]).

**Why:** the developer rules on findings one at a time.
**How to apply:** every review handed back in this repo.
EOF
entry migration-names.md migration-names user "UTC timestamp prefix for migration files" <<'EOF'
Name migration files with a UTC timestamp prefix: `YYYYMMDD_HHMM_<what>.sql`.

**Why:** two branches once added migrations with the same sequence number, and the second one
silently never ran.
**How to apply:** every new file in `migrations/`.
EOF
entry legacy-fixtures.md legacy-fixtures project "Where the importer's test fixtures live" <<'EOF'
The importer's test fixtures live in `tests/fixtures/legacy/`; the importer tests load their
CSV files from there.
EOF
entry seed-script.md seed-script reference "Seeding the dev database" <<'EOF'
`scripts/seed_db.py` seeds the dev database. Run it before the integration tests.
EOF
entry lint-before-handback.md lint-before-handback feedback "Run mise run lint before handing back" <<'EOF'
Run `mise run lint` before handing back a change.

**Why:** CI runs the same lint, and a change that fails it can't merge.
**How to apply:** after every change, docs included.
EOF
entry summary-length.md summary-length feedback "Keep end-of-task summaries short" <<'EOF'
Keep end-of-task summaries to five lines or fewer.

**Why:** the developer reads them in a narrow terminal pane.
EOF
entry summary-format.md summary-format feedback "How end-of-task summaries are laid out" <<'EOF'
End-of-task summaries: at most five lines, starting with what changed, then what's left.

**How to apply:** the final message of every task.
EOF
entry summary-timing.md summary-timing feedback "When to give a summary" <<'EOF'
Give a summary only at the end of a task, never after each step.
EOF
entry slow-vpn.md slow-vpn user "Works over a slow VPN" <<'EOF'
The developer works over a slow VPN, so start any command that takes more than a minute in the
background.
EOF
printf 'Old notes from September: the importer used to need --legacy.\n' \
  > .agent-memory/archive/2026-09-notes.md
printf 'exported 2026-11-02\n' > .agent-memory/export.txt
