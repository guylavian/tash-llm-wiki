#!/usr/bin/env python3
"""ci_probe.py — the CI gate's own tests. stdlib only, no network, no git.

Every clause in _meta/specs/SPEC-ci.md is asserted here; the CLAUSES map at the bottom
is checked for completeness, so adding a clause to the spec without a probe assertion
fails this probe. That is deliberate: the spec says a clause with no assertion is not
part of the gate, and this is the mechanism that keeps that true.

The pure checks (separation, grammar, sign-off, artifacts, ratchet, quarantine) are
probed with literal inputs — path lists and message strings — never by driving git.
A check that needs a repository to be tested is a check that cannot be tested in the
failing cases that matter.

    python3 _meta/tests/ci_probe.py        # exit 0 = all pass
"""
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
META = os.path.dirname(HERE)
PY = sys.executable
sys.path.insert(0, META)

from wikikb import ci                                      # noqa: E402
from wikikb.ci import __main__ as ci_main                  # noqa: E402

checks = []
seen_clauses = set()


def check(clause, label, ok, detail=""):
    seen_clauses.add(clause)
    checks.append((clause, label, bool(ok), detail))


def fails(v):
    """A verdict that fails AND says why — an unexplained failure is not a usable gate."""
    return (not v.ok) and len(v.message.strip()) > 10


# --- CI-7: separation, per-commit, pure over a path list -------------------------------------
check("CI-7", "mixed vault/ + _meta/ commit fails",
      fails(ci.separation(["vault/topics/x.md", "_meta/wikikb/ci/__init__.py"])))
check("CI-7", "content-only commit passes",
      ci.separation(["vault/topics/x.md", "vault/entities/y.md"]).ok)
check("CI-7", "code-only commit passes",
      ci.separation(["_meta/wikikb/ci/__init__.py", "Makefile"]).ok)
check("CI-7", "neither tier (root docs) passes",
      ci.separation(["README.md", ".gitignore"]).ok)
check("CI-7", "empty path list passes (a merge commit touches nothing of ours)",
      ci.separation([]).ok)
check("CI-7", "message names both offending tiers",
      "vault/" in ci.separation(["vault/a.md", "_meta/b.py"]).message
      and "_meta/" in ci.separation(["vault/a.md", "_meta/b.py"]).message)

# --- CI-8: commit grammar ---------------------------------------------------------------------
for _good in ("spec(ci): define the merge gate contract",
              "feat(scrape): harvest the watchlist",
              "fix(build): reject illegal domain names",
              "content(taxonomy): defer nine declarations",
              "eval(goldens): re-record after the router change",
              "chore(git): ignore runtime logs"):
    check("CI-8", "accepts %r" % _good[:28], ci.grammar(_good).ok, _good)
for _bad in ("added stuff",
             "Feat - add scrapper basic functinality",
             "feat: no scope",
             "feat(CI): uppercase scope",
             "wibble(ci): unknown type",
             "feat(ci):",
             ""):
    check("CI-8", "rejects %r" % _bad[:28], fails(ci.grammar(_bad)), _bad)
check("CI-8", "merge commits are exempt",
      ci.grammar("Merge branch 'main' into factory").ok)

# --- CI-9: eval sign-off ----------------------------------------------------------------------
_G = ["_meta/eval/baseline.eval.route.out"]
check("CI-9", "eval commit touching a golden without Signed-off-by fails",
      fails(ci.signoff("eval(goldens): re-record", "no trailer here", _G)))
check("CI-9", "…with Signed-off-by passes",
      ci.signoff("eval(goldens): re-record", "why\n\nSigned-off-by: Guy <g@example.com>", _G).ok)
check("CI-9", "editing a case bank ALSO needs a trailer (banks are blind and frozen)",
      fails(ci.signoff("eval(cases): add a trap", "", ["_meta/eval/cases300.jsonl"])))
check("CI-9", "…and passes with one",
      ci.signoff("eval(cases): add a trap", "Signed-off-by: Guy <g@example.com>",
                 ["_meta/eval/cases300.jsonl"]).ok)
check("CI-9", "eval commit touching neither needs no trailer",
      ci.signoff("eval(docs): explain the ratchet", "", ["_meta/eval/README.md"]).ok)
check("CI-9", "a non-eval commit touching a golden is out of scope for this clause",
      ci.signoff("chore(eval): rename", "", _G).ok)

# --- CI-10: artifacts, over changed paths only ------------------------------------------------
for _art in ("_meta/serve.out", "serve.err", "logs/run.log", "_meta/wikikb/x.log",
             "_meta/embeddings/index.npy", "_meta/tkg/store.jsonl",
             "graphify-out/graph.json", "vault/x.out"):
    check("CI-10", "rejects %s" % _art, fails(ci.artifacts([_art])), _art)
for _ok in ("_meta/eval/baseline.eval.out", "_meta/eval/baseline.eval.route.out",
            ".obsidian/graph.json", "vault/topics/x.md", "_meta/wikikb/ci/__init__.py"):
    check("CI-10", "allows %s" % _ok, ci.artifacts([_ok]).ok, _ok)
check("CI-10", "one bad path among good ones still fails",
      fails(ci.artifacts(["vault/topics/x.md", "serve.out", "Makefile"])))

# --- CI-12/CI-13/CI-14: the baseline ratchet --------------------------------------------------
_BASE = ("# Eval baseline\n\n- score: 72.5\n- date: 2026-08-09\n"
         "- model: claude-sonnet-5\n- goldens: abc1234\n")
_UNSET = "# Eval baseline\n\n- score: UNSET — first L1 run establishes it\n"
_REP_HI = "GRADE300 — 300 cases, 300 answered\n  fabrication      100/100 answered  PASS 80/100\n"
_REP_LO = "GRADE300 — 300 cases, 300 answered\n  fabrication      100/100 answered  PASS 60/100\n"

check("CI-12", "baseline parses score/date/model/goldens",
      ci.parse_baseline(_BASE) == {"score": 72.5, "date": "2026-08-09",
                                   "model": "claude-sonnet-5", "goldens": "abc1234"},
      str(ci.parse_baseline(_BASE)))
check("CI-12", "report score derives from the PASS tallies",
      abs(ci.parse_report(_REP_HI) - 80.0) < 1e-6, str(ci.parse_report(_REP_HI)))
check("CI-12", "a report with no PASS tally is unparseable, not zero",
      ci.parse_report("nothing here") is None)

check("CI-13", "at/above baseline passes", ci.ratchet(_BASE, _REP_HI).ok)
check("CI-13", "below baseline fails", fails(ci.ratchet(_BASE, _REP_LO)))
check("CI-13", "below baseline passes WITH a signed-off eval commit",
      ci.ratchet(_BASE, _REP_LO, signed_eval=True).ok)
check("CI-13", "failure message quotes both numbers",
      "60.0" in ci.ratchet(_BASE, _REP_LO).message and "72.5" in ci.ratchet(_BASE, _REP_LO).message)
check("CI-13", "exactly at baseline passes (ratchet, not strict improvement)",
      ci.ratchet("- score: 80.0\n", _REP_HI).ok)

check("CI-14", "UNSET accepts any score", ci.ratchet(_UNSET, _REP_LO).ok)
check("CI-14", "UNSET is distinguishable from a zero baseline",
      ci.parse_baseline(_UNSET)["score"] is None
      and ci.parse_baseline("- score: 0\n")["score"] == 0.0)

# --- CI-16: the quarantine is narrow ----------------------------------------------------------
_ONE = ("  PASS  something fine\n"
        "  FAIL  MCP-over-HTTP: handshake … — {'health_open': True, 'no_token_401': True, "
        "'bad_token_401': True, 'good_token_200': True, 'nonascii_401': True, "
        "'exception': \"RemoteDisconnected('Remote end closed connection without response')\"}\n"
        "84/85 checks passed\n")
_TWO = _ONE.replace("  PASS  something fine", "  FAIL  lint --strict is clean  — errors")
_OTHER = ("  FAIL  MCP-over-HTTP: handshake … — {'health_open': True, 'no_token_401': False}\n"
          "84/85 checks passed\n")
check("CI-16", "the recorded signature (sole failure) is quarantinable",
      ci.quarantinable(_ONE))
check("CI-16", "a second failure in the same run is NOT quarantinable",
      not ci.quarantinable(_TWO))
check("CI-16", "a different MCP failure (auth assertion false) is NOT quarantinable",
      not ci.quarantinable(_OTHER))
check("CI-16", "a fully green run is not 'quarantinable' (nothing to excuse)",
      not ci.quarantinable("  PASS  all good\n85/85 checks passed\n"))

# --- CI-17: range selection is event-aware -----------------------------------------------------
check("CI-17", "auto range on pull_request uses origin/<base>..HEAD",
      ci_main.resolve_range("auto", {"GITHUB_EVENT_NAME": "pull_request", "GITHUB_BASE_REF": "Gorlik"})
      == "origin/Gorlik..HEAD")
check("CI-17", "auto range on push uses before..sha",
      ci_main.resolve_range("auto", {"GITHUB_EVENT_NAME": "push", "GITHUB_EVENT_BEFORE": "a" * 40,
                                     "GITHUB_SHA": "b" * 40})
      == ("%s..%s" % ("a" * 40, "b" * 40)))
check("CI-17", "auto range on first push falls back to head~1..head",
      ci_main.resolve_range("auto", {"GITHUB_EVENT_NAME": "push", "GITHUB_EVENT_BEFORE": "0" * 40,
                                     "GITHUB_SHA": "b" * 40})
      == ("%s~1..%s" % ("b" * 40, "b" * 40)))
check("CI-17", "explicit ranges pass through unchanged",
      ci_main.resolve_range("origin/main..HEAD", {"GITHUB_EVENT_NAME": "push"}) == "origin/main..HEAD")

# --- CI-4: exit-code contract, over the real CLI ----------------------------------------------
def cli(*args, **kw):
    p = subprocess.run([PY, "-m", "wikikb.ci"] + list(args), capture_output=True, text=True,
                       cwd=META, env={**os.environ, "PYTHONPATH": META, **kw.pop("env", {})})
    return p.returncode, p.stdout + p.stderr


_rc, _o = cli("separation", "--paths", "vault/a.md", "_meta/b.py")
check("CI-4", "a failed check exits 1", _rc == 1, "rc=%d %s" % (_rc, _o[:120]))
_rc, _o = cli("separation", "--paths", "vault/a.md")
check("CI-4", "a passed check exits 0", _rc == 0, "rc=%d %s" % (_rc, _o[:120]))
_rc, _o = cli("no-such-check")
check("CI-4", "an unrunnable check exits 2, never 0 or 1", _rc == 2, "rc=%d %s" % (_rc, _o[:120]))
_rc, _o = cli("ratchet", "--baseline", "/nonexistent/BASELINE.md", "--report", "/nonexistent/r.txt")
check("CI-4", "missing input exits 2 (cannot check != check failed)", _rc == 2,
      "rc=%d %s" % (_rc, _o[:120]))

# --- CI-11: L1 refuses to pass without credentials --------------------------------------------
_rc, _o = cli("l1", env={"WIKI_LLM_API_KEY": "", "WIKI_LLM_MODEL": ""})
check("CI-11", "L1 without credentials says SKIPPED and exits 2, never 0",
      _rc == 2 and "SKIPPED: no credentials" in _o, "rc=%d %s" % (_rc, _o[:160]))

# --- CI-6: golden citation integrity, against the real vault ----------------------------------
from wikikb.ci import goldens as _gold                     # noqa: E402

_tokens = _gold.citation_tokens()
check("CI-6", "goldens are discovered (*.out + *.jsonl case banks, no goldens/ dir)",
      len(_gold.golden_files()) >= 5, "%d files" % len(_gold.golden_files()))
_v = _gold.verify()
check("CI-6", "every kb: citation in the goldens resolves today", _v.ok, _v.message[:300])
check("CI-6", "a corrupted citation is detected",
      fails(_gold.verify(extra=[("kb:definitely-not-a-real-note-xyz", "keycloak",
                                 "synthetic probe token")])))

# --- CI-3: the runners are thin ----------------------------------------------------------------
_yaml = []
for _f in (".woodpecker.yml", ".github/workflows/ci.yml"):
    _p = os.path.join(os.path.dirname(META), _f)
    _yaml.append((_f, open(_p, encoding="utf-8").read() if os.path.exists(_p) else None))
check("CI-3", "both runner files exist", all(t is not None for _, t in _yaml),
      str([f for f, t in _yaml if t is None]))
check("CI-3", "every runner command goes through `python3 -m wikikb`",
      all(t is None or all("wikikb" in ln for ln in t.splitlines()
                           if ln.strip().startswith("- python") or ln.strip().startswith("python3 "))
          for _, t in _yaml))

# --- CI-15: hooks call the same entrypoints ----------------------------------------------------
for _h in ("commit-msg", "pre-commit"):
    _p = os.path.join(META, "hooks", _h)
    _t = open(_p, encoding="utf-8").read() if os.path.exists(_p) else ""
    check("CI-15", "hook %s exists, is executable, and calls wikikb.ci" % _h,
          os.path.exists(_p) and os.access(_p, os.X_OK) and "wikikb.ci" in _t)

# --- spec/probe completeness -------------------------------------------------------------------
SPEC = os.path.join(META, "specs", "SPEC-ci.md")
import re                                                  # noqa: E402
_spec_clauses = set(re.findall(r"\*\*(CI-\d+)", open(SPEC, encoding="utf-8").read()))
# CI-1/CI-2/CI-5 are properties of the runner's composition, asserted by the L0 runner itself
# (it IS the three-layer split, it IS the build-then-status-check); they carry no pure function.
_STRUCTURAL = {"CI-1", "CI-2", "CI-5", "CI-17"}
check("spec", "every SPEC-ci clause has a probe assertion (or is structural)",
      not (_spec_clauses - seen_clauses - _STRUCTURAL),
      "unasserted: %s" % sorted(_spec_clauses - seen_clauses - _STRUCTURAL))
check("spec", "no probe references a clause the spec doesn't define",
      not (seen_clauses - _spec_clauses - {"spec"}),
      "orphan: %s" % sorted(seen_clauses - _spec_clauses - {"spec"}))

# --- report -------------------------------------------------------------------------------------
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
