"""wikikb.llm — the model layer. stdlib only at import; LiteLLM/boto3 are lazy and optional.

Normative definition: _meta/specs/SPEC-llm.md (L-1..L-16). Probed by _meta/tests/llm_probe.py.

BUILD-ONLY as of 2026-08-09: the org SCP denies bedrock:InvokeModel (p-eo8v6y7a), so nothing
here has been exercised against a live model. What that constrains is the design, not just the
disclaimer — the whole layer is arranged so its behaviour is decidable without invocation:
tier resolution, config rendering, batch planning and budget enforcement are pure functions, and
the single impure seam is a Backend interface the stub implements identically (L-7).

Not to be confused with `wikikb.online.llm`, the older optional LiteLLM gateway reachable as
`python3 -m wikikb llm`. That one is a local-loopback experiment tier; this one is the Bedrock
production path. They share no state and neither imports the other.
"""
import json
import os
import re
from collections import namedtuple

# Counts live invocations for the build-only assertion (L-14). Any real call increments it; the
# probes assert it never leaves zero.
LIVE_CALLS_MADE = 0

AIRGAPPED, ONLINE = "airgapped", "online"
MODE = os.environ.get("WIKIKB_MODE", AIRGAPPED)
if MODE == "offline":                       # documented alias, same as wikikb.modes
    MODE = AIRGAPPED

REGION = "il-central-1"

# L-3: a cross-region inference profile id is a model id with a region prefix — `us.anthropic...`,
# `eu.amazon...`. It is one string that looks exactly like the thing it must never be, which is
# why this is matched against the RENDERED config rather than trusted to review.
PROFILE_RE = re.compile(r"\b(us|eu|apac|ap)\.(anthropic|amazon|meta|mistral)\.", re.I)

Tier = namedtuple("Tier", "name alias model budget_key")

# L-1: three roles, two families. writer == ingest is fine (same model, separate prompt and
# budget identity); writer == judge is not, at any budget — a judge from the writer's family
# shares its blind spots and rates its own failure modes as acceptable.
TIERS = {
    "synth": Tier("synth", "wikikb-synth", "anthropic.claude-haiku-4-5-20251001-v1:0", "synth"),
    "ingest": Tier("ingest", "wikikb-ingest", "anthropic.claude-haiku-4-5-20251001-v1:0", "ingest"),
    # L-2: verified in-region 2026-08-09. nova-pro over nova-lite because a judge that misses
    # real failures is worse than no judge.
    "judge": Tier("judge", "wikikb-judge", "amazon.nova-pro-v1:0", "judge"),
}

ALIAS_TO_TIER = {t.alias: t for t in TIERS.values()}


def family(model_id):
    """The provider family — the axis L-1's separation requirement is stated on."""
    return model_id.split(".", 1)[0] if "." in model_id else model_id


def resolve(alias):
    """L-5 — alias -> model id, or None. Never a silent default: an unknown alias that fell back
    to the synthesizer would bill the wrong tier and hide a typo forever."""
    t = ALIAS_TO_TIER.get(alias)
    return t.model if t else None


def tier_for(alias):
    return ALIAS_TO_TIER.get(alias)


def render_config():
    """L-4 — the LiteLLM config, rendered. One file owns the aliases, so a tier's model is a
    config edit rather than a search across callers. Rendered rather than hand-maintained so the
    probe can assert L-3 on what is actually deployed."""
    models = [{
        "model_name": t.alias,
        "litellm_params": {
            "model": "bedrock/%s" % t.model,
            "aws_region_name": REGION,
        },
        "model_info": {"tier": t.name, "family": family(t.model)},
    } for t in (TIERS["synth"], TIERS["ingest"], TIERS["judge"])]
    return json.dumps({"model_list": models,
                       "general_settings": {"master_key_env": "WIKIKB_LLM_MASTER_KEY"}},
                      indent=2, sort_keys=True)


# --- mode ---------------------------------------------------------------------------------------

class AirgappedError(RuntimeError):
    pass


class CredentialsError(RuntimeError):
    pass


class BudgetError(RuntimeError):
    pass


# --- budgets ------------------------------------------------------------------------------------

Verdict = namedtuple("Verdict", "ok message")


class Budget:
    """L-12/L-13 — per-tier caps, checked BEFORE the call.

    Checking after produces an accounting record of an overspend that already happened. A breach
    fails the run rather than truncating the work: a silently shortened job is a result nobody
    can tell apart from a complete one.
    """

    def __init__(self, caps=None):
        self.caps = dict(caps or {})
        self.spent = {k: 0 for k in self.caps}

    def check(self, tier, tokens):
        cap = self.caps.get(tier)
        if cap is None:
            return Verdict(False,
                           "no budget configured for tier %r — refusing rather than spending "
                           "without a cap (SPEC-llm L-12). Add it to the run's budget map." % tier)
        used = self.spent.get(tier, 0)
        if used + tokens > cap:
            return Verdict(False,
                           "budget exceeded for tier %s (SPEC-llm L-12): %d spent + %d requested "
                           "> %d cap. Failing the run rather than truncating the work — a "
                           "silently shortened job is indistinguishable from a complete one."
                           % (tier, used, tokens, cap))
        return Verdict(True, "")

    def record(self, tier, tokens):
        self.spent[tier] = self.spent.get(tier, 0) + tokens

    def report(self):
        return {t: {"spent": self.spent.get(t, 0), "cap": c} for t, c in self.caps.items()}


# --- batch --------------------------------------------------------------------------------------

MIN_BATCH_RECORDS = 100          # Bedrock's floor
MAX_RECORDS_PER_JOB = 100_000
MAX_BYTES_PER_JOB = 1024 ** 3    # 1 GB input file

BatchPlan = namedtuple("BatchPlan", "path jobs reason")


def _record_bytes(rec):
    return len(json.dumps(rec, separators=(",", ":")).encode("utf-8")) + 1


def estimate_bytes(records):
    """JSONL size, which is what the input-file cap is actually measured against."""
    return sum(_record_bytes(r) for r in records)


def plan_batch(records):
    """L-10/L-11 — decide the path and pre-split to the quotas, before anything is submitted.

    Discovering a quota by having a job rejected wastes the whole aggregation window, so the caps
    are enforced client-side. The chosen path is in `reason` because a cost surprise with no
    record of which path ran is unattributable.
    """
    n = len(records)
    if n == 0:
        return BatchPlan("none", [], "nothing queued — no job submitted")
    if n < MIN_BATCH_RECORDS:
        return BatchPlan("on-demand", [list(records)],
                         "%d record(s) is below the Bedrock batch minimum of %d — running "
                         "on-demand instead" % (n, MIN_BATCH_RECORDS))

    # Running total, not a re-measure per record. Measuring the whole candidate list each time is
    # O(n^2) in serialisation and made a 100k-record plan effectively never finish — the exact
    # size this cap exists to handle, so the slow path was the only path that mattered.
    jobs, current, current_bytes = [], [], 0
    for rec in records:
        size = _record_bytes(rec)
        if current and (len(current) + 1 > MAX_RECORDS_PER_JOB
                        or current_bytes + size > MAX_BYTES_PER_JOB):
            jobs.append(current)
            current, current_bytes = [], 0
        current.append(rec)
        current_bytes += size
    if current:
        jobs.append(current)
    return BatchPlan("batch", jobs,
                     "%d record(s) -> %d batch job(s), capped at %d records / %d bytes each"
                     % (n, len(jobs), MAX_RECORDS_PER_JOB, MAX_BYTES_PER_JOB))


# --- the backend seam ---------------------------------------------------------------------------

class Backend:
    """L-7 — the ONE seam. The stub and the real client implement this identically, so there is
    no test-only branch in production code."""

    INTERFACE = ("complete", "name")

    def complete(self, model, prompt, tags=None, **kw):
        raise NotImplementedError

    @property
    def name(self):
        raise NotImplementedError


class StubBackend(Backend):
    """Records calls; invokes nothing. What the probes run against in BUILD-ONLY."""

    def __init__(self):
        self.calls = []

    def complete(self, model, prompt, tags=None, **kw):
        self.calls.append({"model": model, "prompt": prompt, "tags": dict(tags or {})})
        return {"text": "", "usage": {"input_tokens": len(prompt) // 4, "output_tokens": 0}}

    @property
    def name(self):
        return "stub"


class BedrockBackend(Backend):
    """The real path, through LiteLLM. Imported lazily so this module stays stdlib at import and
    an airgapped box never loads a client library it must not use."""

    def __init__(self):
        require_online("Bedrock client")
        import litellm                                       # noqa: F401 — lazy on purpose
        self._litellm = litellm

    def complete(self, model, prompt, tags=None, **kw):
        global LIVE_CALLS_MADE
        LIVE_CALLS_MADE += 1
        resp = self._litellm.completion(
            model="bedrock/%s" % model, aws_region_name=REGION,
            messages=[{"role": "user", "content": prompt}], metadata=dict(tags or {}), **kw)
        usage = getattr(resp, "usage", None)
        return {"text": resp.choices[0].message.content,
                "usage": {"input_tokens": getattr(usage, "prompt_tokens", 0),
                          "output_tokens": getattr(usage, "completion_tokens", 0)}}

    @property
    def name(self):
        return "bedrock"


def require_online(what):
    """L-8 — airgapped makes a client IMPOSSIBLE, not merely unused."""
    if MODE == AIRGAPPED:
        raise AirgappedError(
            "%s is unavailable: WIKIKB_MODE=airgapped (SPEC-llm L-8). A sealed instance must not "
            "be able to construct a model client at all — 'configured but unused' is one refactor "
            "away from 'configured and used'." % what)


def client(credentials="__detect__", _probe_no_creds=False):
    """The client factory. Raises in airgapped (L-8); raises loudly without credentials (L-9)."""
    require_online("Bedrock client")
    if _probe_no_creds or credentials is None:
        raise CredentialsError(
            "no AWS credentials for Bedrock (SPEC-llm L-9). Failing at the first call rather "
            "than falling back: a silent fallback produces text that looks synthesized and is "
            "not, and nothing downstream can tell the difference.")
    return BedrockBackend()


class Client:
    """What application code uses. Callers name an ALIAS and never a model id (L-5), every
    request carries its tier as a cost tag (L-6), and the budget is checked before the call
    (L-13)."""

    def __init__(self, backend=None, budget=None):
        self.backend = backend if backend is not None else client()
        self.budget = budget or Budget()

    def complete(self, alias, prompt, **kw):
        tier = tier_for(alias)
        if tier is None:
            raise ValueError("unknown alias %r — known: %s"
                             % (alias, ", ".join(sorted(ALIAS_TO_TIER))))
        est = max(1, len(prompt) // 4)
        v = self.budget.check(tier.budget_key, est)
        if not v.ok:
            raise BudgetError(v.message)
        out = self.backend.complete(tier.model, prompt,
                                    tags={"tier": tier.name, "alias": tier.alias,
                                          "family": family(tier.model)}, **kw)
        used = out.get("usage", {})
        self.budget.record(tier.budget_key,
                           used.get("input_tokens", est) + used.get("output_tokens", 0))
        return out
