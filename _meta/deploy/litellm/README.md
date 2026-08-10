# The model layer — operating notes

Contract: `_meta/specs/SPEC-llm.md`. Probe: `_meta/tests/llm_probe.py`.
Status as of 2026-08-09: **BUILD-ONLY.** Nothing here has invoked a model.

## The wall, verbatim

```console
$ aws bedrock-runtime converse --region il-central-1 \
    --model-id anthropic.claude-haiku-4-5-20251001-v1:0 \
    --messages '[{"role":"user","content":[{"text":"ping"}]}]'

An error occurred (AccessDeniedException) when calling the Converse operation:
User: arn:aws:sts::922384915313:assumed-role/AWSReservedSSO_Workload-Admin-PS_.../GLavian15@horizon285.com
is not authorized to perform: bedrock:InvokeModel on resource:
arn:aws:bedrock:il-central-1::foundation-model/anthropic.claude-haiku-4-5-20251001-v1:0
with an explicit deny in a service control policy:
arn:aws:organizations::941377150311:policy/o-1vexp54m1t/service_control_policy/p-eo8v6y7a
```

Mode was selected by running this, not by assuming it (L-14).

## SKIPPED: the cutover eval

The 300-trap eval against Haiku 4.5 through the gateway **has not run**. On SCP clearance:

```sh
export PYTHONPATH=_meta WIKIKB_MODE=online
python3 -m wikikb.ci l1 | tee /tmp/eval-bedrock.txt
python3 -m wikikb.ci ratchet --report /tmp/eval-bedrock.txt --range origin/main..HEAD
```

- **at or above baseline** → cutover: an `eval(bedrock):` commit with `Signed-off-by:`, and the
  decision recorded in SPEC-llm.
- **below baseline** → no cutover. Attach the per-trap diff and stop; the ratchet is not a
  formality to be waved through (SPEC-ci CI-13).

`BASELINE.md` is still `UNSET`, so the first run *sets* the baseline rather than being judged
against it. That means the first Bedrock eval is a measurement, not a verdict — do not read a
passing ratchet on that run as evidence the cutover is safe.

## Tiers

| Role | Alias | Model |
|---|---|---|
| synthesizer | `wikikb-synth` | `anthropic.claude-haiku-4-5-20251001-v1:0` |
| ingest / tagging | `wikikb-ingest` | `anthropic.claude-haiku-4-5-20251001-v1:0` |
| judge | `wikikb-judge` | `amazon.nova-pro-v1:0` |

Writer and judge are different **families**, which is the actual requirement — a judge from the
writer's family shares its blind spots. Writer == ingest is fine: same model, separate prompt and
separate budget identity, so spend stays attributable.

### The synthesizer choice is worth revisiting

The phase brief recorded "in-region Anthropic = Haiku 4.5 only". That is **not what the region
returns**:

```console
$ aws bedrock list-foundation-models --region il-central-1 --by-provider anthropic \
    --query 'modelSummaries[].modelId' --output text
anthropic.claude-opus-5   anthropic.claude-sonnet-5   anthropic.claude-fable-5
anthropic.claude-opus-4-5-20251101-v1:0   anthropic.claude-opus-4-8   anthropic.claude-opus-4-7
anthropic.claude-haiku-4-5-20251001-v1:0  anthropic.claude-sonnet-4-6 ...
```

The implementation follows the brief's stated choice. But synthesis quality is the thing the
whole wiki is judged on, and a stronger in-region model is available at no residency cost — so
this should be a deliberate decision rather than an inherited assumption. Changing it is one line
in `TIERS`; the aliases mean no caller changes.

## Using it

```python
from wikikb import llm
client = llm.Client(budget=llm.Budget({"synth": 200_000, "judge": 50_000}))
out = client.complete("wikikb-synth", prompt)      # alias, never a model id
```

Application code imports `wikikb.llm` and never `boto3` or `litellm` (L-4). Callers name aliases
so a tier's model can change without touching them (L-5).

Not to be confused with `python3 -m wikikb llm` — that is `wikikb.online.llm`, the older
local-loopback experiment gateway. Different module, different purpose, no shared state.

## Batch

Nightly work aggregates into one job. Bedrock's batch API needs **≥ 100 records**; below that the
aggregator runs on-demand automatically and logs which path it took — a cost surprise with no
record of the path is unattributable. Caps (100k records, 1 GB input) are enforced client-side,
because discovering a quota by rejection wastes the aggregation window.

## Airgapped

`WIKIKB_MODE=airgapped` makes constructing a client **raise**, at the factory (L-8). Not
"configured but unused" — that is one refactor away from configured and used.

## Infrastructure

`_meta/deploy/terraform/modules/bedrock/` adds three **new** resources: an IAM policy, an
attachment onto the existing IRSA role, and the Bedrock VPC endpoint. All additive, so the plan
stays create-only.

**It is not wired into the root module yet, deliberately.** Granting IAM while the SCP denies
invocation produces a role that still cannot invoke plus an audit trail implying it can. Wire it
in the same change that lands the exception.

The region is pinned by a validation block rather than defaulted: residency is the constraint the
layer is shaped around, and a module that accepts any region lets one tfvars line move inference
out of the country with nothing downstream noticing.
