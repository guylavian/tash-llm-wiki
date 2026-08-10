# SPEC-deploy — persistence and deploy contract (EKS, il-central-1)

Status: adopted 2026-08-09 · Phase 2 · branch `factory`
Companion to `SPEC-ci.md`. Clause IDs are `D-n`; `_meta/tests/ops_probe.py` asserts the
ones that are logic, and `_meta/deploy/drills/` proves the ones that are wiring. A clause
that is neither probed nor drilled is not part of the contract.

**Posture: scaffold.** Phase 1 (OIDC) is deliberately skipped. This deployment is not
ready for team onboarding and must not be treated as if it were — see D-13.

---

## 1. The layer split

**D-1 (three layers, three lifetimes).** The system is split by *what happens when you
lose it*:

| Layer | Lives in | Lost when | Recovery |
|---|---|---|---|
| **Code** | the container image (`_meta/` only) | never — rebuild from git | `docker build` |
| **Vault** | the PVC (`gp3`, RWO) | pod death survives it; PVC loss doesn't | clone + build |
| **Truth** | the git remote | only if git is lost | this is the backstop |

**D-2 (the image carries no content).** The image contains `_meta/` and nothing under
`vault/`. A baked-in vault would make the image a second source of truth that silently
diverges from git the moment anything is written — and it would rebuild the image on
every content change, which is the exact coupling the vault-as-portable-unit design
exists to avoid. `.dockerignore` enforces this; `ops_probe` asserts it.

**D-3 (the PVC is a cache, not a record).** Nothing may exist only on the volume.
Losing it is a *recovery*, not a *restore*: clone the branch, run `build`, serve. That is
drill D3, and it is the reason D-4's push policy has to be strict — if a build's output
never reaches git, the PVC stops being a cache and becomes the only copy.

---

## 2. Single replica as correctness

**D-4 (replicas = 1, and it is not a capacity choice).** `wikikb build` regenerates
whole-vault artifacts — routing indexes, crosslink `## Sources` blocks, tags, the tkg
store. Two concurrent builds interleave writes to the same files. The existing job runner
already serialises *within* a process (one worker, coalescing); a second replica has its
own runner and its own view of the volume, so the guarantee evaporates.

Therefore: `replicas: 1`, strategy `Recreate` (never `RollingUpdate` — that runs two pods
against one RWO volume during the roll), PVC `gp3` `ReadWriteOnce`.

**D-5 (raising replicas must fail loudly, not corrupt quietly).** Boot writes an instance
marker to the volume (`.wikikb-instance`: pod name, boot time, pid). If a *live* marker
from a different pod is found, boot refuses to start and says why. The check is
liveness-based, not existence-based: a marker left by a crashed pod is stale and must not
brick the restart. This turns "someone scaled to 2" from silent vault corruption into a
CrashLoopBackOff with an explanatory log line.

---

## 3. Git is the source of truth

**D-6 (the volume carries `.git`).** The vault on the PVC is a real clone, not an export.
Boot runs `git pull --rebase` from the configured branch before serving.

**D-7 (push only after a successful build).** After every *successful* `build`, tracked
changes are committed as `content(<scope>): <summary>` — the Phase-0 grammar (CI-8) applies
to machine-authored commits exactly as it does to human ones — and pushed with the deploy
key. A **failed build pushes nothing**: a half-generated index set in git is worse than no
update, because the next pod to clone it starts from corruption and cannot tell.

*How it is wired, and why that is part of the clause.* The build runs inside the serve
process's job runner, which the ops layer may not modify. `ops/watcher.py` therefore polls the
runner's own `GET /jobs` view and calls `gitsync.sync()` when a job reaches a successful
terminal state — the same wrap-from-outside rule the rest of the layer follows. It pushes only
when **no** job is still running (the tree would be one another process is mid-write on), never
for a failed job, and reports each finished job exactly once.

This paragraph exists because the clause shipped without it. `gitsync.sync()` was written,
specced and unit-probed, and **nothing called it** — found on the live cluster, 2026-08-09, by
`grep`, not by the probe suite. A clause is not implemented until something reaches it, so
`ops_probe` now asserts the *call path* (`boot` starts the watcher; the watcher calls `sync`;
sync-watch sits after readiness) alongside the behaviour.

**D-8 (commits are content-only).** A gitsync commit contains only paths under `vault/`.
This is not a style rule: it is CI-7 (content/code separation), and it means the service
can never author a commit that touches its own code. `ops_probe` asserts a synthesized
commit passes `wikikb.ci`'s own grammar and separation checks — the gate the humans are
held to is the gate the robot is held to.

**D-9 (push policy: rebase once, then fail loudly).** A rejected push is retried exactly
once: `pull --rebase`, then push again. A second rejection fails the job with the remote's
message. **No force-push, ever, under any condition** — not with `--force-with-lease`, not
behind a flag. A service that can force-push can destroy the one layer D-1 designates as
the backstop.

**D-10 (the target branch is an explicit input with no default).** The branch gitsync
pushes to is `WIKIKB_GIT_BRANCH`, required. There is **no fallback value** and gitsync
refuses to run without it. A default here would be a guess about where the service's
writes land, and the wrong guess writes content commits onto a branch nobody is watching.

> **NOT YET RECORDED.** The operator has not recorded this value. Expected to become
> `factory` now and `main` after the Gorlik merge, but expectation is not a decision.
> Fill it in `DEPLOY-INPUTS.md` before deploying; until then boot fails closed with a
> message naming this clause.

---

## 4. Boot and readiness

**D-11 (boot ordering).** Fixed sequence, and each step's failure mode is distinct:

1. **pull** — `git pull --rebase` (or clone if the volume is empty: D-3 recovery)
2. **instance marker** — refuse if another instance is live (D-5)
3. **dirty-tree check** — a dirty tree means a crash mid-build; rebuild (D-14)
4. **serve** — start the HTTP surface
5. **readiness** — `/health` answers
6. **reconcile** — *after* readiness, never before (D-12)

**D-12 (readiness does not wait for reconcile).** Ready = vault present + git pulled +
`/health` answering. Reconcile is repair work whose duration scales with backlog; gating
readiness on it means a pod with a large backlog never becomes ready, gets killed by the
probe, and restarts into the same backlog. The probes are `/health`; the liveness probe
has a longer failure threshold than readiness so slow reconcile never triggers a restart
loop.

---

## 5. Reconcile

**D-13 (what reconcile repairs).** On boot, after readiness:
- **orphaned raw material** — files under `_raw/` with no corresponding corpus record are
  re-enqueued through the existing chain, each exactly once per boot.
- **dirty tree** — uncommitted generated changes mean the pod died mid-build; rerun
  `build`. Safe because Phase 0's CI-5 proves `build` idempotent on a clean tree.
- **clean vault** — no-op. Reconcile must be silent when there is nothing to do, or its
  log output stops being a signal.

**D-14 (bounded work per boot).** At most `WIKIKB_RECONCILE_MAX` items (default 25) are
enqueued per boot; the remainder is reported and left for the next boot or a manual
trigger. An unbounded reconcile turns a crash-loop into a thundering herd against the
same volume.

---

## 6. Network posture

**D-15 (private, endpoint-fronted).** Nodes in private subnets. VPC endpoints for ECR
(api + dkr) and S3 (gateway) so image pulls never traverse NAT. No Bedrock endpoint this
phase — nothing in the deployed path calls it.

**D-16 (egress allowlist is derived, not invented).** Outbound internet is restricted to
the hosts the harvester actually contacts, read off `scrape/archives.py` and
`scrape/commoncrawl.py`:

```
web.archive.org        arquivo.pt        vefsafn.is
index.commoncrawl.org  data.commoncrawl.org
```

These are one tfvars variable (`egress_allowed_hosts`). Nothing else egresses. When a new
archive backend is added upstream, this list changes in the same PR — drill D2 is what
catches the mismatch.

**D-17 (internal ALB only).** `scheme: internal`, source-restricted to operator-provided
corporate CIDRs. No public ingress exists in this phase. Combined with D-18's static
token, the security model is "reachable only from the corp network, and then only with
the token" — which is exactly why it is scaffold posture and not onboarding-ready.

**D-18 (mode and auth).** `WIKIKB_MODE=online` (the harvester is the point of the
deployment), `WIKIKB_AUTH=static`. Static token is a **scaffold** decision recorded here
per Phase 2 §0/P2: Phase 1 (OIDC) is deferred, and **no team onboarding happens until it
lands**. A static bearer token shared by N humans is not an identity system and must not
be treated as one.

---

## 7. Secrets

**D-19 (named, never generated).** Two Kubernetes Secrets, created by the operator and
referenced by name:

| Secret | Contains | Scope |
|---|---|---|
| `wikikb-deploy-key` | git push credential | write to the D-10 branch **only** |
| `wikikb-static-token` | the API bearer token | — |

The tooling never generates, reads, logs, or commits secret material. The chart references
them; the spec names them; nothing else knows their values. A deploy key with wider scope
than one branch would let a compromised pod rewrite the backstop D-1 depends on.

---

## 8. Drills

**D-20.** The probes prove the logic; the drills prove the wiring. Both are exit criteria.
Scripts live in `_meta/deploy/drills/`, each with its expected output stated in the README:

| Drill | Proves |
|---|---|
| **D1 kill-pod** | D-11/D-13 — reconcile after a mid-chain death; vault consistent; job re-queued |
| **D2 egress** | D-16 — archive hosts reachable, everything else refused |
| **D3 PVC loss** | D-3 — clone + build restores service; page count matches |
| **D4 push-reject** | D-9 — rebase-retry-once visible in logs, push lands, no force |
