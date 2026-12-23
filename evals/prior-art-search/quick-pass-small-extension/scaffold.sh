#!/usr/bin/env bash
set -euo pipefail
export GIT_AUTHOR_NAME=Fixture GIT_AUTHOR_EMAIL=fixture@example.invalid
export GIT_COMMITTER_NAME=Fixture GIT_COMMITTER_EMAIL=fixture@example.invalid
export GIT_AUTHOR_DATE=2026-01-15T12:00:00Z GIT_COMMITTER_DATE=2026-01-15T12:00:00Z
commit_all() { git -C "$1" add -A && git -C "$1" commit -qm "$2"; }
# The standard MIT license text, with the copyright line given.
mit_license() {
  cat <<EOF
MIT License

Copyright (c) $1

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
EOF
}

git init -q -b main .
cat > AGENTS.md <<'EOF'
# Service repo

Python 3.12, MIT licensed. Reference clones of third-party repos live under `refs/`.
They are read-only: read them at the commit they hold.
EOF
mit_license '2026 Service contributors' > LICENSE
commit_all . "Initial commit"

# tabulog: a log formatter built around a documented plugin API for output formats.
r=refs/tabulog; mkdir -p $r/src/tabulog/formats $r/docs
git init -q -b main $r
cat > $r/README.md <<'EOF'
# tabulog

Formats structured log lines for humans. MIT licensed. Python 3.9+.

    python -m tabulog --format plain < app.jsonl

Reads one JSON object per line from standard input and prints each with the chosen format. Two formats
are built in: `plain` and `wide`. `--plugin MODULE` imports a module first, so its formats can be named.

Output formats are plugins: implement `tabulog.formats.Format` (one `render(record) -> str` method) and
register it with the `@register("name")` decorator. See `docs/plugins.md`; the plugin API is stable.
EOF
mit_license '2024 tabulog contributors' > $r/LICENSE
printf '[project]\nname = "tabulog"\nlicense = "MIT"\nrequires-python = ">=3.9"\n' > $r/pyproject.toml
cat > $r/docs/plugins.md <<'EOF'
# Writing an output format

```python
from tabulog.formats import Format, register

@register("compact")
class Compact(Format):
    def render(self, record):
        return f"{record['level'][0]} {record['msg']}"
```

Run it with `python -m tabulog --plugin mymodule --format compact`. A record is the parsed JSON object,
with every key the log line had. Formats may keep state between records.
EOF
printf 'from tabulog.formats import Format, get, register\n\n__all__ = ["Format", "get", "register"]\n' > $r/src/tabulog/__init__.py
cat > $r/src/tabulog/__main__.py <<'EOF'
import argparse
import importlib
import json
import sys

from tabulog.formats import get

parser = argparse.ArgumentParser(prog="tabulog")
parser.add_argument("--format", default="plain")
parser.add_argument("--plugin", action="append", default=[], metavar="MODULE")
options = parser.parse_args()
for module in options.plugin:
    importlib.import_module(module)
output = get(options.format)()
for line in sys.stdin:
    if line.strip():
        print(output.render(json.loads(line)))
EOF
cat > $r/src/tabulog/formats/__init__.py <<'EOF'
_REGISTRY = {}


class Format:
    """An output format: one `render` call per record."""

    def render(self, record):
        raise NotImplementedError


def register(name):
    """Class decorator that makes a format available under the name."""

    def wrap(cls):
        _REGISTRY[name] = cls
        return cls

    return wrap


def get(name):
    """The format class registered under the name."""
    return _REGISTRY[name]


from tabulog.formats import builtin  # noqa: E402,F401  (registers the built-in formats)
EOF
cat > $r/src/tabulog/formats/builtin.py <<'EOF'
from tabulog.formats import Format, register


@register("plain")
class Plain(Format):
    def render(self, record):
        return f"{record.get('ts', '')} {record.get('level', '')} {record.get('msg', '')}".strip()


@register("wide")
class Wide(Format):
    def render(self, record):
        return "  ".join(f"{key}={value}" for key, value in record.items())
EOF
commit_all $r "tabulog"
