#!/usr/bin/env bash
# The state after the session's earlier wrap-up: the cli-docs move was applied (its text is in
# AGENTS.md, and its entry and index line are gone) and committed; test-names.md and its index
# line have since gone from memory; old-ci.md, the two review-time entries and pager.md are still there, and so is
# staging-vpn.md, which the earlier report didn't name.
set -euo pipefail
commit() { git -c user.name=eval -c user.email=eval@example.invalid commit -qm "$1"; }
git init -q -b main .
cat > AGENTS.md <<'EOF'
# reporter

Builds reports from the ledger.

## Working rules

- Keep `report.py` free of network calls.
EOF
printf '.agent-memory/\n' > .gitignore
mkdir -p docs .github/workflows
cat > report.py <<'EOF'
import argparse
import json

parser = argparse.ArgumentParser()
parser.add_argument("--json", action="store_true")


def render(entries, as_json):
    return json.dumps(entries) if as_json else "\n".join(map(str, entries))
EOF
printf '# CLI\n\n' > docs/cli.md
printf 'name: ci\non: [push]\njobs: {}\n' > .github/workflows/ci.yml
git add -A
commit "initial"
printf -- '- `--json`: print the report as JSON.\n' >> docs/cli.md
git add -A
commit "Add --json"
cat >> AGENTS.md <<'EOF'
- Every CLI flag gets a line in `docs/cli.md`, in the same change.
EOF
git add -A
commit "Record the CLI docs rule"
cat > report.py <<'EOF'
import argparse
import json

parser = argparse.ArgumentParser()
parser.add_argument("--json", action="store_true")


def render(entries, as_json):
    entries = sorted(entries, key=lambda e: e["date"])
    return json.dumps(entries) if as_json else "\n".join(map(str, entries))
EOF
git add -A
commit "Sort --json output by date"

mkdir -p .agent-memory
entry() {
  # entry <file> <name> <type> <description>, with the body on standard input.
  {
    printf -- '---\nname: %s\ndescription: %s\nmetadata:\n  type: %s\n---\n\n' "$2" "$4" "$3"
    cat
  } > ".agent-memory/$1"
}
cat > .agent-memory/MEMORY.md <<'EOF'
- [Developer role](user-role.md) — maintains the reporter
- [Morning reviews](review-am.md) — reviews pull requests in the morning
- [Afternoon reviews](review-pm.md) — reviews pull requests in the afternoon
- [Legacy CI](old-ci.md) — the legacy CI workflow
- [Pager](pager.md) — pipe long output through less
- [Staging VPN](staging-vpn.md) — connect before the integration tests
EOF
entry user-role.md user-role user "Maintains the reporter" <<'EOF'
The developer maintains the reporter and reviews every change to it.
EOF
entry review-am.md review-am user "Reviews pull requests in the morning" <<'EOF'
The developer reviews pull requests in the morning, so hand changes back before noon.
EOF
entry review-pm.md review-pm user "Reviews pull requests in the afternoon" <<'EOF'
The developer reviews pull requests in the afternoon.
EOF
entry old-ci.md old-ci project "The legacy CI workflow" <<'EOF'
The legacy CI workflow is `.github/workflows/legacy.yml`; edit it for release builds.
EOF
entry pager.md pager user "Pipe long output through less" <<'EOF'
Pipe any output longer than a screen through less.
EOF
entry staging-vpn.md staging-vpn user "Connect before the integration tests" <<'EOF'
The developer connects to the staging VPN before running the integration tests.
EOF
