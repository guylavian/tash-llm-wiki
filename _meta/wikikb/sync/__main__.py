#!/usr/bin/env python3
"""wikikb.sync CLI — move knowledge between the factory and the sealed network.

    python3 -m wikikb.sync export --repo . --out /media/transfer --peer sealed [--full]
    python3 -m wikikb.sync export --repo . --out /media/transfer --peer factory \\
        --side sealed --classification-signed-off-by "A. Operator"
    python3 -m wikikb.sync import --repo . --bundle /media/transfer/x.bundle --peer factory
    python3 -m wikikb.sync status --repo . --peer sealed

Follows the `wikikb.ci` precedent rather than adding an entry to the dispatcher's TOOLS map,
which is outside this phase's scope (SPEC-sync S-13).

Exit codes match SPEC-ci CI-4: 0 pass, 1 the checked condition failed (a refusal), 2 the check
could not run (missing file, unusable argument). A refusal and a broken invocation must never
share a code, or "it exited nonzero" stops telling you which happened.

S-12: transport is files on disk. `--s3 s3://bucket/prefix` is a thin wrapper that shells out to
`aws s3 cp` when the CLI is present; the protocol itself neither knows nor cares.
"""
import argparse
import os
import shutil
import subprocess
import sys

from wikikb import sync

OK, REFUSED, CANNOT_RUN = 0, 1, 2


def _s3_push(paths, uri):
    if not shutil.which("aws"):
        print("aws CLI not present — bundle left on disk (S-12: transport is optional)")
        return OK
    for p in paths:
        rc = subprocess.run(["aws", "s3", "cp", p, uri.rstrip("/") + "/" + os.path.basename(p)]).returncode
        if rc != 0:
            print("aws s3 cp failed for %s" % p, file=sys.stderr)
            return CANNOT_RUN
    return OK


def _s3_pull(uri, dest):
    if not shutil.which("aws"):
        print("aws CLI not present; cannot fetch %s" % uri, file=sys.stderr)
        return None
    os.makedirs(dest, exist_ok=True)
    local = os.path.join(dest, os.path.basename(uri))
    for suffix in ("", sync.MANIFEST_SUFFIX):
        rc = subprocess.run(["aws", "s3", "cp", uri + suffix, local + suffix]).returncode
        if rc != 0 and suffix == "":
            return None
    return local


def cmd_export(a):
    if not os.path.isdir(os.path.join(a.repo, ".git")):
        print("not a git repository: %s" % a.repo, file=sys.stderr)
        return CANNOT_RUN
    fn = sync.export_full if a.full else sync.export_delta
    r = fn(a.repo, a.out, peer=a.peer, branch=a.branch, side=a.side,
           signed_off_by=a.classification_signed_off_by)
    print(r.message)
    if not r.ok:
        return REFUSED
    print("  bundle:   %s" % r.bundle)
    print("  manifest: %s" % r.manifest)
    if a.s3:
        return _s3_push([r.bundle, r.manifest], a.s3)
    return OK


def cmd_import(a):
    bundle = a.bundle
    if bundle.startswith("s3://"):
        bundle = _s3_pull(bundle, a.out or ".")
        if not bundle:
            return CANNOT_RUN
    if not os.path.isfile(bundle):
        print("no such bundle: %s" % bundle, file=sys.stderr)
        return CANNOT_RUN
    if a.repo != "." and not os.path.isdir(a.repo) and not a.allow_full:
        print("no such repository: %s" % a.repo, file=sys.stderr)
        return CANNOT_RUN
    v = sync.import_bundle(a.repo, bundle, peer=a.peer, branch=a.branch, allow_full=a.allow_full)
    print(v.message)
    return OK if v.ok else REFUSED


def cmd_status(a):
    if not os.path.isdir(os.path.join(a.repo, ".git")):
        print("not a git repository: %s" % a.repo, file=sys.stderr)
        return CANNOT_RUN
    s = sync.status(a.repo, a.peer, a.branch)
    print("peer %s  tag %s  %s  pending %d commit(s)"
          % (s["peer"], s["tag"],
             ("at " + s["tag_commit"]) if s.get("known") else "NEVER SYNCED",
             s["pending"]))
    return OK


def main(argv=None):
    ap = argparse.ArgumentParser(prog="python3 -m wikikb.sync", description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("verb", nargs="?", choices=["export", "import", "status"])
    ap.add_argument("--repo", default=".")
    ap.add_argument("--out", default=None, help="transfer directory")
    ap.add_argument("--bundle", default=None)
    ap.add_argument("--peer", default=None, help="the OTHER side: factory | sealed")
    ap.add_argument("--branch", default="main")
    ap.add_argument("--side", default=sync.FACTORY, choices=[sync.FACTORY, sync.SEALED],
                    help="which side THIS repo is")
    ap.add_argument("--full", action="store_true", help="complete clone bundle (S-11)")
    ap.add_argument("--allow-full", action="store_true",
                    help="permit importing a full bundle (empty target only)")
    ap.add_argument("--classification-signed-off-by", default=None,
                    help="required when exporting from the sealed side (S-9)")
    ap.add_argument("--s3", default=None, help="s3://bucket/prefix — optional transport (S-12)")
    a = ap.parse_args(argv)

    if not a.verb:
        ap.print_help()
        return CANNOT_RUN
    if not a.peer:
        print("--peer is required (the OTHER side: factory | sealed)", file=sys.stderr)
        return CANNOT_RUN
    if a.verb == "export" and not a.out:
        print("--out is required for export", file=sys.stderr)
        return CANNOT_RUN
    if a.verb == "import" and not a.bundle:
        print("--bundle is required for import", file=sys.stderr)
        return CANNOT_RUN

    try:
        return {"export": cmd_export, "import": cmd_import, "status": cmd_status}[a.verb](a)
    except RuntimeError as e:
        print("cannot run: %s" % e, file=sys.stderr)
        return CANNOT_RUN


if __name__ == "__main__":
    sys.exit(main())
