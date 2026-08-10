#!/usr/bin/env python3
"""wikikb.ci CLI — the entrypoints the runners call. stdlib only.

    python3 -m wikikb.ci l0                    # the whole every-PR gate (CI-5..CI-10)
    python3 -m wikikb.ci separation [--range base..head | --paths A B]
    python3 -m wikikb.ci grammar    [--range base..head | --subject S [--body B]]
    python3 -m wikikb.ci artifacts  [--range base..head | --paths A B]
    python3 -m wikikb.ci goldens
    python3 -m wikikb.ci l1                    # needs credentials; SKIPPED+exit 2 without
    python3 -m wikikb.ci ratchet --report R [--baseline B] [--range base..head]

Exit codes are the contract (CI-4): 0 pass, 1 the checked condition failed, 2 the check
could not run. A failure and an inability to check are never the same code, because
"green" must not be reachable by breaking the checker.

The git plumbing lives here and nowhere else. Everything it feeds — path lists, commit
subjects, report text — goes to the pure functions in wikikb.ci, which is what ci_probe
actually tests. This file's job is to be too boring to hide a bug in.
"""
import argparse
import os
import subprocess
import sys

from wikikb import ci, paths
from wikikb.ci import goldens as goldmod

META = str(paths.META)
ROOT = str(paths.ROOT)
BASELINE = os.path.join(str(paths.EVAL), "BASELINE.md")

OK, FAILED, CANNOT_RUN = 0, 1, 2


def _git(*args):
    p = subprocess.run(["git"] + list(args), capture_output=True, text=True, cwd=ROOT)
    if p.returncode != 0:
        raise RuntimeError("git %s failed: %s" % (" ".join(args), p.stderr.strip()))
    return p.stdout


def commits(rng):
    """[(sha, subject, body, [paths])] for each commit in the range, oldest first."""
    shas = [s for s in _git("rev-list", "--reverse", rng).split() if s]
    out = []
    for sha in shas:
        msg = _git("log", "-1", "--format=%B", sha)
        subject, _, body = msg.partition("\n")
        # --no-commit-id --name-only over a possible merge: -m would explode merges into
        # per-parent diffs and re-report every path. Merges are exempt from grammar anyway,
        # and a merge introduces no path its parents didn't already carry.
        files = [f for f in _git("show", "--pretty=", "--name-only", sha).splitlines() if f]
        out.append((sha, subject.strip(), body, files))
    return out


def changed_paths(rng):
    return [f for f in _git("diff", "--name-only", rng).splitlines() if f]


def resolve_range(raw, env=None):
    """Resolve --range.

    `auto` maps to the event-aware range:
      - pull_request: origin/<base_ref>..HEAD
      - push: <before_sha>..<head_sha> (or <head_sha>~1..<head_sha> on first push)
    """
    if raw != "auto":
        return raw
    e = dict(os.environ if env is None else env)
    event = e.get("GITHUB_EVENT_NAME", "")
    if event == "pull_request":
        base = e.get("GITHUB_BASE_REF", "").strip()
        if not base:
            raise RuntimeError("auto range needs GITHUB_BASE_REF for pull_request events")
        return "origin/%s..HEAD" % base
    if event == "push":
        before = e.get("GITHUB_EVENT_BEFORE", "").strip()
        head = e.get("GITHUB_SHA", "").strip()
        if not head:
            raise RuntimeError("auto range needs GITHUB_SHA for push events")
        if before and set(before) != {"0"}:
            return "%s..%s" % (before, head)
        return "%s~1..%s" % (head, head)
    return "origin/main..HEAD"


def report(verdict, label):
    print(("PASS  " if verdict.ok else "FAIL  ") + label
          + (("\n" + verdict.message) if verdict.message else ""))
    return OK if verdict.ok else FAILED


# --- per-check entrypoints ----------------------------------------------------------------------

def cmd_separation(a):
    if a.paths is not None:
        return report(ci.separation(a.paths), "separation (CI-7)")
    worst = OK
    for sha, subject, _body, files in commits(a.range):
        v = ci.separation(files)
        if not v.ok:
            print("FAIL  separation (CI-7) at %s %s\n%s" % (sha[:8], subject, v.message))
            worst = FAILED
    if worst == OK:
        print("PASS  separation (CI-7) — no commit mixes vault/ and _meta/")
    return worst


def cmd_grammar(a):
    if a.subject is not None:
        rc = report(ci.grammar(a.subject), "grammar (CI-8)")
        v = ci.signoff(a.subject, a.body or "", a.paths or [])
        return max(rc, report(v, "eval sign-off (CI-9)"))
    worst = OK
    n = 0
    for sha, subject, body, files in commits(a.range):
        n += 1
        for v, clause in ((ci.grammar(subject), "CI-8"), (ci.signoff(subject, body, files), "CI-9")):
            if not v.ok:
                print("FAIL  %s at %s\n%s" % (clause, sha[:8], v.message))
                worst = FAILED
    if worst == OK:
        print("PASS  grammar + eval sign-off (CI-8/CI-9) — %d commit(s)" % n)
    return worst


def cmd_artifacts(a):
    p = a.paths if a.paths is not None else changed_paths(a.range)
    return report(ci.artifacts(p), "artifacts (CI-10)")


def cmd_goldens(_a):
    return report(goldmod.verify(), "golden citations (CI-6)")


# --- L0: the every-PR gate ------------------------------------------------------------------------

def _run(label, argv, env=None):
    print("--- %s: %s" % (label, " ".join(argv)))
    p = subprocess.run(argv, cwd=META, capture_output=True, text=True,
                       env={**os.environ, "PYTHONPATH": META, **(env or {})})
    if p.returncode != 0:
        print(p.stdout[-4000:] + p.stderr[-2000:])
    return p.returncode, p.stdout + p.stderr


def cmd_l0(a):
    """CI-5/CI-6/CI-7/CI-8/CI-9/CI-10 + the CI-16 quarantine, in one verb."""
    rc = OK

    # CI-5: build must be idempotent against what is committed. The checkout is disposable,
    # so we run the real thing and let git tell us whether it changed anything — that is the
    # `build --check` this toolchain does not have.
    brc, _ = _run("CI-5 build", [sys.executable, "-m", "wikikb", "build"])
    if brc != 0:
        print("FAIL  build (CI-5) exited %d" % brc)
        rc = FAILED
    else:
        dirty = _git("status", "--porcelain").strip()
        if dirty:
            print("FAIL  build idempotence (CI-5): `wikikb build` changed tracked files, so the\n"
                  "committed generated artifacts are stale. Run `python3 -m wikikb build` and\n"
                  "commit the result.\n" + dirty[:2000])
            rc = FAILED
        else:
            print("PASS  build idempotence (CI-5)")

    lrc, _ = _run("CI-5 lint", [sys.executable, "-m", "wikikb", "lint", "--strict"])
    print(("PASS" if lrc == 0 else "FAIL") + "  lint --strict (CI-5)")
    rc = max(rc, FAILED if lrc else OK)

    # CI-5 + CI-16: the suite, with exactly one narrow retry.
    src, out = _run("CI-5 selftest", [sys.executable, os.path.join(META, "tests", "selftest.py")])
    if src != 0 and ci.quarantinable(out):
        print("QUARANTINE (CI-16): the run's only failure matches the recorded MCP-over-HTTP\n"
              "flake signature (RemoteDisconnected after all five auth assertions passed).\n"
              "Rerunning the suite once. This occurrence is being reported, not hidden.")
        src, out = _run("CI-5 selftest (retry, CI-16)",
                        [sys.executable, os.path.join(META, "tests", "selftest.py")])
        if src != 0:
            print("FAIL  selftest failed again after the quarantine retry — not a flake.")
    print(("PASS" if src == 0 else "FAIL") + "  selftest (CI-5)")
    rc = max(rc, FAILED if src else OK)

    prc, _ = _run("ci_probe", [sys.executable, os.path.join(META, "tests", "ci_probe.py")])
    print(("PASS" if prc == 0 else "FAIL") + "  ci_probe (the gate's own tests)")
    rc = max(rc, FAILED if prc else OK)

    for fn, label in ((cmd_goldens, "goldens"), (cmd_separation, "separation"),
                      (cmd_grammar, "grammar"), (cmd_artifacts, "artifacts")):
        try:
            rc = max(rc, fn(a))
        except RuntimeError as e:                 # git could not answer — cannot check
            print("CANNOT RUN  %s: %s" % (label, e))
            return CANNOT_RUN
    return rc


# --- L1 / L2 ---------------------------------------------------------------------------------------

CREDENTIAL_VARS = ("WIKI_LLM_API_KEY", "WIKI_LLM_MODEL")


def cmd_l1(_a):
    """CI-11 — the 300-trap eval. Without credentials: SKIPPED, exit 2, never a silent pass."""
    missing = [v for v in CREDENTIAL_VARS if not os.environ.get(v)]
    if missing:
        print("SKIPPED: no credentials — %s unset.\n"
              "L1 exits %d (cannot run), never 0. A gate that reports green because it could\n"
              "not run is worse than no gate. Set these as runner secrets (SPEC-ci CI-11)."
              % (", ".join(missing), CANNOT_RUN))
        return CANNOT_RUN
    rc, _ = _run("CI-11 eval300", [sys.executable, os.path.join(str(paths.EVAL), "run300.py")])
    return OK if rc == 0 else FAILED


def cmd_ratchet(a):
    """CI-13/CI-14 — compare an L1 report against the recorded baseline."""
    bpath = a.baseline or BASELINE
    try:
        base = open(bpath, encoding="utf-8").read()
        rep = open(a.report, encoding="utf-8").read()
    except OSError as e:
        print("CANNOT RUN  ratchet (CI-13): %s" % e)
        return CANNOT_RUN
    signed = False
    if a.range:
        try:
            signed = any(s.startswith("eval(") and "Signed-off-by:" in b
                         for _sha, s, b, _f in commits(a.range))
        except RuntimeError as e:
            print("CANNOT RUN  ratchet (CI-13): %s" % e)
            return CANNOT_RUN
    return report(ci.ratchet(base, rep, signed_eval=signed), "baseline ratchet (CI-13)")


COMMANDS = {"separation": cmd_separation, "grammar": cmd_grammar, "artifacts": cmd_artifacts,
            "goldens": cmd_goldens, "l0": cmd_l0, "l1": cmd_l1, "ratchet": cmd_ratchet}


def main(argv=None):
    ap = argparse.ArgumentParser(prog="python3 -m wikikb.ci", description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("check", nargs="?", help="one of: " + ", ".join(sorted(COMMANDS)))
    ap.add_argument("--range", default="auto", help="git range, or `auto` (default) for event-aware")
    ap.add_argument("--paths", nargs="*", default=None, help="explicit path list (skips git)")
    ap.add_argument("--subject", default=None, help="explicit commit subject (skips git)")
    ap.add_argument("--body", default=None)
    ap.add_argument("--report", default=None, help="eval report file (ratchet)")
    ap.add_argument("--baseline", default=None, help="BASELINE.md (default _meta/eval/BASELINE.md)")
    a = ap.parse_args(argv)

    if a.check is None:                           # bare invocation: show the menu, not a puzzle
        ap.print_help()
        return CANNOT_RUN
    fn = COMMANDS.get(a.check)
    if fn is None:
        print("unknown check %r — expected one of: %s" % (a.check, ", ".join(sorted(COMMANDS))),
              file=sys.stderr)
        return CANNOT_RUN
    if a.check == "ratchet" and not a.report:
        print("ratchet needs --report <file>", file=sys.stderr)
        return CANNOT_RUN
    try:
        a.range = resolve_range(a.range)
        return fn(a)
    except RuntimeError as e:                     # git unavailable / bad range — cannot check
        print("CANNOT RUN  %s: %s" % (a.check, e), file=sys.stderr)
        return CANNOT_RUN


if __name__ == "__main__":
    sys.exit(main())
