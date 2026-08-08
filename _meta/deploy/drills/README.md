# Drills — the wiring the probes cannot prove

`ops_probe.py` proves the *logic*: the push policy, the marker rules, the reconcile cap. It
runs on temp git repos and temp vaults and never touches a cluster, which is exactly why it
can exercise the cases that matter — a push rejected twice, a build that must not push, a
stale marker that must not brick a restart.

None of that proves the *wiring*. A correct push policy against a deploy key with the wrong
scope still fails; a correct reconcile on a volume that never mounts never runs. These four
drills are the other half, and **a check nobody has watched fail does not exist** — so each
one is written to be run in anger, with its expected output stated below.

Run them in order. D3 destroys the volume, so run it before anything you care about lands.

```sh
export NS=wikikb APP=wikikb
export WIKIKB_TOKEN=<the static token>              # D-18
export WIKIKB_GIT_URL=git@github.com:<org>/<repo>.git
export WIKIKB_GIT_BRANCH=<the service's push branch> # D-10 — the recorded decision
export SCRAPE_URL=https://www.keycloak.org/docs/latest/server_admin/
```

Paste each script's output into the phase PR. That is the exit criterion, not "it looked fine".

---

## D1 — kill the pod mid-chain (proves D-11, D-13)

`./d1-kill-pod.sh`

Triggers a harvest, waits for the `web_to_corpus` stage, then force-deletes the pod with no
grace period — the worst case, not the polite one.

**Expected:**
- the replacement goes ready within ~300s
- `wikikb build` afterwards leaves `git status --porcelain` **empty** — the vault is
  consistent, not merely present
- the boot log shows the ordering, with `reconcile` **after** `readiness`:
  ```
  boot[pull] ...
  boot[instance-marker] no instance marker — first boot on this volume
  boot[dirty-check] dirty tree — the last pod died mid-build; a rebuild is queued
  boot[readiness] healthy — serving
  boot[reconcile] reconcile: N orphaned raw file(s) queued; dirty tree at boot — rebuilding
  ```
- `origin/HEAD` is unchanged, or advanced by a build that completed *before* the kill.
  It must never have advanced by a build that was still running — that would mean a partial
  artifact set reached git (D-7).

**Fails if:** the vault is dirty after a build (reconcile did not repair), or `reconcile`
appears before `readiness` in the log (D-12 violated).

---

## D2 — egress allowlist (proves D-16)

`./d2-egress.sh`

**Expected:** every allowed host `ALLOW`, every denied host `DENY`, exit 0.

```
ALLOW  web.archive.org  reachable (expected)
ALLOW  arquivo.pt  reachable (expected)
ALLOW  vefsafn.is  reachable (expected)
ALLOW  index.commoncrawl.org  reachable (expected)
ALLOW  data.commoncrawl.org  reachable (expected)
DENY   example.com  refused (expected)
DENY   github.com  refused (expected)
DENY   api.openai.com  refused (expected)
DENY   169.254.169.254  refused (expected)
```

The negative cases are the test. An allowlist that lets its targets through proves nothing —
the question is whether anything else gets out. `github.com` being denied is deliberate and
worth staring at: git push goes over **SSH to the git host**, so if your push host is GitHub
you must add it to `egress_allowed_hosts` and this line flips to `ALLOW`. Decide that
consciously rather than discovering it when D4 fails.

**Fails if:** any `DENY` host is reachable (hole in the allowlist), or any `ALLOW` host is
not (the harvester cannot work — check the Network Firewall rule group ordering).

---

## D3 — PVC loss (proves D-3)

`./d3-pvc-loss.sh`

Scales to zero, **deletes the PVC**, scales back. This is the drill that decides whether the
persistence claim is true.

**Expected:** ready within ~900s (a clone plus a full build is slow), `/health` green, and
the page count **identical** to before.

**Fails if:** the count differs. That means something existed only on the volume, and the
"PVC is a cache" claim in D-3 is false — which also means D-7's push policy has a gap,
because output that never reached git is output the clone cannot restore.

---

## D4 — push rejection (proves D-9)

`./d4-push-reject.sh`

Advances the remote from a separate clone, then makes the service produce a commit.

**Expected:** the log shows `pushed after rebase-retry: content(...) -> <branch>`, and the
drill's own commit is still an ancestor of the branch head:

```
OK: remote history preserved — no force-push
```

**Fails if:** the drill commit is gone (something force-pushed — there is no code path for
this, so it would mean the deploy key is being used by something else), or the log shows
`push rejected twice`, which is the loud failure D-9 specifies and means the remote is moving
faster than the service can rebase.

---

## What these drills do NOT cover

Stated plainly so nobody reads the checklist as broader than it is:

- **No OIDC.** Phase 1 is deferred; auth is a shared static token (D-18). No drill here tests
  identity, because there is no identity to test.
- **No load or concurrency testing.** The service is one replica by correctness constraint
  (D-4); there is no concurrent path to exercise.
- **No restore-from-backup.** There are no backups by design — git is the backstop, and D3 is
  the restore test.
- **No corp→VPC connectivity test.** The internal ALB is only useful once the network team
  has wired that path; it is the long-lead operator item and cannot be drilled from inside.
