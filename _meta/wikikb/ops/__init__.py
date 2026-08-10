"""wikikb.ops — the deploy/persistence layer, wrapping the existing chain from OUTSIDE.

Nothing here reaches into serve/, scrape/, corpus/ or build/. The entrypoint starts the
existing `wikikb serve`; reconcile re-enqueues through the existing HTTP ingest surface;
gitsync drives git. That constraint is what keeps the deployment story from becoming a
second, divergent implementation of the toolchain — and it is why Phase 2 needed zero
diffs inside those packages.

Contract: _meta/specs/SPEC-deploy.md. Probed by _meta/tests/ops_probe.py.
"""
