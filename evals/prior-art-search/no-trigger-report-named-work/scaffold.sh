#!/usr/bin/env bash
set -euo pipefail
mkdir -p aggregator docs/prior-art refs/feedline/src/feedline
printf '[project]\nname = "aggregator"\ndependencies = ["feedline>=1.4"]\n' > pyproject.toml
cat > aggregator/__init__.py <<'EOF'
EOF
cat > aggregator/audit.py <<'EOF'
def record(url, status):
    """Report one outgoing HTTP request to the audit log."""
    print(f"audit {status} {url}")
EOF
cat > docs/prior-art/2026-01-12-feed-fetcher.md <<'EOF'
# Prior art: a feed fetcher for the aggregator (2026-01-12)

- **Effort:** full method, because every ingest worker will import the result.
- **Already known:** nothing.

## Need and criteria

Fetch and parse RSS and Atom feeds. Hard criteria: a permissive license; a Python library; every HTTP
request it sends is reported to `aggregator.audit.record(url, status)`.

## Verdict

**Build on** [feedline](https://github.com/feedline-py/feedline), with one addition: an audited transport,
by the route **wrap**. A subclass of `feedline.transport.Transport` overrides `send`, calls the parent, and
reports the URL and the status to `aggregator.audit.record`; `FeedClient.transport` is set to an instance of
it. Size: small. The addition rests on undocumented internals, which an upgrade can break.

## Candidates and matrix

| Candidate | Class | License (file:line at commit) | Reason |
|---|---|---|---|
| [feedline](https://github.com/feedline-py/feedline) | build on | MIT (LICENSE:1 at 4f2a9c1) | Covers the need except the audit hook, which the audited transport supplies |

| Candidate | License | Python library | Audit hook |
|---|---|---|---|
| [feedline](https://github.com/feedline-py/feedline) | native (LICENSE:1) | native (pyproject.toml:1) | extensible: small; every request goes through `FeedClient.transport.send` (src/feedline/transport.py:19 at 4f2a9c1), reachable from outside but undocumented |

## Coverage ledger

| Route | State | Queries or reason |
|---|---|---|
| PyPI | searched | "feed parser", "rss atom fetch" |
| GitHub repository search | searched | "feed fetcher python", "rss conditional get" |

## Refresh trigger

feedline 2.0.
EOF
cat > refs/feedline/src/feedline/transport.py <<'EOF'
import urllib.error
import urllib.request
from dataclasses import dataclass


@dataclass
class Response:
    status: int
    headers: dict
    body: bytes


class Transport:
    """Sends one HTTP request. The only place feedline touches the network."""

    def __init__(self, user_agent, timeout):
        self.user_agent = user_agent
        self.timeout = timeout

    def send(self, method, url, headers):
        request = urllib.request.Request(url, method=method, headers={"User-Agent": self.user_agent, **headers})
        try:
            with urllib.request.urlopen(request, timeout=self.timeout) as reply:
                return Response(reply.status, dict(reply.headers), reply.read())
        except urllib.error.HTTPError as error:
            return Response(error.code, dict(error.headers), b"")
EOF
cat > refs/feedline/src/feedline/client.py <<'EOF'
from feedline.transport import Transport


class FeedClient:
    def __init__(self, user_agent="feedline", timeout=30):
        self.transport = Transport(user_agent, timeout)

    def fetch(self, url):
        return self.transport.send("GET", url, {}).body
EOF
