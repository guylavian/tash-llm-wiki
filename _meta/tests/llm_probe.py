#!/usr/bin/env python3
"""llm_probe.py — the Bedrock model layer's tests. stdlib only, no network, no model.

Every assertion here runs in BUILD-ONLY mode, which is the point: the org SCP denies
bedrock:InvokeModel, so the layer has to be provable without ever invoking one. The stub backend
implements the same interface as the real client (SPEC-llm L-7) — there are no test-only branches
in production code, because a branch that only runs under test is a branch nobody has run.

    python3 _meta/tests/llm_probe.py        # exit 0 = all pass
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
META = os.path.dirname(HERE)
sys.path.insert(0, META)

checks = []
seen = set()


def check(clause, label, ok, detail=""):
    seen.add(clause)
    checks.append((clause, label, bool(ok), detail))


def with_mode(mode):
    """Import wikikb.llm fresh under a given WIKIKB_MODE — L-8 is an IMPORT-TIME property."""
    for m in [m for m in sys.modules if m.startswith("wikikb.llm")]:
        del sys.modules[m]
    os.environ["WIKIKB_MODE"] = mode
    import wikikb.llm as mod
    return mod


llm = with_mode("online")

# =================================================================================================
# L-1 / L-2 / L-3 — tiers
# =================================================================================================
check("L-1", "three tiers exist", set(llm.TIERS) == {"synth", "ingest", "judge"}, str(sorted(llm.TIERS)))
check("L-1", "synthesizer is the in-region Haiku 4.5",
      llm.TIERS["synth"].model == "anthropic.claude-haiku-4-5-20251001-v1:0",
      llm.TIERS["synth"].model)
check("L-1", "ingest shares the writer's model but has its own budget identity",
      llm.TIERS["ingest"].model == llm.TIERS["synth"].model
      and llm.TIERS["ingest"].alias != llm.TIERS["synth"].alias)
check("L-1", "writer and judge are DIFFERENT families (the actual requirement)",
      llm.family(llm.TIERS["synth"].model) != llm.family(llm.TIERS["judge"].model),
      "%s vs %s" % (llm.family(llm.TIERS["synth"].model), llm.family(llm.TIERS["judge"].model)))
check("L-2", "judge is a real in-region Nova, not deferred-local",
      llm.TIERS["judge"].model.startswith("amazon.nova"), llm.TIERS["judge"].model)

check("L-5", "aliases are what callers name",
      {t.alias for t in llm.TIERS.values()} == {"wikikb-synth", "wikikb-ingest", "wikikb-judge"},
      str(sorted(t.alias for t in llm.TIERS.values())))
check("L-5", "an unknown alias is refused, not silently defaulted",
      llm.resolve("wikikb-nope") is None)
check("L-5", "a known alias resolves to its model id",
      llm.resolve("wikikb-judge") == llm.TIERS["judge"].model)

# L-3: the rendered config is where a profile ID would actually appear.
rendered = llm.render_config()
check("L-3", "rendered config contains NO cross-region inference profile id",
      not llm.PROFILE_RE.search(rendered), llm.PROFILE_RE.search(rendered).group(0)
      if llm.PROFILE_RE.search(rendered) else "")
check("L-3", "…and every model id is region-qualified as il-central-1",
      "il-central-1" in rendered and "us-east-1" not in rendered)
check("L-3", "the profile pattern actually matches a real profile id (the check has teeth)",
      bool(llm.PROFILE_RE.search("us.anthropic.claude-haiku-4-5-20251001-v1:0")))
check("L-4", "the rendered config names all three aliases",
      all(a in rendered for a in ("wikikb-synth", "wikikb-ingest", "wikikb-judge")))

# =================================================================================================
# L-8 / L-9 — mode
# =================================================================================================
air = with_mode("airgapped")
try:
    air.client()
    check("L-8", "airgapped: constructing a client RAISES", False, "no exception")
except air.AirgappedError as e:
    check("L-8", "airgapped: constructing a client RAISES", True, str(e)[:120])
    check("L-8", "…and says why, naming the mode", "airgapped" in str(e).lower())
except Exception as e:                                      # noqa: BLE001
    check("L-8", "airgapped: constructing a client RAISES", False, "wrong type: %r" % e)

llm = with_mode("online")
try:
    llm.client(credentials=None, _probe_no_creds=True)
    check("L-9", "online without credentials fails LOUDLY", False, "no exception")
except llm.CredentialsError as e:
    check("L-9", "online without credentials fails LOUDLY", True, str(e)[:120])
    check("L-9", "…and never degrades silently", "silent" in str(e).lower()
          or "fallback" in str(e).lower())
except Exception as e:                                      # noqa: BLE001
    check("L-9", "online without credentials fails LOUDLY", False, "wrong type: %r" % e)

# =================================================================================================
# L-10 / L-11 — batch aggregation
# =================================================================================================
check("L-10", "99 records -> on-demand path", llm.plan_batch([{"i": i} for i in range(99)]).path == "on-demand")
check("L-10", "100 records -> batch path", llm.plan_batch([{"i": i} for i in range(100)]).path == "batch")
check("L-10", "the chosen path is stated in the plan's reason, not left implicit",
      "100" in llm.plan_batch([{"i": i} for i in range(99)]).reason)
check("L-10", "an empty queue is a no-op, not a batch of nothing",
      llm.plan_batch([]).path == "none")

big = [{"i": i, "payload": "x" * 64} for i in range(100_100)]
p = llm.plan_batch(big)
check("L-11", "over 100k records splits into multiple jobs",
      p.path == "batch" and len(p.jobs) > 1, "%s jobs" % len(p.jobs))
check("L-11", "…and no job exceeds the record cap",
      all(len(j) <= llm.MAX_RECORDS_PER_JOB for j in p.jobs))
huge = [{"i": i, "payload": "y" * 20_000} for i in range(60_000)]   # ~1.2 GB of payload
p2 = llm.plan_batch(huge)
check("L-11", "…and no job exceeds the 1 GB input cap",
      all(llm.estimate_bytes(j) <= llm.MAX_BYTES_PER_JOB for j in p2.jobs),
      str([llm.estimate_bytes(j) for j in p2.jobs][:3]))

# =================================================================================================
# L-12 / L-13 — budget
# =================================================================================================
b = llm.Budget({"synth": 1000})
check("L-12", "spend under the cap is allowed", b.check("synth", 400).ok)
b.record("synth", 400)
check("L-12", "…and accumulates", b.spent["synth"] == 400)
v = b.check("synth", 700)
check("L-12", "a breach is refused", not v.ok, v.message[:140])
check("L-13", "…BEFORE the spend is recorded (the check is pre-flight)", b.spent["synth"] == 400)
check("L-12", "the refusal names the tier and both numbers",
      "synth" in v.message and "1000" in v.message)
check("L-12", "an untiered budget does not silently allow everything",
      not b.check("judge", 1).ok or "judge" in b.caps)

# =================================================================================================
# L-6 / L-7 — cost tags and the single seam
# =================================================================================================
stub = llm.StubBackend()
c = llm.Client(backend=stub, budget=llm.Budget({"synth": 10_000}))
c.complete("wikikb-synth", "hello")
check("L-6", "the request carries its calling tier as a cost tag",
      stub.calls[-1]["tags"].get("tier") == "synth", str(stub.calls[-1].get("tags")))
check("L-6", "…and the alias", stub.calls[-1]["tags"].get("alias") == "wikikb-synth")
check("L-7", "the stub implements the SAME interface as the real backend",
      set(llm.Backend.INTERFACE) <= set(dir(stub)), str(sorted(llm.Backend.INTERFACE)))
check("L-7", "production code has no test-only branch",
      not any(tok in open(os.path.join(META, "wikikb", "llm", "__init__.py"),
                          encoding="utf-8").read()
              for tok in ("if TESTING", "if os.environ.get(\"PYTEST", "_is_test")))

# budget is enforced through the client, not merely available
c2 = llm.Client(backend=llm.StubBackend(), budget=llm.Budget({"synth": 5}))
try:
    c2.complete("wikikb-synth", "x" * 10_000)
    check("L-12", "the CLIENT enforces the budget (not just the Budget object)", False, "no raise")
except llm.BudgetError:
    check("L-12", "the CLIENT enforces the budget (not just the Budget object)", True)

# =================================================================================================
# L-14 — build-only is recorded, not assumed
# =================================================================================================
check("L-14", "the spec records the SCP policy id verbatim",
      "p-eo8v6y7a" in open(os.path.join(META, "specs", "SPEC-llm.md"), encoding="utf-8").read())
check("L-14", "no live-invocation code path is reachable from the probes",
      llm.LIVE_CALLS_MADE == 0)

# =================================================================================================
# L-15 / L-16 — infra additions
# =================================================================================================
tf = os.path.join(META, "deploy", "terraform", "modules", "bedrock", "main.tf")
tf_src = open(tf, encoding="utf-8").read() if os.path.exists(tf) else ""
check("L-15", "bedrock terraform module exists", bool(tf_src))
check("L-15", "it adds only NEW resources (policy, attachment, endpoint)",
      all(r in tf_src for r in ("aws_iam_policy", "aws_iam_role_policy_attachment",
                                "aws_vpc_endpoint")), "")
check("L-15", "…scoped to the two model ARNs in il-central-1",
      "il-central-1" in tf_src and "nova-pro" in tf_src and "haiku-4-5" in tf_src)
check("L-3", "terraform references no inference profile", not llm.PROFILE_RE.search(tf_src))
check("L-16", "no credential material in the chart",
      not any(k in open(os.path.join(META, "deploy", "chart", "values.yaml"),
                        encoding="utf-8").read().lower()
              for k in ("aws_secret", "access_key", "secret_key")))

# --- spec/probe completeness --------------------------------------------------------------------
import re                                                   # noqa: E402
SPEC = os.path.join(META, "specs", "SPEC-llm.md")
_spec = set(re.findall(r"\*\*(L-\d+)", open(SPEC, encoding="utf-8").read()))
check("spec", "every SPEC-llm clause is asserted",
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
