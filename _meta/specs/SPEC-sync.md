# SPEC-sync — moving knowledge between the factory and the sealed network

Status: adopted 2026-08-09 · Phase 5 · branch `factory`
Clause IDs are `S-n`; `_meta/tests/sync_probe.py` asserts each one.

The problem this solves: two repositories that can never see each other. The cloud factory
harvests and synthesises; the sealed network holds material that cannot leave it. Knowledge has
to cross in both directions, carried by hand on removable media or through a staging bucket, and
**the carrier is untrusted** — it is a file that spent time somewhere neither side controls.

So the protocol is built around one question: *what would I have to believe to apply this?* Every
answer is checked before anything is written, and a failure at any step leaves the target
repository byte-identical to what it was.

---

## 1. Ownership

**S-1 (the map).** Exactly one side may author changes to any given path.

| Owner | Paths |
|---|---|
| **sealed** | `vault/_sources/*-internal/**` |
| **factory** | everything else |

The sealed side's ownership is deliberately narrow: it owns the *raw* tier for material that
originates inside the sealed network, and nothing else. Every synthesised page, every generated
index, every line of code is the factory's. That asymmetry is the point — synthesis is a
factory job, and a sealed network that starts editing generated artifacts produces conflicts no
fast-forward can resolve.

**S-2 (enforcement runs both ways).** Export refuses when a local commit touches paths the local
side does not own. Import refuses when an inbound commit touches paths the *sender* does not own.
Checking only on import would let a mistake travel to the transfer medium before anyone noticed;
checking only on export would trust the sender's copy of the rules.

**S-3 (the path logic is imported, not rewritten).** `wikikb.ci` already owns the definition of
the content tier and the `Verdict` shape the gate speaks in, and `wikikb.sync` imports both.
A second implementation of "which tier is this path in" would drift from the first, and the drift
would show up as a sync that accepts what CI rejects.

---

## 2. The protocol

**S-4 (per-direction tags).** Each peer relationship records `last-sync/<peer>` — the commit last
known to be shared with that peer, in that direction. It is a git tag, so it travels with the
repository and survives a clone. Two peers means two tags; the directions never share state.

**S-5 (export).** `git bundle create` over `last-sync/<peer>..HEAD`, plus a **manifest sidecar**
carrying: bundle sha256, source repo id, branch, commit range, created-at, and (sealed side only)
the sign-off name. The sidecar is what makes the bundle checkable *before* git touches it.

**S-6 (import is a gauntlet, in this order).** Each step is cheaper than the one after it and
rules out a distinct failure:

1. **sidecar hash** — the bundle is the file the manifest describes (catches truncation and
   tampering without invoking git at all)
2. **`git bundle verify`** — it is a well-formed bundle whose prerequisites this repo has
3. **ancestry** — it fast-forwards from the recorded tag; a diverged peer is refused, not merged
4. **ownership scan, per commit** — every commit touches only the sender's paths (S-2)
5. **`--ff-only` apply**
6. **advance the tag**

**S-7 (all-or-nothing).** A failure at any step leaves the repository byte-identical: same HEAD,
same tags, same working tree. The probe asserts this for every refusal path, because a
half-applied sync is worse than a refused one — it produces a state neither side can reason about.

**S-8 (idempotent).** Re-importing an already-applied bundle is a no-op success, not an error.
Transfers get retried by humans who are not sure whether the first attempt worked.

---

## 3. Sign-off

**S-9.** Exporting *from the sealed side* requires `--classification-signed-off-by <name>`; the
value is recorded in the manifest. Absent, the export refuses and prints the policy text.

The flag is a mechanism, not a review. It cannot inspect content and does not pretend to: what it
does is make "a human accepted responsibility for this leaving the sealed network" a recorded,
auditable fact rather than an assumption. Import surfaces the name; it does not validate it.

---

## 4. What travels

**S-10 (commits only).** Bundles carry commits. Computed artifacts — the embeddings store, the
tkg store, logs — are untracked already, so nothing extra ships by construction. The probe
asserts it anyway by listing bundle contents against the ignore patterns: "it cannot happen by
construction" is exactly the claim that stops being true when someone tracks a file.

---

## 5. Disaster recovery

**S-11 (`export --full`).** A complete clone bundle for bootstrapping a new peer or for the
weekly DR copy. Import of a full bundle is permitted **only into an empty repository** — applying
a full history onto a repo that already has one is not a sync, and the fast-forward check would
not catch every way that goes wrong.

---

## 6. Transport

**S-12.** The core protocol is files on disk; that is what makes it testable and what makes it
work with a USB stick. S3 is a thin optional wrapper that shells out to `aws s3 cp` when the CLI
is present — one prefix per direction. Object Lock on those prefixes is an operator configuration
concern, deliberately not code: a retention policy enforced by the tool that writes the objects
is a retention policy the tool can also remove.

---

## 7. CLI

**S-13.** `python3 -m wikikb.sync <export|import|status>`, following the `wikikb.ci` precedent
rather than adding an entry to the dispatcher's `TOOLS` map (which is outside this phase's
scope). Exit codes match SPEC-ci CI-4: `0` pass, `1` the checked condition failed, `2` the check
could not run. A refusal is `1`; a missing file or unusable argument is `2`.
