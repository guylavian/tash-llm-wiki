#!/usr/bin/env python3
"""sync_probe.py — the cross-network bundle protocol's tests. stdlib only, no network.

Two temp repos standing in for the factory and the sealed network, plus a transfer directory
standing in for the USB stick. Every refusal path asserts the target repo is BIT-IDENTICAL to
what it was before the attempt — that is the property the whole protocol is built around
(SPEC-sync S-7), and it is the one you cannot check by reading the code.

    python3 _meta/tests/sync_probe.py        # exit 0 = all pass
"""
import os
import shutil
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
META = os.path.dirname(HERE)
sys.path.insert(0, META)

from wikikb import sync                                     # noqa: E402

checks = []
seen = set()


def check(clause, label, ok, detail=""):
    seen.add(clause)
    checks.append((clause, label, bool(ok), detail))


def git(cwd, *args, ok=True):
    p = subprocess.run(["git"] + list(args), cwd=cwd, capture_output=True, text=True)
    if ok and p.returncode != 0:
        raise RuntimeError("git %s: %s" % (" ".join(args), p.stderr))
    return p.stdout.strip()


def fingerprint(repo):
    """Everything that must not move when a sync is refused: HEAD, every ref, and the tree."""
    return (git(repo, "rev-parse", "HEAD"),
            git(repo, "show-ref"),
            git(repo, "status", "--porcelain"))


def make_repo(path, name):
    os.makedirs(path, exist_ok=True)
    git(path, "init", "-b", "trunk")
    git(path, "config", "user.email", "%s@example.com" % name)
    git(path, "config", "user.name", name)
    os.makedirs(os.path.join(path, "vault", "topics"), exist_ok=True)
    write(path, "vault/topics/seed.md", "# seed\n")
    git(path, "add", "-A")
    git(path, "commit", "-m", "content(seed): initial")
    return path


def write(repo, rel, text):
    full = os.path.join(repo, rel)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as fh:
        fh.write(text)


def commit(repo, rel, text, msg):
    write(repo, rel, text)
    git(repo, "add", "-A")
    git(repo, "commit", "-m", msg)
    return git(repo, "rev-parse", "HEAD")


# =================================================================================================
# S-1 / S-2 / S-3 — ownership, as pure functions over paths
# =================================================================================================
check("S-1", "sealed owns its internal raw tier",
      sync.owner("vault/_sources/acme-internal/notes/x.md") == "sealed")
check("S-1", "factory owns synthesised pages",
      sync.owner("vault/topics/x.md") == "factory")
check("S-1", "factory owns generated indexes", sync.owner("vault/index.md") == "factory")
check("S-1", "factory owns code", sync.owner("_meta/wikikb/sync/__init__.py") == "factory")
check("S-1", "factory owns a NON-internal _sources tier",
      sync.owner("vault/_sources/keycloak/notes.md") == "factory")
check("S-1", "the internal suffix is what matters, not the position",
      sync.owner("vault/_sources/x-internal/a/b/c.md") == "sealed")

v = sync.check_ownership(["vault/topics/a.md", "vault/index.md"], "factory")
check("S-2", "factory commit touching factory paths is allowed", v.ok)
v = sync.check_ownership(["vault/_sources/acme-internal/a.md"], "factory")
check("S-2", "factory commit touching SEALED paths is refused", not v.ok, v.message[:120])
check("S-2", "…and the refusal names the offending path",
      "acme-internal" in v.message and "sealed" in v.message)
v = sync.check_ownership(["vault/_sources/acme-internal/a.md"], "sealed")
check("S-2", "sealed commit touching its own paths is allowed", v.ok)
v = sync.check_ownership(["vault/topics/a.md"], "sealed")
check("S-2", "sealed commit touching FACTORY paths is refused", not v.ok, v.message[:120])

check("S-3", "the path logic imports wikikb.ci rather than restating it",
      "from wikikb import ci" in open(os.path.join(META, "wikikb", "sync", "__init__.py"),
                                      encoding="utf-8").read())
check("S-3", "…and speaks the gate's Verdict shape", sync.Verdict is __import__(
    "wikikb.ci", fromlist=["Verdict"]).Verdict)

# =================================================================================================
# S-4..S-8 — the round trip, and every way it must refuse
# =================================================================================================
with tempfile.TemporaryDirectory() as tmp:
    factory = make_repo(os.path.join(tmp, "factory"), "factory")
    xfer = os.path.join(tmp, "transfer")
    os.makedirs(xfer)

    # Bootstrap the sealed side from a FULL bundle (S-11).
    full = sync.export_full(factory, xfer, peer="sealed", branch="trunk")
    check("S-11", "full export produces a bundle and a manifest",
          os.path.exists(full.bundle) and os.path.exists(full.manifest), str(full.bundle))

    sealed = os.path.join(tmp, "sealed")
    r = sync.import_bundle(sealed, full.bundle, peer="factory", branch="trunk", allow_full=True)
    check("S-11", "full bundle bootstraps an EMPTY repo", r.ok, r.message[:160])
    check("S-11", "…and the content arrived",
          os.path.exists(os.path.join(sealed, "vault", "topics", "seed.md")))
    git(sealed, "config", "user.email", "sealed@example.com")
    git(sealed, "config", "user.name", "sealed")

    r2 = sync.import_bundle(factory, full.bundle, peer="sealed", branch="trunk", allow_full=True)
    check("S-11", "full bundle REFUSED into a non-empty repo", not r2.ok, r2.message[:160])

    # --- factory -> sealed delta ---------------------------------------------------------------
    commit(factory, "vault/topics/new-page.md", "# new\n", "content(topics): a new page")
    exp = sync.export_delta(factory, xfer, peer="sealed", branch="trunk")
    check("S-5", "delta export names the commit range", exp.ok and ".." in exp.commit_range,
          exp.commit_range)
    check("S-5", "manifest carries the bundle hash, repo id, branch and range",
          all(k in exp.manifest_data for k in ("bundle_sha256", "source_repo_id", "branch",
                                               "commit_range", "created_at")),
          str(sorted(exp.manifest_data)))

    before = fingerprint(sealed)
    r = sync.import_bundle(sealed, exp.bundle, peer="factory", branch="trunk")
    check("S-6", "delta imports and fast-forwards", r.ok, r.message[:160])
    check("S-6", "…the page arrived",
          os.path.exists(os.path.join(sealed, "vault", "topics", "new-page.md")))
    check("S-4", "…and the per-direction tag advanced",
          git(sealed, "rev-parse", "last-sync/factory") == git(sealed, "rev-parse", "HEAD"))

    # S-8 idempotence: the same bundle again is a no-op success.
    fp = fingerprint(sealed)
    r = sync.import_bundle(sealed, exp.bundle, peer="factory", branch="trunk")
    check("S-8", "re-importing the same bundle is a no-op SUCCESS", r.ok, r.message[:140])
    check("S-8", "…and changed nothing", fingerprint(sealed) == fp)

    # --- S-7: every refusal leaves the repo bit-identical ---------------------------------------
    commit(factory, "vault/topics/second.md", "# second\n", "content(topics): second page")
    exp2 = sync.export_delta(factory, xfer, peer="sealed", branch="trunk")

    # tampered bundle: flip one byte in the middle
    tampered = os.path.join(xfer, "tampered.bundle")
    shutil.copy(exp2.bundle, tampered)
    shutil.copy(exp2.manifest, tampered + ".manifest.json")
    with open(tampered, "r+b") as fh:
        fh.seek(os.path.getsize(tampered) // 2)
        b = fh.read(1)
        fh.seek(os.path.getsize(tampered) // 2)
        fh.write(bytes([b[0] ^ 0xFF]))
    fp = fingerprint(sealed)
    r = sync.import_bundle(sealed, tampered, peer="factory", branch="trunk")
    check("S-6", "a tampered bundle is refused at the SIDECAR, before git runs",
          (not r.ok) and "sha256" in r.message.lower(), r.message[:200])
    check("S-7", "…and the repo is bit-identical", fingerprint(sealed) == fp)

    # missing manifest entirely
    lonely = os.path.join(xfer, "lonely.bundle")
    shutil.copy(exp2.bundle, lonely)
    fp = fingerprint(sealed)
    r = sync.import_bundle(sealed, lonely, peer="factory", branch="trunk")
    check("S-5", "a bundle with no manifest is refused", not r.ok, r.message[:140])
    check("S-7", "…and the repo is bit-identical", fingerprint(sealed) == fp)

    # ownership violation: factory authored a commit under the sealed tier
    bad_repo = make_repo(os.path.join(tmp, "rogue"), "rogue")
    commit(bad_repo, "vault/_sources/acme-internal/leak.md", "# leak\n",
           "content(sources): factory writing to a sealed path")
    rogue_exp = sync.export_full(bad_repo, xfer, peer="sealed", branch="trunk", check_owner=None)
    empty = os.path.join(tmp, "empty-target")
    r = sync.import_bundle(empty, rogue_exp.bundle, peer="factory", branch="trunk",
                           allow_full=True)
    check("S-2", "inbound commit touching the sender's FOREIGN paths is refused",
          not r.ok, r.message[:200])
    check("S-2", "…and the refusal names the commit and the path",
          "leak.md" in r.message and "acme-internal" in r.message)

    # export-side ownership refusal. A fresh offending commit, because the full export above
    # advanced this repo's last-sync tag — with nothing new to ship, the empty-range no-op would
    # (correctly) return before ownership is ever consulted.
    commit(bad_repo, "vault/_sources/acme-internal/leak2.md", "# leak2\n",
           "content(sources): another factory write to a sealed path")
    e = sync.export_delta(bad_repo, xfer, peer="sealed", branch="trunk", check_owner="factory")
    check("S-2", "EXPORT refuses to ship a commit touching foreign paths", not e.ok,
          e.message[:180])

    # non-fast-forward: sealed diverges, then factory's delta no longer applies
    commit(sealed, "vault/_sources/acme-internal/local.md", "# local\n",
           "content(sources): sealed-side note")
    commit(sealed, "vault/_sources/acme-internal/local2.md", "# l2\n",
           "content(sources): another")
    git(sealed, "tag", "-f", "last-sync/factory", "HEAD~2")   # pretend peer state is behind
    fp = fingerprint(sealed)
    # An export with nothing new is a no-op success, not a git error (the empty-bundle case).
    nothing = sync.export_delta(factory, xfer, peer="sealed", branch="trunk")
    check("S-5", "export with nothing new is a no-op SUCCESS, not an error",
          nothing.ok and nothing.bundle is None, nothing.message[:140])

    commit(factory, "vault/topics/third.md", "# third\n", "content(topics): third page")
    diverged = sync.export_delta(factory, xfer, peer="sealed", branch="trunk")
    r = sync.import_bundle(sealed, diverged.bundle, peer="factory", branch="trunk")
    check("S-6", "a diverged peer is refused, not merged", not r.ok, r.message[:200])
    check("S-6", "…with the recovery hint (re-export from the new base)",
          "re-export" in r.message.lower(), r.message[:220])
    check("S-7", "…and the repo is bit-identical", fingerprint(sealed) == fp)

    # --- S-9 sign-off, sealed -> factory --------------------------------------------------------
    e = sync.export_delta(sealed, xfer, peer="factory", branch="trunk", side="sealed")
    check("S-9", "sealed export WITHOUT sign-off is refused", not e.ok, e.message[:180])
    check("S-9", "…and prints the policy text", "sign" in e.message.lower())
    e = sync.export_delta(sealed, xfer, peer="factory", branch="trunk", side="sealed",
                          signed_off_by="A. Operator")
    check("S-9", "sealed export WITH sign-off succeeds", e.ok, e.message[:160])
    check("S-9", "…and the name is recorded in the manifest",
          e.manifest_data.get("classification_signed_off_by") == "A. Operator")

    # S-10: nothing but commits travels
    listing = sync.bundle_paths(e.bundle, sealed)
    check("S-10", "bundle carries no ignored/computed artifacts",
          not [p for p in listing if p.startswith(("_meta/embeddings/", "_meta/tkg/"))
               or p.endswith((".log", ".err", ".out"))],
          str(listing[:8]))
    check("S-10", "…and does carry the sealed-side note",
          any("acme-internal" in p for p in listing), str(listing[:8]))

# =================================================================================================
# S-13 — CLI exit codes
# =================================================================================================
def cli(*args):
    p = subprocess.run([sys.executable, "-m", "wikikb.sync"] + list(args),
                       capture_output=True, text=True, cwd=META,
                       env={**os.environ, "PYTHONPATH": META})
    return p.returncode, p.stdout + p.stderr


rc, out = cli()
check("S-13", "bare invocation prints usage and exits 2", rc == 2, out[:120])
rc, out = cli("nonsense")
check("S-13", "unknown verb exits 2", rc == 2, out[:120])
rc, out = cli("import", "--repo", "/nonexistent", "--bundle", "/nonexistent.bundle",
              "--peer", "factory")
check("S-13", "missing input exits 2 (cannot run != refused)", rc == 2, out[:160])

# --- spec/probe completeness --------------------------------------------------------------------
import re                                                   # noqa: E402
SPEC = os.path.join(META, "specs", "SPEC-sync.md")
_spec = set(re.findall(r"\*\*(S-\d+)", open(SPEC, encoding="utf-8").read()))
_DOC_ONLY = {"S-12"}          # S3 transport: an operator configuration concern, not code
check("spec", "every SPEC-sync clause is asserted (or is documented-as-config)",
      not (_spec - seen - _DOC_ONLY), "unasserted: %s" % sorted(_spec - seen - _DOC_ONLY))
check("spec", "no probe cites a clause the spec doesn't define",
      not (seen - _spec - {"spec"}), "orphan: %s" % sorted(seen - _spec - {"spec"}))

_bad = [c for c in checks if not c[2]]
for clause, label, ok, detail in checks:
    if not ok:
        print("  FAIL  [%s] %s" % (clause, label))
        if detail:
            print("        -> %s" % detail)
print("-" * 78)
print("%d/%d passed%s" % (len(checks) - len(_bad), len(checks),
                          "  — FAILURES ABOVE" if _bad else ""))
sys.exit(1 if _bad else 0)
