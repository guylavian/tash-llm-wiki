#!/usr/bin/env python3
"""ops_probe.py — the deploy/persistence layer's tests. stdlib only, no AWS, no network.

Everything here runs against temp git repos and temp vaults. That is the design constraint
the ops layer was written to satisfy (SPEC-deploy §4): if proving the push policy required
a cluster, the push policy would never be tested in the cases that matter — rejection,
double rejection, and the build that must NOT push.

    python3 _meta/tests/ops_probe.py        # exit 0 = all pass
"""
import os
import shutil
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
META = os.path.dirname(HERE)
ROOT = os.path.dirname(META)
PY = sys.executable
sys.path.insert(0, META)

from wikikb import ci                                       # noqa: E402
from wikikb.ops import boot, gitsync, reconcile, watcher             # noqa: E402

checks = []
seen = set()


def check(clause, label, ok, detail=""):
    seen.add(clause)
    checks.append((clause, label, bool(ok), detail))


def git(cwd, *args, check_rc=True):
    p = subprocess.run(["git"] + list(args), cwd=cwd, capture_output=True, text=True)
    if check_rc and p.returncode != 0:
        raise RuntimeError("git %s: %s" % (" ".join(args), p.stderr))
    return p.stdout.strip()


def make_repo_pair(tmp):
    """A bare 'remote' plus a working clone with one vault page — the minimum real git."""
    bare = os.path.join(tmp, "remote.git")
    work = os.path.join(tmp, "work")
    subprocess.run(["git", "init", "--bare", "-b", "trunk", bare], capture_output=True, check=True)
    subprocess.run(["git", "clone", bare, work], capture_output=True, check=True)
    git(work, "config", "user.email", "probe@example.com")
    git(work, "config", "user.name", "probe")
    os.makedirs(os.path.join(work, "vault", "topics"))
    open(os.path.join(work, "vault", "topics", "seed.md"), "w").write("# seed\n")
    git(work, "add", "-A")
    git(work, "commit", "-m", "content(seed): initial")
    git(work, "push", "-u", "origin", "trunk")
    return bare, work


def touch_page(work, name="new.md", text="# new\n"):
    open(os.path.join(work, "vault", "topics", name), "w").write(text)


# =================================================================================================
# D-7 / D-8 / D-9 — gitsync
# =================================================================================================
with tempfile.TemporaryDirectory() as tmp:
    bare, work = make_repo_pair(tmp)

    # D-10: no branch configured -> refuse, before touching anything.
    r = gitsync.sync(work, branch=None, scope="probe", summary="x")
    check("D-10", "no branch configured: refuses, pushes nothing",
          (not r.ok) and "D-10" in r.message and r.pushed is False, r.message[:120])

    # D-7: a successful build's changes are committed and pushed.
    touch_page(work)
    r = gitsync.sync(work, branch="trunk", scope="probe", summary="add a page", build_ok=True)
    check("D-7", "successful build: commits and pushes", r.ok and r.pushed, r.message[:160])
    check("D-7", "the remote actually advanced",
          "new.md" in git(bare, "show", "--pretty=", "--name-only", "trunk"))

    # D-7: a FAILED build pushes nothing — and leaves the tree alone for the operator to inspect.
    touch_page(work, "half-built.md")
    before = git(bare, "rev-parse", "trunk")
    r = gitsync.sync(work, branch="trunk", scope="probe", summary="broken", build_ok=False)
    check("D-7", "failed build: no commit, no push",
          (not r.ok) and (not r.pushed) and git(bare, "rev-parse", "trunk") == before,
          r.message[:160])
    check("D-7", "…and the uncommitted work is still there to inspect",
          os.path.exists(os.path.join(work, "vault", "topics", "half-built.md")))
    os.remove(os.path.join(work, "vault", "topics", "half-built.md"))

    # D-7: nothing to commit is a success, not an error — the common case on an idle boot.
    r = gitsync.sync(work, branch="trunk", scope="probe", summary="noop", build_ok=True)
    check("D-7", "clean tree: no-op success, no empty commit", r.ok and not r.pushed, r.message[:120])

with tempfile.TemporaryDirectory() as tmp:
    # D-9: rejected push -> pull --rebase -> retry once -> lands.
    bare, work = make_repo_pair(tmp)
    other = os.path.join(tmp, "other")
    subprocess.run(["git", "clone", bare, other], capture_output=True, check=True)
    git(other, "config", "user.email", "o@example.com")
    git(other, "config", "user.name", "other")
    os.makedirs(os.path.join(other, "vault", "topics"), exist_ok=True)
    open(os.path.join(other, "vault", "topics", "theirs.md"), "w").write("# theirs\n")
    git(other, "add", "-A")
    git(other, "commit", "-m", "content(other): remote moved")
    git(other, "push", "origin", "trunk")

    touch_page(work, "ours.md")
    r = gitsync.sync(work, branch="trunk", scope="probe", summary="ours", build_ok=True)
    check("D-9", "rejected push: rebases and retries once, then lands",
          r.ok and r.pushed and r.retried, r.message[:200])
    remote_files = git(bare, "ls-tree", "-r", "--name-only", "trunk")
    check("D-9", "…and BOTH sides survive the rebase (no clobber)",
          "vault/topics/ours.md" in remote_files and "vault/topics/theirs.md" in remote_files)

# D-7 WIRING. The bug this exists to catch, found on a live cluster 2026-08-09: gitsync.sync()
# was correct, probed, and CALLED BY NOTHING, so "push after a successful build" never happened
# and the PVC silently became the only copy. Testing that a function is right is not testing that
# it runs. Every assertion below is about REACHABILITY, not correctness.
_boot_src = open(os.path.join(META, "wikikb", "ops", "boot.py"), encoding="utf-8").read()
check("D-7", "boot starts the sync watcher (the clause has a live call path)",
      "watcher.start(" in _boot_src)
check("D-7", "the watcher is the thing that calls gitsync.sync()",
      "gitsync.sync(" in open(os.path.join(META, "wikikb", "ops", "watcher.py"),
                              encoding="utf-8").read())
check("D-7", "sync runs AFTER readiness (never gates it — D-12)",
      boot.ORDER.index("sync-watch") > boot.ORDER.index("readiness"))

_seen = set()
_JOBS_OK = [{"id": "j1", "state": "done", "kind": "ingest", "domain": "keycloak", "steps": ["build"]}]
_JOBS_FAIL = [{"id": "j2", "state": "failed", "kind": "ingest", "domain": "keycloak", "steps": ["build"]}]
_JOBS_MIXED = [{"id": "j3", "state": "done", "kind": "ingest", "domain": "keycloak"},
               {"id": "j4", "state": "running", "kind": "scrape", "domain": "keycloak"}]

_ok, _failed, _active = watcher.newly_finished(list(_JOBS_OK), _seen)
check("D-7", "a finished job is reported once", len(_ok) == 1 and not _active)
_ok2, _, _ = watcher.newly_finished(list(_JOBS_OK), _seen)
check("D-7", "…and never twice (no empty re-commit on the next poll)", not _ok2)

_ok3, _failed3, _ = watcher.newly_finished(list(_JOBS_FAIL), set())
check("D-7", "a FAILED job is never a push candidate", not _ok3 and len(_failed3) == 1)
_ok4, _, _active4 = watcher.newly_finished(list(_JOBS_MIXED), set())
check("D-7", "a still-running job marks the tree active", _active4 and len(_ok4) == 1)

_calls = []
check("D-7", "sync_once does NOT push while another job is running",
      watcher.sync_once("/nonexistent", "trunk", list(_JOBS_MIXED), set(),
                        log=_calls.append) is None)
check("D-7", "…and does NOT push for a failed job",
      watcher.sync_once("/nonexistent", "trunk", list(_JOBS_FAIL), set(),
                        log=_calls.append) is None)
check("D-7", "…and says why, both times", len(_calls) >= 2 and any("FAILED" in c for c in _calls))

with tempfile.TemporaryDirectory() as tmp:
    bare, work = make_repo_pair(tmp)
    touch_page(work, "watched.md")
    _r = watcher.sync_once(work, "trunk", list(_JOBS_OK), set(), log=lambda _m: None)
    check("D-7", "a completed build DOES push, end to end through the watcher",
          _r is not None and _r.ok and _r.pushed, _r.message[:160] if _r else "None")
    check("D-7", "…and the commit it wrote passes the Phase-0 grammar gate",
          ci.grammar(git(bare, "log", "-1", "--format=%s", "trunk")).ok,
          git(bare, "log", "-1", "--format=%s", "trunk"))

check("D-9", "no force-push anywhere in the ops layer",
      not any("--force" in l or "-f " in l
              for l in open(os.path.join(META, "wikikb", "ops", "gitsync.py"),
                            encoding="utf-8").read().splitlines()
              if "subprocess" in l or "GIT" in l or "push" in l))

# D-8: the commit the service authors must pass the SAME gate humans are held to.
_subject = gitsync.commit_subject("keycloak", "harvest 3 sources")
check("D-8", "synthesized subject passes the Phase-0 grammar (CI-8)", ci.grammar(_subject).ok, _subject)
check("D-8", "…and is content-typed", _subject.startswith("content("))
check("D-8", "synthesized commit passes separation (CI-7): vault paths only",
      ci.separation(["vault/topics/a.md", "vault/index.md"]).ok
      and not ci.separation(["vault/topics/a.md", "_meta/x.py"]).ok)
# STAGE_PATHS is a git PATHSPEC, not a path list: `git add -- vault` can only ever stage files
# under vault/, which is what makes the separation guarantee structural rather than hopeful.
# `git add -A` would stage a _meta/ change too, and that is the mistake this constant prevents.
check("D-8", "gitsync's stage pathspec is confined to the content tier",
      gitsync.STAGE_PATHS == ["vault"], str(gitsync.STAGE_PATHS))

# =================================================================================================
# D-13 / D-14 — reconcile
# =================================================================================================
def make_vault(tmp, raws=(), recorded=(), dirty=False):
    v = os.path.join(tmp, "vault")
    os.makedirs(os.path.join(v, "_sources", "keycloak", "_raw", "pdfs"), exist_ok=True)
    os.makedirs(os.path.join(v, "reference", "keycloak"), exist_ok=True)
    for name in raws:
        open(os.path.join(v, "_sources", "keycloak", "_raw", "pdfs", name), "w").write("%PDF-1.4\n")
    for name in recorded:
        open(os.path.join(v, "reference", "keycloak", name + ".md"), "w").write(
            "---\ntitle: x\nsource_file: %s\n---\n" % name)
    return v


with tempfile.TemporaryDirectory() as tmp:
    v = make_vault(tmp, raws=["a.pdf", "b.pdf"], recorded=["a"])
    plan = reconcile.plan(v, dirty=False, cap=25)
    check("D-13", "orphaned raw material is queued", [o for o in plan.orphans if "b.pdf" in o],
          str(plan.orphans))
    check("D-13", "already-recorded material is NOT re-queued",
          not any("a.pdf" in o for o in plan.orphans), str(plan.orphans))
    check("D-13", "each orphan is queued exactly once", len(plan.orphans) == len(set(plan.orphans)))

with tempfile.TemporaryDirectory() as tmp:
    v = make_vault(tmp, raws=["a.pdf"], recorded=["a"])
    check("D-13", "clean vault: no work, and says nothing",
          reconcile.plan(v, dirty=False, cap=25).is_noop)
    check("D-13", "dirty tree at boot: rebuild is planned",
          reconcile.plan(v, dirty=True, cap=25).rebuild)
    check("D-13", "clean tree: no rebuild", not reconcile.plan(v, dirty=False, cap=25).rebuild)

with tempfile.TemporaryDirectory() as tmp:
    v = make_vault(tmp, raws=["r%d.pdf" % i for i in range(40)])
    p = reconcile.plan(v, dirty=False, cap=25)
    check("D-14", "work is capped per boot", len(p.orphans) == 25, str(len(p.orphans)))
    check("D-14", "the deferred remainder is reported, not dropped", p.deferred == 15, str(p.deferred))
    check("D-14", "…and the summary says so", "15" in p.summary and "defer" in p.summary.lower(),
          p.summary)

# =================================================================================================
# D-5 / D-11 / D-12 — boot ordering and the instance marker
# =================================================================================================
check("D-11", "boot order is pull -> marker -> dirty-check -> serve -> ready -> sync-watch -> reconcile",
      boot.ORDER == ("pull", "instance-marker", "dirty-check", "serve", "readiness",
                     "sync-watch", "reconcile"),
      str(boot.ORDER))
check("D-12", "reconcile comes strictly after readiness",
      boot.ORDER.index("reconcile") > boot.ORDER.index("readiness"))
check("D-12", "readiness does not depend on reconcile",
      "reconcile" not in boot.READY_REQUIRES, str(boot.READY_REQUIRES))
check("D-12", "readiness requires vault + git pull + health",
      set(boot.READY_REQUIRES) == {"vault", "pull", "health"}, str(boot.READY_REQUIRES))

with tempfile.TemporaryDirectory() as tmp:
    # D-5 liveness is a HEARTBEAT, not a pid. The pid version passed this probe and still bricked
    # the service on a real cluster: PIDs are namespaced and the boot process is PID 1 in EVERY
    # container, so os.kill(1, 0) succeeds in the pod doing the asking and a marker from a
    # long-dead pod always read as live. Time is passed in explicitly so the stale/fresh boundary
    # is tested exactly rather than by sleeping.
    T0 = 1_000_000.0
    check("D-5", "no marker: boot proceeds", boot.marker_check(tmp, now=T0).ok)

    boot.write_marker(tmp, pod="pod-a", pid=1, now=T0)
    v = boot.marker_check(tmp, pod="pod-b", now=T0 + 5)
    check("D-5", "FRESH marker from another pod: refuse, loudly",
          (not v.ok) and "pod-a" in v.message and "D-4" in v.message, v.message[:200])

    v = boot.marker_check(tmp, pod="pod-a", now=T0 + 5)
    check("D-5", "our OWN marker (restart in place) does not block us", v.ok, v.message[:120])

    v = boot.marker_check(tmp, pod="pod-b", now=T0 + boot.STALE_AFTER_SECONDS + 1)
    check("D-5", "marker whose holder stopped beating: restart is NOT bricked",
          v.ok and "stale" in v.message, v.message[:160])

    # THE REGRESSION. Same pid in both pods (always 1 in a container) must not imply "alive".
    boot.write_marker(tmp, pod="pod-a", pid=1, now=T0)
    v = boot.marker_check(tmp, pod="pod-b", now=T0 + 3600)
    check("D-5", "pid 1 in both pods does not mean the other pod is alive (the live-cluster bug)",
          v.ok, v.message[:160])

    # A heartbeat keeps a claim alive across a check that would otherwise call it stale.
    boot.touch_marker(tmp, pod="pod-a", now=T0 + 3600)
    v = boot.marker_check(tmp, pod="pod-b", now=T0 + 3605)
    check("D-5", "a refreshed heartbeat re-asserts the claim", not v.ok, v.message[:120])

    check("D-5", "the refusal tells the operator it self-clears", "clears itself" in v.message)
    check("D-5", "heartbeat interval leaves ample margin under the stale threshold",
          boot.STALE_AFTER_SECONDS >= 3 * boot.HEARTBEAT_SECONDS,
          "%s vs %s" % (boot.STALE_AFTER_SECONDS, boot.HEARTBEAT_SECONDS))

    # A marker written before heartbeats existed must not brick a rollout.
    import json as _json
    with open(os.path.join(tmp, boot.MARKER), "w") as _fh:
        _json.dump({"pod": "old-pod", "pid": 1, "booted": "2026-01-01T00:00:00Z"}, _fh)
    check("D-5", "a pre-heartbeat marker is treated as stale, not as a blocker",
          boot.marker_check(tmp, pod="pod-b", now=T0).ok)

    # Atomic write: no reader can observe a half-written marker.
    boot.write_marker(tmp, pod="pod-a", now=T0)
    check("D-5", "marker writes are atomic (no .tmp left behind)",
          not os.path.exists(os.path.join(tmp, boot.MARKER + ".tmp")))

# =================================================================================================
# D-2 — the image carries no content
# =================================================================================================
_di = os.path.join(ROOT, ".dockerignore")
_dockerignore = open(_di, encoding="utf-8").read() if os.path.exists(_di) else ""
check("D-2", ".dockerignore exists and excludes vault/",
      any(l.strip() in ("vault", "vault/", "/vault", "/vault/")
          for l in _dockerignore.splitlines()), _dockerignore[:200])
_df = open(os.path.join(ROOT, "Dockerfile"), encoding="utf-8").read()
check("D-2", "Dockerfile copies _meta/, not the repo root",
      "COPY _meta" in _df and "\nCOPY . " not in _df)
check("D-2", "runs as non-root", "USER " in _df and "USER root" not in _df)
check("D-2", "entrypoint is the ops boot sequence", "wikikb.ops.boot" in _df)

# Live-cluster finding, 2026-08-09: k8s injects Docker-link env vars for every Service in the
# namespace, so a Service named `wikikb` sets WIKIKB_PORT=tcp://<ip>:80 and OVERRIDES the image's
# own value. The container died on int("tcp://...") before serving anything. The whole config
# namespace is WIKIKB_*, so any Service name that matches a config prefix is a live outage.
_dep = open(os.path.join(META, "deploy", "chart", "templates", "deployment.yaml"),
            encoding="utf-8").read()
check("D-18", "the chart disables k8s service-link env injection (WIKIKB_* collision)",
      "enableServiceLinks: false" in _dep)

# =================================================================================================
# D-16 — the egress allowlist matches what the code actually contacts
# =================================================================================================
_tfvars = os.path.join(META, "deploy", "terraform", "example.tfvars")
_tf = open(_tfvars, encoding="utf-8").read() if os.path.exists(_tfvars) else ""
for _host in ("web.archive.org", "arquivo.pt", "vefsafn.is",
              "index.commoncrawl.org", "data.commoncrawl.org"):
    check("D-16", "allowlist carries %s" % _host, _host in _tf)
check("D-16", "the allowlist is exactly the harvester's host set (no extras)",
      _tf.count("commoncrawl.org") == 2 and "bedrock" not in _tf.lower())

# --- spec/probe completeness -------------------------------------------------------------------
import re                                                   # noqa: E402
SPEC = os.path.join(META, "specs", "SPEC-deploy.md")
_spec = set(re.findall(r"\*\*(D-\d+)", open(SPEC, encoding="utf-8").read()))
# Clauses proven by the DRILLS (wiring, needs a cluster) or by declarative manifests, not by logic:
_DRILLED = {"D-1", "D-3", "D-4", "D-6", "D-15", "D-17", "D-18", "D-19", "D-20"}
check("spec", "every SPEC-deploy clause is probed or explicitly drilled",
      not (_spec - seen - _DRILLED), "unasserted: %s" % sorted(_spec - seen - _DRILLED))
check("spec", "no probe cites a clause the spec doesn't define",
      not (seen - _spec - {"spec"}), "orphan: %s" % sorted(seen - _spec - {"spec"}))

_bad = [c for c in checks if not c[2]]
for clause, label, ok, detail in checks:
    if not ok:
        print("  FAIL  [%s] %s" % (clause, label))
        if detail:
            print("        -> %s" % detail)
print("-" * 78)
print("%d/%d passed%s" % (len(checks) - len(_bad), len(checks),
                          "  — FAILURES ABOVE" if _bad else ""))
sys.exit(1 if _bad else 0)
