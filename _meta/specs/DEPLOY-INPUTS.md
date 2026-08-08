# DEPLOY-INPUTS — the values only the operator can supply

Template. Fill it, keep the filled copy **out of git** (it names your account and CIDRs;
`.gitignore` covers `DEPLOY-INPUTS.local.md`). Every field here is an input the tooling
refuses to guess: a wrong guess about a branch, a CIDR or an account is not a bug that
shows up in a test, it is a bug that shows up in production doing the wrong thing quietly.

Contract: `SPEC-deploy.md`. Clause IDs in brackets.

## Required — the deploy will not start without these

| Field | Value | Clause | Notes |
|---|---|---|---|
| `git_branch` | **`factory`** (recorded 2026-08-09, @guylavian) | D-10 | The branch the SERVICE pushes `content(...)` commits to. No default exists; gitsync fails closed. Revisit after the Gorlik merge — moving it to `main` is a deliberate second decision, not an automatic consequence. |
| `git_push_url` | | D-6 | e.g. `git@github.com:<org>/tash-llm-wiki.git` |
| `aws_account_id` | | — | |
| `aws_region` | `il-central-1` | — | |
| `corp_cidrs` | | D-17 | Source CIDRs allowed to reach the internal ALB. Comma-separated. |

## Network mode

| Field | Value | Clause | Notes |
|---|---|---|---|
| `vpc_mode` | `create` \| `existing` | D-15 | |
| `existing_vpc_id` | | D-15 | Required when `vpc_mode = existing` |
| `existing_private_subnet_ids` | | D-15 | Required when `vpc_mode = existing`; ≥2 AZs |

## Egress allowlist (D-16)

Derived from `scrape/archives.py` + `scrape/commoncrawl.py`. Change it only when a backend
is added or removed upstream, in the same PR as that change:

```
web.archive.org
arquivo.pt
vefsafn.is
index.commoncrawl.org
data.commoncrawl.org
```

## Secrets — create these by hand; never put values in this file (D-19)

```sh
kubectl create secret generic wikikb-deploy-key   --from-file=id_ed25519=<path>
kubectl create secret generic wikikb-static-token --from-literal=token=<value>
```

The deploy key must be scoped to **write to the `git_branch` branch only**. A key with
broader write scope lets a compromised pod rewrite the layer that is supposed to be the
backstop for everything else.

## Sizing (defaults are deliberate, not arbitrary)

| Field | Default | Clause | Notes |
|---|---|---|---|
| `replicas` | `1` | D-4 | **Correctness, not capacity.** Raising it corrupts the vault; boot refuses (D-5). |
| `node_instance_type` | `m6i.large` | — | 1 node group, 2 nodes |
| `pvc_size` | `50Gi` | D-3 | The vault plus its `.git`; grows with the reference tier |
| `reconcile_max` | `25` | D-14 | Items enqueued per boot |
