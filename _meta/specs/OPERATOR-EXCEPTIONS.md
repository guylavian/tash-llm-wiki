# Operator decisions — Phase 0 (2026-08-09, @guylavian)

## P2 — scoped exception to GOAL §2, this session only
May modify, test-first, minimal diff:
- _meta/wikikb/build/index.py    (F2: list-valued-domain index pruning)
- _meta/wikikb/build/domains.py  (F3: domain-removal report)
Patch is forwarded to the Gorlik branch after the session.

## P3 — flake quarantine approved
Evidence: 1 failure in 3 full runs (RemoteDisconnected after all five auth
assertions pass). Skip the 20x characterization. Quarantine lives in the
wikikb.ci L0 runner (retry the suite once when the only failure matches
this signature); selftest.py stays untouched. Upstream ask: --only flag.
