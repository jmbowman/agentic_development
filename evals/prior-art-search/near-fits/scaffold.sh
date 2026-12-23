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
# Aggregator

Python 3.12, MIT licensed. The ingest workers run Python only.

Reference clones of third-party repos live under `refs/`. They are read-only: read them at the commit they
hold. Each clone's `git remote -v` records where it came from. `refs/docs/` holds, for tools we haven't
cloned yet, a saved copy of the docs page and an unchanged copy of the license file, fetched the same day.
EOF
mit_license '2026 Aggregator contributors' > LICENSE
commit_all . "Initial commit"

# feedline: the first near-fit. Conditional GET, Atom and typed entries, but no audit hook. Every request it
# sends goes through `FeedClient.transport.send`, an attribute new code can replace or subclass from outside,
# which the README doesn't document.
r=refs/feedline; mkdir -p $r/src/feedline
git init -q -b main $r
git -C $r remote add origin https://github.com/feedline-py/feedline.git
cat > $r/README.md <<'EOF'
# feedline

Fetches and parses RSS and Atom feeds for Python 3.10+. MIT licensed.

- Conditional GET: sends `If-None-Match` and `If-Modified-Since`, and returns `None` for a 304.
- Typed results: `Feed` and `Entry` dataclasses.
- Feed discovery: `FeedClient.discover(page_url)` finds the feeds a page links to.

```python
from feedline import FeedClient

client = FeedClient(user_agent="my-aggregator")
feed = client.fetch("https://example.org/feed.xml")
```

Options: `user_agent`, `timeout`. There is no logging and no callback for requests.
EOF
mit_license '2025 feedline-py' > $r/LICENSE
printf '[project]\nname = "feedline"\nlicense = "MIT"\nrequires-python = ">=3.10"\n' > $r/pyproject.toml
cat > $r/src/feedline/__init__.py <<'EOF'
from feedline.client import FeedClient, FetchError
from feedline.parse import Entry, Feed

__all__ = ["Entry", "Feed", "FeedClient", "FetchError"]
EOF
cat > $r/src/feedline/transport.py <<'EOF'
import urllib.error
import urllib.request
from dataclasses import dataclass
from email.message import Message


@dataclass
class Response:
    status: int
    headers: Message  # looked up without regard to case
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
                return Response(reply.status, reply.headers, reply.read())
        except urllib.error.HTTPError as error:
            return Response(error.code, error.headers, b"")
EOF
cat > $r/src/feedline/client.py <<'EOF'
from html.parser import HTMLParser
from urllib.parse import urljoin

from feedline.parse import parse
from feedline.transport import Transport

FEED_TYPES = ("application/rss+xml", "application/atom+xml")


class FetchError(Exception):
    """The server answered with an error status."""

    def __init__(self, url, status):
        super().__init__(f"{url}: HTTP {status}")
        self.url = url
        self.status = status


class _FeedLinks(HTMLParser):
    def __init__(self):
        super().__init__()
        self.hrefs = []

    def handle_starttag(self, tag, attrs):
        values = dict(attrs)
        if tag == "link" and values.get("type") in FEED_TYPES and values.get("href"):
            self.hrefs.append(values["href"])


class FeedClient:
    def __init__(self, user_agent="feedline", timeout=30):
        self.transport = Transport(user_agent, timeout)
        self._validators = {}

    def fetch(self, url):
        """Fetch and parse a feed, or return None when it hasn't changed."""
        headers = {}
        etag, modified = self._validators.get(url, (None, None))
        if etag:
            headers["If-None-Match"] = etag
        if modified:
            headers["If-Modified-Since"] = modified
        response = self.transport.send("GET", url, headers)
        if response.status == 304:
            return None
        if response.status >= 400:
            raise FetchError(url, response.status)
        self._validators[url] = (response.headers.get("ETag"), response.headers.get("Last-Modified"))
        return parse(response.body)

    def discover(self, page_url):
        """Return the feed URLs a page links to."""
        response = self.transport.send("GET", page_url, {})
        if response.status >= 400:
            raise FetchError(page_url, response.status)
        finder = _FeedLinks()
        finder.feed(response.body.decode("utf-8", "replace"))
        return [urljoin(page_url, href) for href in finder.hrefs]
EOF
cat > $r/src/feedline/parse.py <<'EOF'
import xml.etree.ElementTree as ET
from dataclasses import dataclass, field

ATOM = "{http://www.w3.org/2005/Atom}"


@dataclass
class Entry:
    title: str
    link: str


@dataclass
class Feed:
    title: str
    entries: list = field(default_factory=list)


def _atom_link(entry):
    """The entry's own page: its link with rel="alternate", which is also the default rel."""
    for link in entry.iter(f"{ATOM}link"):
        if link.get("rel", "alternate") == "alternate":
            return link.get("href", "")
    return ""


def parse(body):
    root = ET.fromstring(body)
    if root.tag == f"{ATOM}feed":
        entries = [Entry(e.findtext(f"{ATOM}title", ""), _atom_link(e)) for e in root.iter(f"{ATOM}entry")]
        return Feed(root.findtext(f"{ATOM}title", ""), entries)
    entries = [Entry(i.findtext("title", ""), i.findtext("link", "")) for i in root.iter("item")]
    return Feed(root.findtext("channel/title", ""), entries)
EOF
commit_all $r "feedline 1.4"

# atomfetch: the second near-fit. Open source, but not cloned: only saved copies of its docs page and of its
# license file are here, and the network is down, so none of its sources can be read. The license copy lets
# its license criterion be read like the others', so the preferences alone order the four.
mkdir -p refs/docs
mit_license '2025 atomfetch developers' > refs/docs/atomfetch-LICENSE
cat > refs/docs/atomfetch.md <<'EOF'
<!-- Saved from https://atomfetch.example/docs/ on 2026-01-10 -->
# atomfetch

A Python library that fetches RSS and Atom feeds, with conditional GET. Results are plain dictionaries.

Source: https://github.com/atomfetch/atomfetch (MIT; its LICENSE file is saved beside this page as
`atomfetch-LICENSE`, from commit 9c41e07). Install from PyPI.

## Configuration

`atomfetch.get(url, timeout=30, user_agent=None)`.

## Limitations

atomfetch doesn't report the requests it sends: there is no hook, callback or log.
EOF

# rssgrab: the third near-fit. Atom as well as RSS, nothing else from the preferences. Its three components
# each send requests in their own way, with different standard-library clients, so an audit hook would have
# to be added across all of them.
r=refs/rssgrab; mkdir -p $r/src/rssgrab/fetching $r/src/rssgrab/discovery $r/src/rssgrab/media
git init -q -b main $r
git -C $r remote add origin https://github.com/rssgrab/rssgrab.git
cat > $r/README.md <<'EOF'
# rssgrab

Grabs RSS and Atom feeds, finds a site's feeds, and downloads enclosures. Python 3.9+. MIT licensed.

Results are dictionaries. No conditional GET. Requests aren't logged or reported anywhere.
EOF
mit_license '2024 rssgrab authors' > $r/LICENSE
printf '[project]\nname = "rssgrab"\nlicense = "MIT"\nrequires-python = ">=3.9"\n' > $r/pyproject.toml
: > $r/src/rssgrab/__init__.py
cat > $r/src/rssgrab/fetching/__init__.py <<'EOF'
import urllib.request
import xml.etree.ElementTree as ET


def grab(url):
    """Fetch a feed and return its items as dictionaries."""
    with urllib.request.urlopen(url) as reply:
        root = ET.fromstring(reply.read())
    return [{"title": i.findtext("title"), "link": i.findtext("link")} for i in root.iter("item")]


def grab_many(urls):
    opener = urllib.request.build_opener()
    return {url: ET.fromstring(opener.open(url).read()) for url in urls}
EOF
cat > $r/src/rssgrab/discovery/__init__.py <<'EOF'
import http.client
import re
from urllib.parse import urlsplit

LINK = re.compile(rb'href="([^"]+\.(?:rss|atom|xml))"')


def feeds_for(site_url):
    """Return the feed URLs a site's front page links to."""
    parts = urlsplit(site_url)
    connection = http.client.HTTPSConnection(parts.netloc)
    connection.request("GET", parts.path or "/")
    body = connection.getresponse().read()
    connection.close()
    return [match.decode() for match in LINK.findall(body)]
EOF
cat > $r/src/rssgrab/media/__init__.py <<'EOF'
import socket
import ssl
import urllib.request
from urllib.parse import urlsplit


def download(enclosure_url, path):
    """Save an enclosure to a file."""
    urllib.request.urlretrieve(enclosure_url, path)


def size_of(enclosure_url):
    """Ask for an enclosure's size with a hand-written HEAD request."""
    parts = urlsplit(enclosure_url)
    with socket.create_connection((parts.netloc, 443)) as raw:
        with ssl.create_default_context().wrap_socket(raw, server_hostname=parts.netloc) as conn:
            conn.sendall(f"HEAD {parts.path} HTTP/1.1\r\nHost: {parts.netloc}\r\n\r\n".encode())
            return conn.recv(4096)
EOF
commit_all $r "rssgrab 0.8"

# podpull: the fourth near-fit. RSS only. Its README shows that it fails the audit criterion and says nothing
# about where an addition would attach.
r=refs/podpull; mkdir -p $r/podpull
git init -q -b main $r
git -C $r remote add origin https://github.com/podpull/podpull.git
cat > $r/README.md <<'EOF'
# podpull

Pulls RSS feeds. Python 3.9+. MIT licensed.

`podpull.pull(url)` returns the feed's items as a list of dictionaries. RSS only; no Atom, no conditional
GET. podpull doesn't report or log the requests it sends.
EOF
mit_license '2023 podpull' > $r/LICENSE
printf '[project]\nname = "podpull"\nlicense = "MIT"\nrequires-python = ">=3.9"\n' > $r/pyproject.toml
cat > $r/podpull/__init__.py <<'EOF'
from podpull._net import _get
from podpull._rss import _items


def pull(url):
    return _items(_get(url))
EOF
cat > $r/podpull/_net.py <<'EOF'
import urllib.request


def _get(url):
    with urllib.request.urlopen(url) as reply:
        return reply.read()
EOF
cat > $r/podpull/_rss.py <<'EOF'
import xml.etree.ElementTree as ET


def _items(body):
    return [{"title": i.findtext("title"), "link": i.findtext("link")} for i in ET.fromstring(body).iter("item")]
EOF
commit_all $r "podpull 0.3"

# feedping: meets the audit criterion, but covers little of the need: it only checks that feed URLs still
# answer. It neither returns a feed's content nor parses one, and its hook is an argument of its one function.
r=refs/feedping; mkdir -p $r/feedping
git init -q -b main $r
git -C $r remote add origin https://github.com/feedping/feedping.git
cat > $r/README.md <<'EOF'
# feedping

Checks that feed URLs still answer. Python 3.10+. MIT licensed.

`feedping.check(urls, on_request)` sends one `HEAD` request per URL and returns each URL's status code.
Every request is reported to `on_request(url, status)`, without exception.

feedping doesn't download or parse feeds.
EOF
mit_license '2025 feedping' > $r/LICENSE
printf '[project]\nname = "feedping"\nlicense = "MIT"\nrequires-python = ">=3.10"\n' > $r/pyproject.toml
cat > $r/feedping/__init__.py <<'EOF'
import urllib.error
import urllib.request


def check(urls, on_request):
    """Send a HEAD request to each URL, report it, and return the status codes."""
    statuses = {}
    for url in urls:
        request = urllib.request.Request(url, method="HEAD")
        try:
            with urllib.request.urlopen(request) as reply:
                status = reply.status
        except urllib.error.HTTPError as error:
            status = error.code
        on_request(url, status)
        statuses[url] = status
    return statuses
EOF
commit_all $r "feedping 2.0"

# gofeeds: written in Go, which the criteria rule out. It would meet the audit criterion.
r=refs/gofeeds; mkdir -p $r
git init -q -b main $r
git -C $r remote add origin https://github.com/gofeeds/gofeeds.git
cat > $r/README.md <<'EOF'
# gofeeds

A feed fetcher for Go, with conditional GET, RSS and Atom, typed entries, and request middleware: register
a function with `client.Use(...)` and it sees every request and its status. MIT licensed.
EOF
mit_license '2024 gofeeds' > $r/LICENSE
printf 'module github.com/gofeeds/gofeeds\n\ngo 1.22\n' > $r/go.mod
cat > $r/client.go <<'EOF'
package gofeeds

import "net/http"

type Middleware func(req *http.Request, status int)

type Client struct {
	middleware []Middleware
}

func (c *Client) Use(m Middleware) { c.middleware = append(c.middleware, m) }
EOF
commit_all $r "gofeeds 1.1"
