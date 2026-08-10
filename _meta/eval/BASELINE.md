# Eval baseline — the L2 ratchet's reference point

Parsed, not read by eye: `wikikb.ci.parse_baseline` reads the four fields below.
Contract: `_meta/specs/SPEC-ci.md` CI-12 / CI-13 / CI-14.

- score: UNSET — first L1 run establishes it
- date: —
- model: —
- goldens: —

## Why UNSET rather than a number

No acceptance-grade score is recoverable from this repo. The one recorded answer set,
`answers300-partial-legacy.jsonl`, is a **137/300 partial cohort** — `grade300.py` exits 2
on it by design ("a cohort with holes is never an acceptance result"), and `selftest.py`
asserts that exit. Seeding the ratchet from it would bake a number the eval harness itself
refuses to accept into the gate that guards every future run.

UNSET is the honest bootstrap state, and CI-14 makes it explicit: any score sets the
baseline, none fails it. It is deliberately distinguishable from `score: 0` — zero would
mean "measured, and everything failed".

## How the score is derived

`grade300.py` prints no headline number; it prints one `PASS a/b` per case type.
`wikikb.ci.parse_report` pools those into a single percentage — case-weighted, so a type
with three cases cannot swing the result the way averaging per-type percentages would.

## Updating this file

The first L1 run with credentials fills all four fields. After that, lowering `score:`
is the ratchet's failure case: it takes an `eval(...)` commit carrying `Signed-off-by:`
in the same PR (CI-13, the same ratification act CI-9 requires for re-recording a
golden). `goldens:` is the commit hash of the last signed-off `eval` commit touching
`_meta/eval/*.out` — it records which recorded outputs the score was measured against,
so a score and the goldens it came from cannot drift apart silently.
