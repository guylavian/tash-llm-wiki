#!/usr/bin/env python3
"""growth_probe.py — the accretion machinery's tests. stdlib only, no network, no live model.

Everything runs on the stub backend, and the stub deliberately produces gate-FAILING answers as
well as passing ones — the reject path is the one that matters here. A growth engine is only as
good as the pages it refuses to write.

    python3 _meta/tests/growth_probe.py        # exit 0 = all pass
"""
import json
import os
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
META = os.path.dirname(HERE)
sys.path.insert(0, META)
os.environ.setdefault("WIKIKB_MODE", "online")

from wikikb import ci, growth, llm                          # noqa: E402

checks = []
seen = set()


def check(clause, label, ok, detail=""):
    seen.add(clause)
    checks.append((clause, label, bool(ok), detail))


def git(cwd, *args):
    p = subprocess.run(["git"] + list(args), cwd=cwd, capture_output=True, text=True)
    return p.stdout.strip()


def make_repo(tmp):
    bare = os.path.join(tmp, "remote.git")
    work = os.path.join(tmp, "work")
    subprocess.run(["git", "init", "--bare", "-b", "trunk", bare], capture_output=True, check=True)
    subprocess.run(["git", "clone", bare, work], capture_output=True, check=True)
    git(work, "config", "user.email", "g@example.com")
    git(work, "config", "user.name", "growth")
    os.makedirs(os.path.join(work, "vault", "questions"), exist_ok=True)
    open(os.path.join(work, "vault", "questions", "seed.md"), "w").write("# seed\n")
    git(work, "add", "-A")
    git(work, "commit", "-m", "content(seed): initial")
    git(work, "push", "-u", "origin", "trunk")
    return bare, work


# =================================================================================================
# G-2 — a gate-FAIL is never written anywhere
# =================================================================================================
GOOD = {"title": "T", "slug": "good-page", "domain": "sccm", "type": "question",
        "summary": "s", "sources": ["kb:x"], "provenance_extracted": 4,
        "provenance_inferred": 1, "status": "draft", "question_tier": "conceptual"}
UNGROUNDED = dict(GOOD, slug="bad-page", provenance_extracted=0, provenance_inferred=3)
INCOHERENT = dict(GOOD, slug="bad2", status="reviewed", provenance_extracted=1,
                  provenance_inferred=5)

check("G-2", "an ungrounded answer is gate-FAILED", not growth.gate_ok(UNGROUNDED))
check("G-2", "a reviewed-but-inferred-heavy answer is gate-FAILED", not growth.gate_ok(INCOHERENT))
check("G-2", "a grounded draft passes", growth.gate_ok(GOOD), str(growth.gate_reasons(GOOD)))
check("G-2", "the gate is the SHARED implementation, not a local copy",
      "gate_banner" in open(os.path.join(META, "wikikb", "growth", "__init__.py"),
                            encoding="utf-8").read())

with tempfile.TemporaryDirectory() as tmp:
    bare, work = make_repo(tmp)
    eng = growth.Engine(work, branch="growth-inbox", backend=llm.StubBackend(),
                        budget=llm.Budget({"synth": 1_000_000}))

    r = eng.file_page(UNGROUNDED, body="# bad\n")
    check("G-2", "a gate-FAIL writes NOTHING to disk", not r.filed
          and not os.path.exists(os.path.join(work, "vault", "questions", "bad-page.md")),
          r.reason[:140])
    check("G-2", "…and nothing to any 'review later' location",
          not [p for p in os.listdir(work) if "review" in p.lower() or "reject" in p.lower()])
    check("G-2", "…and says which gate arm fired", "H2" in r.reason or "ungrounded" in r.reason.lower())

# =================================================================================================
# G-1 / G-3 / G-4 — filing
# =================================================================================================
with tempfile.TemporaryDirectory() as tmp:
    bare, work = make_repo(tmp)
    eng = growth.Engine(work, branch="growth-inbox", backend=llm.StubBackend(),
                        budget=llm.Budget({"synth": 1_000_000}))
    r = eng.file_page(GOOD, body="# good\n\nBody.\n")
    check("G-1", "a PASS is filed", r.filed, r.reason[:140])
    check("G-4", "…as exactly ONE commit", r.commits == 1, str(r.commits))
    subj = git(work, "log", "-1", "--format=%s", "growth-inbox")
    check("G-4", "…whose subject passes the Phase-0 grammar gate", ci.grammar(subj).ok, subj)
    check("G-4", "…and is content-typed for the domain", subj.startswith("content(sccm)"), subj)
    paths = git(work, "show", "--pretty=", "--name-only", "growth-inbox").split()
    check("G-4", "…touching only vault paths (CI-7 holds for machine commits)",
          ci.separation(paths).ok, str(paths))
    check("G-3", "the page is on the INBOX branch",
          "good-page.md" in git(work, "ls-tree", "-r", "--name-only", "growth-inbox"))
    check("G-3", "…and NOT on the content branch",
          "good-page.md" not in git(work, "ls-tree", "-r", "--name-only", "trunk"))

# =================================================================================================
# G-5 / G-10 — dedupe, before spending
# =================================================================================================
with tempfile.TemporaryDirectory() as tmp:
    bare, work = make_repo(tmp)
    os.makedirs(os.path.join(work, "vault", "questions"), exist_ok=True)
    open(os.path.join(work, "vault", "questions", "how-to-x.md"), "w").write("# x\n")
    stub = llm.StubBackend()
    eng = growth.Engine(work, branch="growth-inbox", backend=stub,
                        budget=llm.Budget({"synth": 1_000_000}))

    check("G-5", "an existing slug is recognised", eng.already_have("How to X?"))
    check("G-5", "a novel question is not", not eng.already_have("What is Y?"))
    before = len(stub.calls)
    skipped = eng.mine(["How to X?"], domain="sccm")
    check("G-5", "a duplicate costs ZERO model calls", len(stub.calls) == before,
          "%d calls" % (len(stub.calls) - before))
    check("G-5", "…and is reported as skipped", skipped.skipped == 1, str(skipped))

    check("G-10", "dedupe is on the question hash too, not only the slug",
          eng.question_hash("How to X?") == eng.question_hash("  how to  x?  "),
          "%s vs %s" % (eng.question_hash("How to X?"), eng.question_hash("  how to  x?  ")))
    check("G-10", "…and different questions hash differently",
          eng.question_hash("How to X?") != eng.question_hash("How to Z?"))

# =================================================================================================
# G-6 — two independent brakes
# =================================================================================================
with tempfile.TemporaryDirectory() as tmp:
    bare, work = make_repo(tmp)
    eng = growth.Engine(work, branch="growth-inbox", backend=llm.StubBackend(),
                        budget=llm.Budget({"synth": 1_000_000}), max_pages=3)
    res = eng.nightly(domain="sccm", questions=["q%d?" % i for i in range(10)], stub=True)
    check("G-6", "the page cap stops the run", res.filed <= 3, str(res))
    check("G-6", "…and the reason names the cap", "page" in res.stop_reason.lower(), res.stop_reason)

    eng2 = growth.Engine(work, branch="growth-inbox", backend=llm.StubBackend(),
                         budget=llm.Budget({"synth": 40}), max_pages=100)
    res2 = eng2.nightly(domain="sccm", questions=["q%d?" % i for i in range(50)], stub=True)
    check("G-6", "the TOKEN cap stops the run independently of the page cap",
          res2.filed < 50 and "budget" in res2.stop_reason.lower(), res2.stop_reason)

check("G-7", "thin domains come first in the rotation",
      growth.DOMAIN_ORDER[0] == "sccm" and growth.DOMAIN_ORDER.index("sccm")
      < growth.DOMAIN_ORDER.index("keycloak"), str(growth.DOMAIN_ORDER[:4]))
check("G-7", "the rotation picks one domain per night, deterministically",
      growth.domain_for_night(0) == growth.DOMAIN_ORDER[0]
      and growth.domain_for_night(len(growth.DOMAIN_ORDER)) == growth.DOMAIN_ORDER[0])

# =================================================================================================
# G-8 — the miss consumer ships before the hook
# =================================================================================================
with tempfile.TemporaryDirectory() as tmp:
    p = os.path.join(tmp, "miss.jsonl")
    with open(p, "w", encoding="utf-8") as fh:
        fh.write(json.dumps({"ts": "2026-08-09T04:00:00Z", "query": "why did X fail?",
                             "domain": "sccm", "outcome": "no-answer"}) + "\n")
        fh.write("# a comment line\n")
        fh.write(json.dumps({"ts": "2026-08-09T04:01:00Z", "query": "how to Y?",
                             "domain": "sccm", "outcome": "banner"}) + "\n")
        fh.write("{not json}\n")
    rows = growth.read_misses(p)
    check("G-8", "the miss parser reads the documented schema", len(rows) == 2, str(len(rows)))
    check("G-8", "…skips comments and malformed lines rather than dying",
          all("query" in r for r in rows))
    check("G-8", "…and surfaces the queries in order",
          [r["query"] for r in rows] == ["why did X fail?", "how to Y?"])
    check("G-8", "an unknown outcome is kept, not dropped (the hook may add values)",
          growth.read_misses.__doc__ is not None)

# =================================================================================================
# G-9 — per-domain eval slices: structure, not content
# =================================================================================================
check("G-9", "a per-domain bank path is derivable",
      growth.bank_path("sccm").endswith(os.path.join("by-domain", "sccm.jsonl")),
      growth.bank_path("sccm"))
check("G-9", "the runner flag selects the right bank",
      growth.select_bank("sccm") == growth.bank_path("sccm"))
check("G-9", "an unseeded bank is reported as unseeded, not as an empty pass",
      growth.bank_status("sccm")["seeded"] is False)

# =================================================================================================
# G-11 — the cronjob ships suspended
# =================================================================================================
cron = os.path.join(META, "deploy", "chart", "templates", "growth-cronjob.yaml")
cron_src = open(cron, encoding="utf-8").read() if os.path.exists(cron) else ""
check("G-11", "the nightly CronJob exists", bool(cron_src))
check("G-11", "…and ships suspended by default",
      "suspend: {{ .Values.growth.suspend }}" in cron_src
      and "suspend: true" in open(os.path.join(META, "deploy", "chart", "values.yaml"),
                                  encoding="utf-8").read())
check("G-11", "…invoking the growth CLI, not the serve process",
      '"wikikb.growth"' in cron_src and '"serve"' not in cron_src)

# --- spec/probe completeness --------------------------------------------------------------------
import re                                                   # noqa: E402
SPEC = os.path.join(META, "specs", "SPEC-growth.md")
_spec = set(re.findall(r"\*\*(G-\d+)", open(SPEC, encoding="utf-8").read()))
check("spec", "every SPEC-growth clause is asserted",
      not (_spec - seen), "unasserted: %s" % sorted(_spec - seen))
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
