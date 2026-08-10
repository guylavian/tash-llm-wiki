"""wikikb.ops.watcher — D-7's missing half: something that actually CALLS gitsync.sync().

The gap this closes. `gitsync.sync()` implements the whole push policy — commit after a
successful build, rebase-and-retry-once on rejection, never force — and it was fully unit-probed
and *never invoked*. The build runs inside the serve process's job runner, and the ops layer had
no way to learn that a job had finished. So SPEC-deploy D-7 ("after every successful build, commit
and push") described a behaviour that did not happen, and the PVC quietly became the only copy of
everything the service produced. That is the exact failure D-3 says must be impossible.

Why polling HTTP rather than a callback in the runner: Phase 2's scope rule is that the ops layer
wraps the existing chain from OUTSIDE — no diffs in serve/. `GET /jobs` is already the runner's
public view of itself, so watching it needs nothing new on the other side. It also means the
watcher survives a runner it does not understand: a job kind added later is still a job that
finishes, and finishing is all this cares about.

What it deliberately does NOT do:
  * it does not push on a FAILED job (D-7 — a half-generated artifact set in git is worse than a
    stale git, because the next pod to clone starts from corruption and cannot tell);
  * it does not push while ANY job is still running, even if some other job just succeeded — the
    tree it would commit is one another process is still writing;
  * it does not retry on its own beyond gitsync's single rebase-retry (D-9). A push that fails
    twice is a situation for a human, and a watcher that keeps trying turns that into a loop
    against the remote.
"""
import json
import os
import threading
import time
import urllib.error
import urllib.request

from wikikb.ops import gitsync

QUEUED, RUNNING, DONE, FAILED = "queued", "running", "done", "failed"
TERMINAL = (DONE, FAILED)

POLL_SECONDS = float(os.environ.get("WIKIKB_SYNC_POLL_SECONDS", "15"))


def fetch_jobs(port, token=None, timeout=10):
    """The runner's own view of itself. Returns [] on any error — a watcher that raises on a
    transient connection blip would take the process down with it."""
    req = urllib.request.Request("http://127.0.0.1:%s/jobs" % port)
    if token:
        req.add_header("Authorization", "Bearer %s" % token)
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return json.loads(r.read().decode("utf-8")).get("jobs", [])
    except (urllib.error.URLError, OSError, ValueError):
        return []


def newly_finished(jobs, seen):
    """(finished_ok, finished_failed, any_active) for jobs not already accounted for.

    `seen` is mutated: a job is reported exactly once, ever. Reporting twice would mean a second
    commit attempt over a tree the first one already cleaned, which produces an empty-commit
    no-op at best and a confusing log line at worst.
    """
    ok, failed, active = [], [], False
    for j in jobs:
        state = j.get("state")
        jid = j.get("id")
        if state in (QUEUED, RUNNING):
            active = True
            continue
        if state not in TERMINAL or jid in seen:
            continue
        seen.add(jid)
        (ok if state == DONE else failed).append(j)
    return ok, failed, active


def sync_once(vault, branch, jobs, seen, log=print):
    """One decision cycle. Returns the gitsync Result, or None when there was nothing to do.

    Separated from the loop and given its state as arguments so the interesting cases — a failed
    job, a finished job while another is still running, the same job seen twice — are testable
    without a server, a clock, or a thread.
    """
    ok, failed, active = newly_finished(jobs, seen)
    for j in failed:
        log("sync: job %s FAILED — not pushing (D-7). Steps: %s"
            % (j.get("id"), ", ".join(j.get("steps") or [])))
    if not ok:
        return None
    if active:
        # Another job is mid-flight over the same working tree. Its own completion will trigger
        # the next cycle, and that one will carry both jobs' output.
        log("sync: %d job(s) finished but another is still running — deferring the push" % len(ok))
        return None

    domains = sorted({j.get("domain") for j in ok if j.get("domain")})
    scope = domains[0] if len(domains) == 1 else "vault"
    kinds = sorted({j.get("kind") for j in ok if j.get("kind")})
    summary = "%s %d job(s): %s" % ("/".join(kinds) or "build", len(ok),
                                    ", ".join(j.get("id", "?") for j in ok))
    result = gitsync.sync(vault, branch, scope, summary, build_ok=True,
                          body="Jobs: %s" % ", ".join(j.get("id", "?") for j in ok))
    log("sync: %s" % result.message)
    return result


def run(vault, branch, port, token=None, poll=POLL_SECONDS, log=print, stop=None):
    """Poll until `stop` is set. Started as a daemon thread by boot, after readiness."""
    seen = set()
    # Jobs already terminal at startup belong to a previous pod's lifetime; that pod either pushed
    # them or died, and either way boot's dirty-tree check plus reconcile is what repairs it. Mark
    # them seen so this watcher does not re-commit history it did not produce.
    for j in fetch_jobs(port, token):
        if j.get("state") in TERMINAL:
            seen.add(j.get("id"))
    log("sync: watching %s job(s) for completed builds -> push to %s" % (len(seen), branch))

    while not (stop and stop.is_set()):
        try:
            sync_once(vault, branch, fetch_jobs(port, token), seen, log=log)
        except Exception as e:                      # noqa: BLE001 — a watcher must never take the pod down
            log("sync: watcher error (continuing): %s" % e)
        time.sleep(poll)


def start(vault, branch, port, token=None, log=print):
    """Daemon thread so it can never hold the process open past serve's own exit."""
    stop = threading.Event()
    t = threading.Thread(target=run, kwargs=dict(vault=vault, branch=branch, port=port,
                                                 token=token, log=log, stop=stop),
                         name="wikikb-sync-watcher", daemon=True)
    t.start()
    return t, stop
