"""wikikb.sync — the cross-network bundle protocol. stdlib only; git via subprocess.

Normative definition: _meta/specs/SPEC-sync.md (S-1..S-13). Probed by _meta/tests/sync_probe.py.

Two repositories that can never see each other, and a carrier that is untrusted — a file that
spent time on a USB stick or in a bucket neither side controls. So everything here is organised
around one question: *what would I have to believe to apply this?* The answers are checked in
increasing order of cost, and nothing is written until all of them hold.

The ownership vocabulary is imported from `wikikb.ci` rather than restated (S-3): the gate
already owns the definition of the content tier and the Verdict shape, and a second copy would
drift into a sync that accepts what CI rejects.
"""
import hashlib
import json
import os
import re
import subprocess
import time
from collections import namedtuple

from wikikb import ci                       # S-3: the tier definition and Verdict, imported

Verdict = ci.Verdict                         # one Verdict shape across the gate and the protocol

# S-1: the ownership map. The sealed side owns exactly one thing — the raw tier for material that
# originates inside the sealed network. Everything else, including every synthesised page and
# every generated index, belongs to the factory. The asymmetry is deliberate: synthesis is a
# factory job, and a sealed network editing generated artifacts creates conflicts no
# fast-forward can resolve.
SEALED_RE = re.compile(r"^%s_sources/[^/]+-internal(/|$)" % re.escape(ci.CONTENT_TIER))

FACTORY, SEALED = "factory", "sealed"
TAG_PREFIX = "last-sync"
MANIFEST_SUFFIX = ".manifest.json"


def owner(path):
    """S-1 — which side is allowed to author this path."""
    return SEALED if SEALED_RE.match(path.replace(os.sep, "/")) else FACTORY


def check_ownership(paths, side):
    """S-2 — every path must belong to `side`. Names the offender; a bare 'refused' is unusable."""
    foreign = sorted(p for p in paths if owner(p) != side)
    if not foreign:
        return Verdict(True, "")
    return Verdict(False,
                   "ownership violation (SPEC-sync S-2): a %s-side commit touches paths owned by "
                   "%s:\n%s\nOnly the owning side may author these. Move the change to the side "
                   "that owns it, or correct the path."
                   % (side, owner(foreign[0]),
                      "\n".join("  %s  (owner: %s)" % (p, owner(p)) for p in foreign[:10])))


# --- git plumbing ---------------------------------------------------------------------------------

def _git(repo, *args, check=False):
    p = subprocess.run(["git"] + list(args), cwd=repo, capture_output=True, text=True)
    if check and p.returncode != 0:
        raise RuntimeError("git %s failed: %s" % (" ".join(args), p.stderr.strip()))
    return p.returncode, (p.stdout or "") + (p.stderr or "")


def repo_id(repo):
    """A repository's stable identity: its root commit. Survives clones, renames and mirrors."""
    rc, out = _git(repo, "rev-list", "--max-parents=0", "HEAD")
    return out.split()[-1] if rc == 0 and out.split() else ""


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def tag_for(peer):
    return "%s/%s" % (TAG_PREFIX, peer)


def has_ref(repo, ref):
    return _git(repo, "rev-parse", "--verify", "--quiet", ref)[0] == 0


def commits_in_range(repo, rng):
    rc, out = _git(repo, "rev-list", rng)
    return out.split() if rc == 0 else []


def paths_in_commit(repo, sha):
    rc, out = _git(repo, "show", "--pretty=", "--name-only", sha)
    return [line.strip() for line in out.splitlines() if line.strip()] if rc == 0 else []


def bundle_paths(bundle, repo):
    """S-10 — every path the bundle's commits touch.

    Needs `repo` because a DELTA bundle carries prerequisites: it is only readable by a
    repository that already has the commits it builds on. Listing it standalone works for a full
    bundle and silently returns nothing for a delta, which is the failure mode most likely to
    make this assertion look like it passed.

    Non-destructive: the bundle is fetched to a scratch ref which is deleted again.
    """
    abs_bundle = os.path.abspath(bundle)
    scratch = "refs/wikikb-sync/listing"
    _git(repo, "update-ref", "-d", scratch)
    # A bundle created from `tag..branch` carries refs/heads/<branch>, not HEAD — so ask the
    # bundle what it holds rather than guessing. (Guessing HEAD is why this silently returned
    # nothing and made the S-10 assertion look satisfied.)
    rc, heads = _git(repo, "bundle", "list-heads", abs_bundle)
    refs = [ln.split()[1] for ln in heads.splitlines() if len(ln.split()) > 1]
    fetched = False
    for ref in refs or ["HEAD"]:
        if _git(repo, "fetch", "-q", abs_bundle, "+%s:%s" % (ref, scratch))[0] == 0:
            fetched = True
            break
    if not fetched:
        return []
    rc, files = _git(repo, "log", "--pretty=", "--name-only", scratch)
    _git(repo, "update-ref", "-d", scratch)
    return sorted({f.strip() for f in files.splitlines() if f.strip()}) if rc == 0 else []


# --- export ----------------------------------------------------------------------------------------

Export = namedtuple("Export", "ok message bundle manifest manifest_data commit_range")


def _write_manifest(bundle, data):
    path = bundle + MANIFEST_SUFFIX
    with open(path, "w", encoding="utf-8") as fh:
        json.dump(data, fh, indent=2, sort_keys=True)
    return path


def _manifest(repo, bundle, branch, commit_range, full, signed_off_by=None):
    data = {"bundle_sha256": sha256_file(bundle),
            "source_repo_id": repo_id(repo),
            "branch": branch,
            "commit_range": commit_range,
            "full": bool(full),
            "created_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())}
    if signed_off_by:
        data["classification_signed_off_by"] = signed_off_by
    return data


def _signoff_refusal():
    return ("classification sign-off required (SPEC-sync S-9): exporting from the SEALED side "
            "needs --classification-signed-off-by <name>.\n"
            "The flag is a mechanism, not a review: it cannot inspect content, and does not "
            "pretend to. What it records is that a named human accepted responsibility for this "
            "material leaving the sealed network — an auditable fact rather than an assumption.")


def _advance_export_tag(repo, tag, head):
    """Record what we last handed to this peer.

    Optimistic: the sender advances on EXPORT, before knowing the peer imported it. The
    alternative — waiting for an acknowledgement — needs a return channel, and the whole premise
    here is that there may not be one. The cost is that a bundle lost in transit leaves a gap the
    next delta will not re-ship; the recovery is `export --full`, or resetting this tag to the
    commit the peer actually has. That trade is stated in SPEC-sync S-4 rather than hidden here.
    """
    _git(repo, "tag", "-f", tag, head)


def export_delta(repo, out_dir, peer, branch, side=FACTORY, signed_off_by=None,
                 check_owner="__side__"):
    """S-5 — bundle `last-sync/<peer>..HEAD` plus a manifest sidecar."""
    if side == SEALED and not signed_off_by:
        return Export(False, _signoff_refusal(), None, None, {}, "")

    tag = tag_for(peer)
    base = tag if has_ref(repo, tag) else None
    head = branch if has_ref(repo, branch) else "HEAD"
    rng = "%s..%s" % (base, head) if base else head

    # Nothing new since the last export is a NO-OP SUCCESS, not an error. Left to git it becomes
    # "refusing to create empty bundle" — a failure message for a situation that is entirely
    # normal on a schedule, and one that would make an operator go looking for a fault.
    if base and not commits_in_range(repo, rng):
        return Export(True, "nothing new to export — %s is already at %s" % (peer, base),
                      None, None, {}, rng)

    owner_side = side if check_owner == "__side__" else check_owner
    if owner_side:
        shas = commits_in_range(repo, rng)
        for sha in shas:
            v = check_ownership(paths_in_commit(repo, sha), owner_side)
            if not v.ok:
                return Export(False, "commit %s: %s" % (sha[:8], v.message), None, None, {}, rng)

    os.makedirs(out_dir, exist_ok=True)
    bundle = os.path.join(out_dir, "%s-to-%s.bundle" % (side, peer))
    rc, out = _git(repo, "bundle", "create", os.path.abspath(bundle), rng)
    if rc != 0:
        return Export(False, "git bundle create failed: %s" % out.strip()[-400:], None, None, {}, rng)

    data = _manifest(repo, bundle, branch, rng, full=False, signed_off_by=signed_off_by)
    _advance_export_tag(repo, tag, head)
    return Export(True, "exported %s -> %s" % (rng, bundle), bundle, _write_manifest(bundle, data),
                  data, rng)


def export_full(repo, out_dir, peer, branch, side=FACTORY, signed_off_by=None,
                check_owner="__side__"):
    """S-11 — a complete clone bundle, for bootstrapping a peer or the weekly DR copy."""
    if side == SEALED and not signed_off_by:
        return Export(False, _signoff_refusal(), None, None, {}, "")

    owner_side = side if check_owner == "__side__" else check_owner
    if owner_side:
        for sha in commits_in_range(repo, branch if has_ref(repo, branch) else "HEAD"):
            v = check_ownership(paths_in_commit(repo, sha), owner_side)
            if not v.ok:
                return Export(False, "commit %s: %s" % (sha[:8], v.message), None, None, {}, "")

    os.makedirs(out_dir, exist_ok=True)
    bundle = os.path.join(out_dir, "%s-to-%s-full.bundle" % (side, peer))
    rc, out = _git(repo, "bundle", "create", os.path.abspath(bundle), "--all")
    if rc != 0:
        return Export(False, "git bundle create --all failed: %s" % out.strip()[-400:],
                      None, None, {}, "")
    data = _manifest(repo, bundle, branch, "--all", full=True, signed_off_by=signed_off_by)
    # A full export establishes the baseline: without it the next delta would have no tag to
    # start from and would re-ship the entire history as a "delta".
    _advance_export_tag(repo, tag_for(peer), branch if has_ref(repo, branch) else "HEAD")
    return Export(True, "full bundle -> %s" % bundle, bundle, _write_manifest(bundle, data),
                  data, "--all")


# --- import ------------------------------------------------------------------------------------------

def _is_empty_repo(repo):
    return (not os.path.isdir(os.path.join(repo, ".git"))) or not has_ref(repo, "HEAD")


def import_bundle(repo, bundle, peer, branch, allow_full=False):
    """S-6 — the gauntlet. Cheapest check first; nothing is written until all of them pass.

    S-7 is the invariant that matters: every refusal below happens BEFORE any ref moves, so the
    repository is byte-identical afterwards. A half-applied sync leaves a state neither side can
    reason about, which is strictly worse than a refused one.
    """
    if not os.path.isfile(bundle):
        return Verdict(False, "no such bundle: %s" % bundle)

    # 1. the sidecar — catches truncation and tampering without invoking git at all
    manifest_path = bundle + MANIFEST_SUFFIX
    if not os.path.isfile(manifest_path):
        return Verdict(False,
                       "no manifest beside the bundle (SPEC-sync S-5): expected %s\n"
                       "The sidecar is what makes the bundle checkable before git touches it; a "
                       "bundle without one is unverifiable, not merely undocumented."
                       % os.path.basename(manifest_path))
    try:
        with open(manifest_path, encoding="utf-8") as fh:
            manifest = json.load(fh)
    except (OSError, ValueError) as e:
        return Verdict(False, "unreadable manifest: %s" % e)

    actual = sha256_file(bundle)
    if actual != manifest.get("bundle_sha256"):
        return Verdict(False,
                       "bundle sha256 mismatch (SPEC-sync S-6 step 1) — refusing before git runs.\n"
                       "  manifest: %s\n  actual:   %s\n"
                       "The carrier is untrusted: this is either truncation in transit or "
                       "tampering, and both are answered the same way."
                       % (manifest.get("bundle_sha256"), actual))

    is_full = bool(manifest.get("full"))
    empty = _is_empty_repo(repo)
    if is_full and not (allow_full and empty):
        return Verdict(False,
                       "full bundle refused (SPEC-sync S-11): a complete history may only be "
                       "imported into an EMPTY repository. Applying one onto a repo that already "
                       "has a history is not a sync, and the fast-forward check would not catch "
                       "every way that goes wrong.")

    if empty:
        os.makedirs(repo, exist_ok=True)
        if _git(repo, "init", "-q", "-b", branch, ".")[0] != 0:
            return Verdict(False, "could not initialise the target repository")

    # 2. git's own structural check
    rc, out = _git(repo, "bundle", "verify", os.path.abspath(bundle))
    if rc != 0:
        if "prerequisite" in out.lower():
            # The bundle builds on commits this repo does not have: the peer exported from a base
            # we never received, i.e. the histories have diverged. git reports it as a missing
            # object, which sends the reader looking for corruption instead of for the real cause.
            return Verdict(False,
                           "not a fast-forward (SPEC-sync S-6 step 3): this bundle builds on "
                           "commits this repository does not have, so the two histories have "
                           "diverged.\n"
                           "Refusing rather than merging — a merge here would invent a resolution "
                           "neither side reviewed.\n"
                           "Recovery: re-export from the new base. On the sending side, set %s to "
                           "the commit this repo actually has (or use `export --full`) and export "
                           "again.\n  git said: %s" % (tag_for(peer), out.strip()[-200:]))
        return Verdict(False, "git bundle verify failed (S-6 step 2): %s" % out.strip()[-400:])

    # 3-4. fetch into a quarantine ref so ancestry and ownership can be judged BEFORE any
    # visible ref moves. This is what makes S-7 true rather than aspirational.
    quarantine = "refs/wikikb-sync/incoming"
    _git(repo, "update-ref", "-d", quarantine)
    rc, out = _git(repo, "fetch", "-q", os.path.abspath(bundle), "+%s:%s" % (branch, quarantine))
    if rc != 0:
        rc, out = _git(repo, "fetch", "-q", os.path.abspath(bundle), "+HEAD:%s" % quarantine)
        if rc != 0:
            return Verdict(False, "could not read the bundle's branch: %s" % out.strip()[-300:])

    tag = tag_for(peer)
    local_head = branch if has_ref(repo, branch) else None

    if local_head:
        # 3. ancestry — the incoming history must fast-forward from what we already have
        ff = _git(repo, "merge-base", "--is-ancestor", local_head, quarantine)[0] == 0
        if not ff:
            _git(repo, "update-ref", "-d", quarantine)
            return Verdict(False,
                           "not a fast-forward (SPEC-sync S-6 step 3): the peer's history has "
                           "diverged from this repository's.\n"
                           "Refusing rather than merging — a merge here would invent a resolution "
                           "neither side reviewed.\n"
                           "Recovery: re-export from the new base. On the sending side, set "
                           "%s to the commit this repo actually has and export again."
                           % tag)

    # 4. per-commit ownership: every inbound commit may touch only the SENDER's paths
    sender = SEALED if peer == SEALED else FACTORY
    base_for_scan = "%s..%s" % (local_head, quarantine) if local_head else quarantine
    for sha in commits_in_range(repo, base_for_scan):
        v = check_ownership(paths_in_commit(repo, sha), sender)
        if not v.ok:
            _git(repo, "update-ref", "-d", quarantine)
            return Verdict(False, "inbound commit %s: %s" % (sha[:8], v.message))

    # already applied?
    if local_head and _git(repo, "rev-parse", local_head)[1].strip() == \
            _git(repo, "rev-parse", quarantine)[1].strip():
        _git(repo, "update-ref", "-d", quarantine)
        _git(repo, "tag", "-f", tag, local_head)
        return Verdict(True, "already up to date — nothing to apply (S-8)")

    # 5. apply, fast-forward only
    if local_head:
        rc, out = _git(repo, "merge", "--ff-only", quarantine)
    else:
        rc, out = _git(repo, "update-ref", "refs/heads/%s" % branch, quarantine)
        if rc == 0:
            rc, out = _git(repo, "checkout", "-q", branch)
    if rc != 0:
        _git(repo, "update-ref", "-d", quarantine)
        return Verdict(False, "apply failed (S-6 step 5): %s" % out.strip()[-300:])

    # 6. advance the tag
    _git(repo, "tag", "-f", tag, branch)
    _git(repo, "update-ref", "-d", quarantine)
    return Verdict(True, "imported %s from %s; %s now at %s"
                         % (manifest.get("commit_range"), peer, tag,
                            _git(repo, "rev-parse", "--short", branch)[1].strip()))


def status(repo, peer, branch):
    """What would move, in each direction, right now."""
    tag = tag_for(peer)
    if not has_ref(repo, tag):
        return {"peer": peer, "tag": tag, "known": False,
                "pending": len(commits_in_range(repo, branch))}
    return {"peer": peer, "tag": tag, "known": True,
            "tag_commit": _git(repo, "rev-parse", "--short", tag)[1].strip(),
            "pending": len(commits_in_range(repo, "%s..%s" % (tag, branch)))}
