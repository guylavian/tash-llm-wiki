# Transfer runbook — moving knowledge across the air gap

Protocol: `_meta/specs/SPEC-sync.md`. Rehearsal: `./sync-roundtrip.sh` (three local repos, no
AWS, no cluster — run it once before doing this with real material).

The mental model: **the carrier is untrusted**. A bundle is a file that spent time on media
neither side controls, so every claim it makes is checked before anything is written, and any
failure leaves the receiving repository exactly as it was.

---

## Outbound: factory → sealed

On the factory:

```sh
export PYTHONPATH=_meta
python3 -m wikikb.sync export --repo . --out /media/transfer --peer sealed --branch factory
```

Copy **both** files to the medium — the bundle and its `.manifest.json`. A bundle without its
sidecar is unverifiable and will be refused; they travel together or not at all.

On the sealed side:

```sh
python3 -m wikikb.sync import --repo . --bundle /media/transfer/factory-to-sealed.bundle \
  --peer factory --branch factory
```

## Inbound: sealed → factory

This direction requires a named human (S-9):

```sh
python3 -m wikikb.sync export --repo . --out /media/transfer --peer factory --branch factory \
  --side sealed --classification-signed-off-by "Your Name"
```

Without the flag the export refuses and prints the policy. The flag records that someone
accepted responsibility for this material leaving; it does **not** inspect content, and no tool
here pretends otherwise. The review is yours.

## Bootstrapping a new peer, and the weekly DR copy

```sh
python3 -m wikikb.sync export --repo . --out /media/transfer --peer sealed --branch factory --full
python3 -m wikikb.sync import --repo /new/empty/path --bundle .../factory-to-sealed-full.bundle \
  --peer factory --branch factory --allow-full
```

A full bundle imports **only into an empty repository**. That is deliberate: applying a complete
history onto a repo that already has one is not a sync, and no fast-forward check would make it
safe.

## Checking before you carry anything

```sh
python3 -m wikikb.sync status --repo . --peer sealed --branch factory
```

`pending 0` means there is nothing to ship. An export with nothing new is a no-op success, not an
error — do not go looking for a fault.

---

## What the refusals mean

| Message | Cause | What to do |
|---|---|---|
| `bundle sha256 mismatch` | truncation or tampering in transit | Re-copy from the source. Do not retry the same file. |
| `no manifest beside the bundle` | only one of the two files was copied | Copy the `.manifest.json` too. |
| `not a fast-forward` | the peer exported from a base this repo never received | On the **sending** side, reset `last-sync/<peer>` to the commit the receiver actually has and export again — or send `--full` into a fresh repo. |
| `ownership violation` | a commit touches paths the sending side does not own | Fix it on the side that owns the path. The sealed side owns `vault/_sources/*-internal/` and nothing else. |
| `classification sign-off required` | outbound from sealed with no `--classification-signed-off-by` | Get the review, then pass the name. |
| `full bundle refused` | a `--full` bundle aimed at a non-empty repo | Use a delta, or import into an empty path. |

Every one of these leaves the target repository byte-identical. If you see a refusal, nothing
happened — you can safely investigate and retry.

---

## S3 as the medium (optional)

```sh
python3 -m wikikb.sync export --repo . --out /tmp/x --peer sealed --branch factory \
  --s3 s3://bucket/factory-to-sealed/
python3 -m wikikb.sync import --repo . --peer factory --branch factory \
  --bundle s3://bucket/sealed-to-factory/sealed-to-factory.bundle
```

**One prefix per direction.** They are not interchangeable: a single shared prefix makes "which
way was this going?" unanswerable at exactly the moment it matters.

Enable **Object Lock** on both prefixes with a retention period matching your transfer window.
That is operator configuration and deliberately not code — a retention policy enforced by the
tool that writes the objects is a retention policy that tool can also remove.

The S3 path is a convenience wrapper around `aws s3 cp`. If the AWS CLI is absent the bundle is
simply left on disk and the export still succeeds: the protocol is files, and the transport is
not part of it.
