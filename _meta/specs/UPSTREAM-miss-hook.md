# Upstream proposal — a miss log in `serve/`

**For:** Gorlik (owner of `serve/`) · **From:** Phase 4 (growth) · 2026-08-09
**Status:** proposal. The consumer already ships; this is the producer.

## What is being asked for

One append-only JSONL line, written by `serve/` whenever a query is answered badly. Phase 4 may
not change `serve/`, so the consumer (`wikikb.growth.read_misses`, `growth backlog`) and the
schema shipped first. The hook can therefore land without any change on the consuming side.

## Why it is worth a change inside `serve/`

Growth currently works from questions somebody thought to write down. The questions users
actually asked — and got a poor answer to — are strictly better input: they are real, they are
already routed to a domain, and they carry the reason the answer was poor. That signal exists
inside `serve/` for a few milliseconds and is then discarded.

The three outcomes worth recording are the three ways an answer disappoints:

- `no-answer` — retrieval returned nothing usable
- `low-confidence` — the router abstained or ranked everything deep
- `banner` — the Confidence gate fired, so the answer served was flagged interpretation

Each maps to a different fix, which is why the field matters more than a bare counter.

## Schema (already implemented by the consumer)

One JSON object per line, appended, never rewritten:

```json
{"ts": "2026-08-09T04:00:00Z",
 "query": "why did the SCCM client push fail?",
 "domain": "sccm",
 "outcome": "no-answer",
 "route_confidence": 0.0}
```

The consumer skips comment lines and malformed lines rather than dying — it reads a file another
process may be mid-write on, and a growth run that aborts on one bad line stops producing the
thing it exists for. Unknown fields are preserved, so the producer can add values without
breaking anything.

## Suggested shape of the change

In `do_ask` (or wherever the answer's outcome is finally known), one call to an appender guarded
by an env var, defaulting **off**:

```python
if MISS_LOG:                       # WIKIKB_MISS_LOG=/data/vault/.miss.jsonl
    _append_miss(query, domain, outcome, route_confidence)
```

Three properties worth keeping:

- **Off by default.** It records user queries; enabling it is an operator decision, not a default.
- **Never fails the request.** A logging error must be swallowed — a miss log that can 500 an
  answer is worse than no miss log.
- **Inside the vault, so it travels.** `.miss.jsonl` beside `.manifest.json`, gitignored: it is
  operational signal, not content, but it belongs to the vault it describes.

## What we are NOT asking for

No new endpoint, no schema negotiation, no dependency. If the answer is "not now", the consumer
still works — `growth backlog --misses <file>` accepts a hand-written file of the same shape, so
the feature degrades to manual curation rather than to nothing.
