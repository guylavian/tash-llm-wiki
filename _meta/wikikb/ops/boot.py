"""wikikb.ops.boot — D-5/D-11/D-12: the container entrypoint, and the order it does things in.

The ordering is the contract, so it is data (`ORDER`) that a probe can assert, not control
flow buried in a function. Each step exists because of a specific way this can go wrong:

  1. pull            git is the truth (D-6); an empty volume clones instead (D-3 recovery)
  2. instance-marker refuse to be the second writer against one RWO volume (D-5)
  3. dirty-check     a dirty tree means the last pod died mid-build (D-11)
  4. serve           start the HTTP surface
  5. readiness       /health answers — and this is where "ready" ENDS (D-12)
  6. sync-watch      watch the job runner; push each completed build to git (D-7)
  7. reconcile       repair work, after ready, never gating it

The subprocess seams (git, serve, the build chain) are injected, so ops_probe exercises the
ordering and the marker logic with nothing running.

Entrypoint: `python3 -m wikikb.ops.boot`
"""
import json
import os
import signal
import subprocess
import threading
import sys
import time
from collections import namedtuple

from wikikb import paths
from wikikb.ops import gitsync, reconcile, watcher

Verdict = namedtuple("Verdict", "ok message")

# D-11: the boot sequence, as assertable data.
ORDER = ("pull", "instance-marker", "dirty-check", "serve", "readiness", "sync-watch", "reconcile")

# D-12: what "ready" means, exhaustively. Reconcile is NOT in here, and that omission is the
# clause: gating readiness on repair work means a pod with a backlog never goes ready, gets
# killed by the probe, and restarts into the same backlog.
READY_REQUIRES = ("vault", "pull", "health")

MARKER = ".wikikb-instance"


# --- D-5: the instance marker -------------------------------------------------------------------

# How long a marker may go un-refreshed before the holder is presumed dead, and how often the
# holder refreshes it. The gap is deliberately wide (4x): a refresh that is merely slow — a busy
# node, a stalled write to a network-backed volume — must never look like a dead pod, because the
# penalty for guessing "dead" wrongly is two writers on one vault.
HEARTBEAT_SECONDS = 15.0
STALE_AFTER_SECONDS = 60.0


def write_marker(vault, pod=None, pid=None, now=None):
    data = {"pod": pod or os.environ.get("HOSTNAME", "unknown"),
            "pid": pid if pid is not None else os.getpid(),   # diagnostics only — see marker_check
            "booted": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
            "heartbeat": now if now is not None else time.time()}
    tmp = os.path.join(vault, MARKER + ".tmp")
    with open(tmp, "w", encoding="utf-8") as fh:
        json.dump(data, fh)
    # Atomic replace: a reader that catches a half-written marker would parse it as unreadable and
    # take the volume, which is the one outcome this file exists to prevent.
    os.replace(tmp, os.path.join(vault, MARKER))
    return data


def touch_marker(vault, pod=None, now=None):
    """Refresh the heartbeat. Called on a timer by the holder; failure is non-fatal."""
    try:
        return write_marker(vault, pod=pod, now=now)
    except OSError:
        return None


def start_heartbeat(vault, pod=None, interval=HEARTBEAT_SECONDS):
    """Daemon thread keeping this instance's claim fresh for as long as the process lives."""
    def _beat():
        while True:
            time.sleep(interval)
            touch_marker(vault, pod=pod)
    t = threading.Thread(target=_beat, name="wikikb-marker-heartbeat", daemon=True)
    t.start()
    return t


def marker_check(vault, pod=None, now=None, stale_after=STALE_AFTER_SECONDS):
    """D-5 — refuse to boot beside a LIVE instance; tolerate a marker whose holder is gone.

    LIVENESS IS A HEARTBEAT, NOT A PID. This used to call os.kill(pid, 0), which is meaningless
    across pods and actively wrong inside one: PIDs are namespaced, and the boot process is PID 1
    in *every* container. `os.kill(1, 0)` therefore succeeds in the pod doing the asking, so a
    marker left by a long-dead pod always looked alive and the service could never restart after
    a crash — a permanent CrashLoopBackOff clearable only by a human deleting the file. That is
    the exact outage the docstring claimed the liveness test prevented. Found on a live cluster,
    2026-08-09; the temp-dir probe missed it because host PIDs really do die.

    A heartbeat is the only signal that crosses a pod boundary: the holder rewrites its timestamp
    on a timer, so "recently refreshed" means a process is genuinely running somewhere with this
    volume mounted, and silence means it is not.
    """
    pod = pod or os.environ.get("HOSTNAME", "unknown")
    now = time.time() if now is None else now
    path = os.path.join(vault, MARKER)
    if not os.path.exists(path):
        return Verdict(True, "no instance marker — first boot on this volume")
    try:
        with open(path, encoding="utf-8") as fh:
            data = json.load(fh)
    except (OSError, ValueError):
        return Verdict(True, "unreadable instance marker — treating as stale")

    if data.get("pod") == pod:
        return Verdict(True, "our own marker (restart in place)")

    beat = data.get("heartbeat")
    if not isinstance(beat, (int, float)):
        # Written by a version that had no heartbeat, so its liveness is unknowable. Treat it as
        # stale: RWO plus the Recreate strategy already make two live mounts hard, and refusing
        # forever on an un-upgradable marker is the worse failure.
        return Verdict(True, "marker from %s predates heartbeats — treating as stale"
                             % data.get("pod"))
    age = now - beat
    if age > stale_after:
        return Verdict(True, "stale marker from %s (last heartbeat %.0fs ago) — proceeding"
                             % (data.get("pod"), age))
    return Verdict(False,
                   "REFUSING TO BOOT: another live instance holds this volume — pod %s "
                   "(booted %s, heartbeat %.0fs ago).\n"
                   "replicas MUST be 1 (SPEC-deploy D-4): `wikikb build` regenerates "
                   "whole-vault artifacts, and two builders interleave writes to the same "
                   "files. This is a correctness constraint, not a capacity one. Scale back "
                   "to 1; do not delete this marker to work around it — if the holder is "
                   "genuinely gone, this clears itself after %.0fs."
                   % (data.get("pod"), data.get("booted"), age, stale_after))


# --- the run ------------------------------------------------------------------------------------

def _env(name, default=None):
    v = os.environ.get(name)
    return v if v not in (None, "") else default


def log(step, msg):
    print("boot[%s] %s" % (step, msg), flush=True)


def clone_or_pull(vault, branch, url, run=subprocess.run):
    """D-6 + D-3 — pull if it's a clone, clone if the volume is empty (PVC-loss recovery)."""
    if os.path.isdir(os.path.join(vault, ".git")):
        r = gitsync.pull(vault, branch)
        return Verdict(r.ok, r.message)
    if not url:
        return Verdict(False, "volume has no .git and no WIKIKB_GIT_URL to clone from "
                              "(SPEC-deploy D-3: recovery is clone + build)")
    os.makedirs(vault, exist_ok=True)
    p = run(["git", "clone", "--branch", branch, url, vault],
            capture_output=True, text=True,
            env={**os.environ, "GIT_SSH_COMMAND": gitsync.GIT_ENV["GIT_SSH_COMMAND"]})
    return Verdict(p.returncode == 0, (p.stdout + p.stderr).strip()[-500:])


def main(argv=None):
    vault = str(paths.WIKI)
    branch = _env("WIKIKB_GIT_BRANCH")
    url = _env("WIKIKB_GIT_URL")

    # D-10: fail closed, before anything else. A service that starts without knowing where its
    # writes go will happily produce work it can never persist.
    if not branch:
        log("pull", "REFUSING TO BOOT: WIKIKB_GIT_BRANCH is unset (SPEC-deploy D-10).\n"
                    "  There is no default on purpose — the branch the service pushes content\n"
                    "  commits to is an operator decision (DEPLOY-INPUTS: git_branch).")
        return 2

    # 1. pull
    v = clone_or_pull(vault, branch, url)
    log("pull", v.message)
    if not v.ok:
        return 1

    # 2. instance marker
    v = marker_check(vault)
    log("instance-marker", v.message)
    if not v.ok:
        return 2                       # a posture error, not a transient failure
    write_marker(vault)
    start_heartbeat(vault)          # keeps this instance's claim fresh while it lives (D-5)

    # 3. dirty-tree check — decided here, acted on in reconcile (D-11 step 3 feeds step 6)
    dirty = gitsync.is_dirty(vault)
    log("dirty-check", "dirty tree — the last pod died mid-build; a rebuild is queued"
        if dirty else "clean tree")

    # 4. serve — the long-running child. Signals are forwarded so a pod delete is a clean stop
    # rather than a SIGKILL 30s later, which is what leaves the half-built trees reconcile
    # then has to repair.
    serve_argv = [sys.executable, "-m", "wikikb", "serve",
                  "--bind", _env("WIKIKB_BIND", "0.0.0.0"),
                  "--port", _env("WIKIKB_PORT", "8642")]
    if _env("WIKIKB_ALLOW_UPLOAD", "1") == "1":
        serve_argv.append("--allow-upload")
    log("serve", " ".join(serve_argv))
    proc = subprocess.Popen(serve_argv, cwd=str(paths.META),
                            env={**os.environ, "PYTHONPATH": str(paths.META)})

    def _forward(signum, _frame):
        proc.send_signal(signum)
    for sig in (signal.SIGTERM, signal.SIGINT):
        signal.signal(sig, _forward)

    # 5. readiness — vault + pull + health, and nothing else (D-12)
    ready = _wait_health(_env("WIKIKB_PORT", "8642"), proc)
    log("readiness", "healthy — serving" if ready else "health never came up")
    if not ready:
        proc.terminate()
        return 1

    # 6a. the push watcher (D-7). Started BEFORE reconcile, because reconcile's own re-queued work
    # is exactly the work whose output must reach git — starting it after would miss the first
    # round. Daemon thread; it can never hold the process open past serve's exit.
    watcher.start(vault, branch, _env("WIKIKB_PORT", "8642"), token=_env("WIKIKB_API_TOKEN"),
                  log=lambda m: log("sync", m))

    # 6b. reconcile — after ready, bounded (D-13/D-14)
    plan = reconcile.plan(vault, dirty=dirty, cap=int(_env("WIKIKB_RECONCILE_MAX", "25")))
    if plan.is_noop:
        log("reconcile", "nothing to repair")
    else:
        log("reconcile", plan.summary)
        reconcile.execute(plan, enqueue=_enqueue, rebuild=_rebuild)

    return proc.wait()


def _wait_health(port, proc, timeout=120):
    import urllib.error
    import urllib.request
    deadline = time.time() + timeout
    while time.time() < deadline:
        if proc.poll() is not None:
            return False                       # serve died — don't wait out the timeout
        try:
            with urllib.request.urlopen("http://127.0.0.1:%s/health" % port, timeout=2) as r:
                if r.status == 200:
                    return True
        except (urllib.error.URLError, OSError):
            time.sleep(1)
    return False


def _rebuild():
    subprocess.run([sys.executable, "-m", "wikikb", "build"], cwd=str(paths.META),
                   env={**os.environ, "PYTHONPATH": str(paths.META)})


def _enqueue(item):
    """Re-enqueue one orphan through the EXISTING chain, from the outside (Phase 2 §2).

    POSTs the domain's ingest endpoint rather than importing the job runner: the runner is
    in-process state belonging to the serve process, and a second process reaching into it
    would defeat the one-worker serialisation that makes replicas=1 sufficient.
    """
    import urllib.error
    import urllib.request
    domain = item.split(os.sep)[1] if os.sep in item else "unknown"
    port = _env("WIKIKB_PORT", "8642")
    req = urllib.request.Request("http://127.0.0.1:%s/ingest/%s" % (port, domain), method="POST",
                                 data=b"{}", headers={"Content-Type": "application/json"})
    token = _env("WIKIKB_API_TOKEN")
    if token:
        req.add_header("Authorization", "Bearer %s" % token)
    try:
        with urllib.request.urlopen(req, timeout=10) as r:
            log("reconcile", "re-queued %s -> %s" % (item, r.status))
    except (urllib.error.URLError, OSError) as e:
        log("reconcile", "could not re-queue %s: %s" % (item, e))


if __name__ == "__main__":
    sys.exit(main())
