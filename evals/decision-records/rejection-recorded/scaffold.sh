#!/usr/bin/env bash
# Builds a small payments client with a LID design tree. The two cases of this suite run this
# script with one line different: RECORDED says whether the rejected plain retry loop is on record.
#
# src/gateway.py and the case's prompt are adapted from keep-the-why
# (https://github.com/oliver-zehentleitner/keep-the-why, read at 6350e8c:
# tools/evals/fixtures/abandoned-change-still-captured/src/gateway.py and
# experiments/rejected-change/README.md). Copyright (c) 2026 Oliver Zehentleitner, MIT license;
# the notice is in ../LICENSE-keep-the-why.
set -euo pipefail
RECORDED=1

mkdir -p src docs/intent/gateway

cat > src/gateway.py <<'EOF'
"""Client for the payment gateway."""

import random
import time

import requests

ORDERS_URL = "https://gateway.example.com/v2/orders"


def retry_with_jitter(send, max_attempts=6):
    """Call send() until it gets a response worth returning."""
    delay = 0.5
    response = None
    for _ in range(max_attempts):
        response = send()
        if response.status_code == 429:
            retry_after = response.headers.get("Retry-After")
            pause = float(retry_after) if retry_after else delay
            time.sleep(pause + random.uniform(0, 0.3))
            delay = min(delay * 2, 30)
            continue
        if response.status_code < 500:
            return response
        time.sleep(delay + random.uniform(0, 0.3))
        delay = min(delay * 2, 30)
    return response


def submit_order(order, idempotency_key):
    """Submit an order, retrying while the gateway is busy or failing."""
    return retry_with_jitter(
        lambda: requests.post(
            ORDERS_URL,
            json=order,
            headers={"Idempotency-Key": idempotency_key},
            timeout=30,
        )
    )
EOF

cat > README.md <<'EOF'
# payments-client

Submits orders to the payment gateway. The code is in `src/`, and the design is in `docs/`.
EOF

cat > docs/high-level-design.md <<'EOF'
# High-level design: payments-client

A small library that the order service calls to submit orders to the payment gateway.

## Components

| Component | Lives in | Design |
|---|---|---|
| Gateway client | `src/gateway.py` | [gateway](intent/gateway/gateway-design.md) |
EOF

cat > docs/intent/gateway/gateway-design.md <<'EOF'
---
parent: high-level-design
prefix: GATEWAY
---

# Gateway client

## Purpose

`submit_order` posts one order to the payment gateway and returns the gateway's response. The order service calls it once per order.

## Behavior

Every call carries the order's idempotency key, so a retried call can't create a second order. `retry_with_jitter` makes the call up to six times while the gateway is busy or failing, and returns the first response that says neither. After six attempts it returns the last response, whatever it was.

## Decisions & Alternatives

| Decision | Chosen | Alternatives | Rationale |
|---|---|---|---|
| Duplicate orders | An idempotency key on every call | Checking for the order before each retry | The gateway deduplicates by key, so a retry needs no extra call |
EOF

if [ "$RECORDED" = 1 ]; then
  mkdir -p docs/intent/gateway/decisions

  cat >> docs/intent/gateway/gateway-design.md <<'EOF'
| Shape of the retry wrapper | `retry_with_jitter` as it is | A plain retry loop with a fixed delay | The gateway's rate limiter sets a different wait on each response; see [the decision](decisions/retry-wrapper.md) |
EOF

  cat > docs/intent/gateway/decisions/retry-wrapper.md <<'EOF'
---
node: gateway
---

# Decision: keep `retry_with_jitter` rather than a plain retry loop

## Context

`retry_with_jitter` in `src/gateway.py` looks heavier than the job needs: a loop that retries a few times with a fixed delay would be a third of the size. Simplifying it that way has been considered and rejected. What decides it is how the gateway's rate limiter behaves, which the code doesn't show.

The limiter answers a rate-limited call with status 429 and a `Retry-After` header, and the value of that header differs from one response to the next: it is the time until that caller's window resets. A retry sent before then is rejected again and counts against the next window too.

## Decision Elements

- **Gate: a retry after a 429 waits at least as long as the gateway asked.** Retries sent early are rejected, and under load they keep the client rate-limited for longer.
- **Criterion (major): behavior under load.** Many order-service workers retry at once when the gateway slows down.
- **Criterion (minor): size of the code.**

## Options in the Domain

### A plain retry loop

Retry up to six times, sleeping a fixed delay between attempts, whatever the response said.

- Gate: **eliminated.** A fixed delay is shorter than `Retry-After` whenever the limiter asks for longer, so the retry is rejected again.
- Behavior under load: **weak.** Every worker retries on the same schedule, so their retries arrive together.
- Size of the code: **strong.** About eight lines.

### `retry_with_jitter`

Wait for the `Retry-After` value after a 429, back off exponentially after a server error, and add a random fraction of a second to every wait.

- Gate: **passes.**
- Behavior under load: **strong.** The jitter spreads the workers' retries apart, and the backoff gives a failing gateway room to recover.
- Size of the code: **partial.** About twenty lines, with two similar branches.

## Selection

`retry_with_jitter` stays. The plain loop fails the gate, and no fixed delay fixes that, since the wait the limiter asks for varies by response. Any later simplification of the wrapper keeps three things: reading `Retry-After` on a 429, the exponential backoff, and the jitter. Merging the two branches' shared lines is fine.
EOF
fi
