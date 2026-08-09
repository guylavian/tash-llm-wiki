# SPEC-llm — the model layer on Bedrock

Status: adopted 2026-08-09 · Phase 3 · branch `factory` · **BUILD-ONLY** (see L-14)
Clause IDs are `L-n`; `_meta/tests/llm_probe.py` asserts each one.

Everything here is built to the wall and stops at it. The org SCP denies `bedrock:InvokeModel`,
so no clause below has been exercised against a live model — and none of them pretend to have
been. The seam that would fake it (a test-only branch in production code) is specifically
forbidden by L-7.

---

## 1. Tiers

**L-1 (three roles, two families).** The requirement is **family separation between writer and
judge**. A judge from the same family as the writer shares its blind spots and rates its own
failure modes as fine.

| Role | Model | Alias |
|---|---|---|
| synthesizer | `anthropic.claude-haiku-4-5-20251001-v1:0` | `wikikb-synth` |
| ingest / tagging | `anthropic.claude-haiku-4-5-20251001-v1:0` | `wikikb-ingest` |
| judge | `amazon.nova-pro-v1:0` | `wikikb-judge` |

**writer == ingest is acceptable** — same model, different prompt and a separate budget identity,
so their spend is attributable and their prompts evolve independently. **writer == judge is
not**, at any budget.

**L-2 (the judge tier is real, not deferred).** Verified in-region on 2026-08-09:
`amazon.nova-pro-v1:0`, `nova-lite`, `nova-micro`, `nova-2-lite`. The brief's `deferred-local`
fallback is therefore unused. `nova-pro` over `nova-lite` because a judge that misses real
failures is worse than no judge; swap to `nova-lite` if judge spend dominates.

**L-3 (no cross-region inference profiles, ever).** Data residency. A profile ID routes inference
to another region, and it is one string that looks like a model id. Nothing in the config or the
code may contain one; `llm_probe` asserts it on the *rendered* config, because the config is
where a profile id would actually appear.

> **RECORDED DISCREPANCY.** The phase brief states as fixed input that the region carries "Haiku
> 4.5 only". It does not: `list-foundation-models --by-provider anthropic --region il-central-1`
> also returns `claude-sonnet-5`, `claude-opus-5`, `claude-fable-5`, `opus-4-8/4-7/4-6/4-5` and
> `sonnet-4-6/4-5`. This spec implements the brief's stated choice, and flags the fact so the
> synthesizer tier can be reconsidered deliberately rather than by default.

---

## 2. The gateway

**L-4 (one door).** Every call goes through LiteLLM via `wikikb.llm`. Application code imports
`wikikb.llm` and never `boto3` or `litellm` directly. One config file owns the aliases, so
changing a tier's model is a config edit rather than a search across callers.

**L-5 (aliases, not model ids, at the call site).** Callers ask for `wikikb-synth`; they do not
know which model that is. This is what makes L-1's tier table a decision that can change.

**L-6 (cost tags per caller).** Every request carries the calling tier, so spend is attributable
after the fact rather than a single monthly number nobody can decompose.

**L-7 (one seam).** The stub backend used by the probes implements the *same interface* as the
real client. There are no test-only branches in production code: a branch that only runs under
test is a branch nobody has run in production.

---

## 3. Mode

**L-8 (airgapped makes a client impossible).** Under `WIKIKB_MODE=airgapped`, constructing a
client **raises** — at the client factory, not at first use. "Configured but unused" is one
refactor away from "configured and used"; the sealed posture has to be structural.

**L-9 (online without credentials fails loudly at first call).** Never a silent fallback to a
degraded answer. A gateway that quietly stops calling the model produces text that looks
synthesized and isn't.

---

## 4. Batch

**L-10 (aggregate, with an automatic floor).** Nightly work aggregates into one batch job. The
Bedrock batch API requires **≥ 100 records**; below that the aggregator falls back to on-demand
automatically and **logs which path ran**. Silence about the path taken makes a cost surprise
unattributable.

**L-11 (client-side caps).** 1 GB input file, 100k records per job, enforced before submission.
Discovering a quota by having a job rejected wastes the aggregation window.

---

## 5. Budget

**L-12 (per-tier caps, hard fail).** Each tier carries a per-run token budget; a breach fails the
run rather than truncating the work. Spent totals go in the run report per tier.

**L-13 (the budget is checked before the call, not after).** After is an accounting record of an
overspend that already happened.

---

## 6. Build-only

**L-14 (the wall is recorded, never faked).** Mode is selected by running the smoke, not by
assumption. Observed 2026-08-09:

```
AccessDeniedException ... not authorized to perform: bedrock:InvokeModel
  ... explicit deny in a service control policy:
  arn:aws:organizations::941377150311:policy/o-1vexp54m1t/service_control_policy/p-eo8v6y7a
```

So this phase is **BUILD-ONLY**: every clause above is implemented and probed against the stub;
no live invocation has occurred; the cutover eval is a recorded SKIP with the exact command to
run on clearance. When the exception lands, the eval runs and the L2 ratchet decides the cutover
— nothing here presumes its outcome.

---

## 7. Infrastructure

**L-15 (additive resources only).** An `aws_iam_policy` granting `bedrock:InvokeModel` and
`CreateModelInvocationJob` on the two model ARNs in `il-central-1`, plus an
`aws_iam_role_policy_attachment` onto the existing IRSA role, plus the Bedrock VPC endpoint. All
three are *new* resources, so the plan stays create-only. Any plan line showing `change` or
`destroy` stops the work and is handed to the operator.

**L-16 (IRSA, no keys).** The chart carries mode and aliases. No credential material: the pod
assumes its role. A key in a chart is a key in git.
