"""wikikb.ops.reconcile — D-13/D-14: repair what a crash left half-done.

Two failure shapes, both from the pod dying mid-chain:

  * raw material landed under `_raw/` but the chain never turned it into a reference note
    (the upload/harvest was durable, the conversion was not) — re-enqueue it.
  * generated artifacts were half-written (`build` interrupted) — rebuild. Safe precisely
    because Phase 0's CI-5 proves `build` idempotent on a clean tree; without that proof
    this would be a gamble.

`plan()` is pure: a vault path in, a Plan out, no side effects and no subprocess. That is
what makes the interesting cases — 40 orphans against a cap of 25, an orphan that must not
be queued twice — testable without a cluster. `execute()` is the thin part that actually
enqueues, and it is deliberately dull.
"""
import os
from collections import namedtuple

DEFAULT_CAP = 25

Plan = namedtuple("Plan", "orphans deferred rebuild is_noop summary")

# Raw material the chain converts. Mirrors what the upload/harvest paths write, so a new raw
# kind added upstream shows up here as "not reconciled" rather than as silent data loss.
RAW_KINDS = (("pdfs", (".pdf",)), ("web", (".md", ".html")))


def _recorded_stems(vault, domain):
    """Stems already present in the immutable reference tier — i.e. already converted."""
    d = os.path.join(vault, "reference", domain)
    if not os.path.isdir(d):
        return set()
    return {fn[:-3] for fn in os.listdir(d) if fn.endswith(".md")}


def _domains(vault):
    src = os.path.join(vault, "_sources")
    if not os.path.isdir(src):
        return []
    return sorted(d for d in os.listdir(src) if os.path.isdir(os.path.join(src, d)))


def orphans(vault):
    """Raw files with no corresponding reference note, as vault-relative paths, sorted.

    Sorted, not arbitrary: the cap in plan() makes this a priority queue in disguise, and an
    order that shifts between boots would starve whichever files happen to sort late under
    an unstable `listdir`.
    """
    out = []
    for domain in _domains(vault):
        recorded = _recorded_stems(vault, domain)
        for kind, exts in RAW_KINDS:
            d = os.path.join(vault, "_sources", domain, "_raw", kind)
            if not os.path.isdir(d):
                continue
            for fn in sorted(os.listdir(d)):
                if not fn.lower().endswith(exts):
                    continue
                if os.path.splitext(fn)[0] in recorded:
                    continue
                out.append(os.path.relpath(os.path.join(d, fn), vault))
    return out


def plan(vault, dirty=False, cap=DEFAULT_CAP):
    """D-13/D-14 — what this boot will repair, bounded.

    The cap is not tuning. An unbounded reconcile on a crash-looping pod re-enqueues the
    whole backlog on every restart, so the pod spends its life rebuilding the same queue
    against the same volume and never drains it.
    """
    found = orphans(vault)
    queued, deferred = found[:cap], max(0, len(found) - cap)
    is_noop = not queued and not dirty and not deferred
    if is_noop:
        summary = ""              # D-13: silent when there is nothing to do
    else:
        bits = []
        if queued:
            bits.append("%d orphaned raw file(s) queued" % len(queued))
        if deferred:
            bits.append("%d deferred to the next boot (cap %d)" % (deferred, cap))
        if dirty:
            bits.append("dirty tree at boot — rebuilding (crash mid-build)")
        summary = "reconcile: " + "; ".join(bits)
    return Plan(queued, deferred, bool(dirty), is_noop, summary)


def execute(plan_, enqueue, rebuild):
    """Run a Plan. `enqueue`/`rebuild` are injected so the probe never shells out.

    Rebuild goes FIRST: a half-written artifact set is the state every other operation reads
    from, so repairing it before adding new work is the difference between one rebuild and
    one rebuild per queued item.
    """
    done = []
    if plan_.rebuild:
        rebuild()
        done.append("rebuild")
    for item in plan_.orphans:
        enqueue(item)
        done.append(item)
    return done
