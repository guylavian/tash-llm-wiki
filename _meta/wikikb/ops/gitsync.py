"""wikikb.ops.gitsync — D-6..D-10: git is the source of truth, and the service writes to it.

The whole module exists to make one guarantee cheap to verify: **nothing the service
produces exists only on the volume**. The PVC is a cache (D-3); if a build's output never
reaches git, that sentence stops being true and the next PVC loss is a data loss.

Three rules carry the weight, and each has a failure it is preventing:

  * a FAILED build pushes nothing (D-7) — half-generated indexes in git are worse than a
    stale git, because the next pod to clone starts from corruption and cannot tell.
  * a rejected push rebases and retries EXACTLY once (D-9) — retrying forever turns a
    genuine divergence into a hot loop against the remote.
  * NO FORCE PUSH, EVER (D-9) — a service that can force-push can destroy the one layer
    the recovery story depends on. There is no flag for it here, deliberately.

stdlib only; git through subprocess.
"""
import os
import subprocess
from collections import namedtuple

Result = namedtuple("Result", "ok pushed retried message")

# D-8: what a gitsync commit is allowed to contain. Content only — this is CI-7 (content/code
# separation) applied to the machine, so the service can never author a commit touching its
# own code. Staging by explicit path rather than `git add -A` is the mechanism: an `-A` in a
# container whose working tree also holds _meta/ would quietly stage a code change.
STAGE_PATHS = ["vault"]

GIT_ENV = {
    # A deploy key is mounted as a file; this is how git is told to use it without a global
    # config write. StrictHostKeyChecking stays ON — the known_hosts entry is the chart's job.
    "GIT_SSH_COMMAND": os.environ.get(
        "WIKIKB_GIT_SSH_COMMAND",
        "ssh -i /etc/wikikb/deploy-key/id_ed25519 -o IdentitiesOnly=yes"),
    "GIT_AUTHOR_NAME": os.environ.get("WIKIKB_GIT_NAME", "wikikb"),
    "GIT_AUTHOR_EMAIL": os.environ.get("WIKIKB_GIT_EMAIL", "wikikb@localhost"),
    "GIT_COMMITTER_NAME": os.environ.get("WIKIKB_GIT_NAME", "wikikb"),
    "GIT_COMMITTER_EMAIL": os.environ.get("WIKIKB_GIT_EMAIL", "wikikb@localhost"),
}


def _git(cwd, *args):
    p = subprocess.run(["git"] + list(args), cwd=cwd, capture_output=True, text=True,
                       env={**os.environ, **GIT_ENV})
    return p.returncode, (p.stdout + p.stderr).strip()


def commit_subject(scope, summary):
    """D-8 — a subject that passes the Phase-0 grammar gate (CI-8) humans are held to.

    `content(...)` because a gitsync commit is content by construction. The scope is
    sanitised to the kebab-case CI-8 requires rather than trusted: it comes from a domain
    name or a job label, and a stray character would produce commits CI then rejects on
    the branch the service just pushed to.
    """
    scope = "".join(c if c.isalnum() or c == "-" else "-" for c in (scope or "vault").lower())
    scope = scope.strip("-") or "vault"
    return "content(%s): %s" % (scope, (summary or "update").strip().splitlines()[0][:72])


def has_changes(repo):
    rc, out = _git(repo, "status", "--porcelain", "--", *STAGE_PATHS)
    return rc == 0 and bool(out.strip())


def sync(repo, branch, scope, summary, build_ok=True, body=""):
    """Commit the vault's changes and push them. Returns a Result; never raises on git failure.

    `build_ok=False` is not an error path bolted on — it is the primary guard (D-7), checked
    before anything is staged.
    """
    # D-10: the branch is an explicit input with no default. Checked FIRST, before the tree is
    # touched, so a misconfigured deploy fails having changed nothing.
    if not branch:
        return Result(False, False, False,
                      "no push branch configured (SPEC-deploy D-10): set WIKIKB_GIT_BRANCH.\n"
                      "There is deliberately no default — a guess about which branch the\n"
                      "service writes to lands content commits on a branch nobody watches.")

    if not build_ok:
        return Result(False, False, False,
                      "build failed (SPEC-deploy D-7): nothing committed, nothing pushed.\n"
                      "Half-generated artifacts in git are worse than a stale git — the next\n"
                      "pod to clone starts from corruption and cannot tell. The working tree\n"
                      "is left as-is for inspection.")

    if not has_changes(repo):
        return Result(True, False, False, "nothing to commit — vault unchanged")

    rc, out = _git(repo, "add", "--", *STAGE_PATHS)
    if rc != 0:
        return Result(False, False, False, "git add failed: %s" % out)

    subject = commit_subject(scope, summary)
    args = ["commit", "-m", subject] + (["-m", body] if body else [])
    rc, out = _git(repo, *args)
    if rc != 0:
        return Result(False, False, False, "git commit failed: %s" % out)

    # D-9: push, and on rejection rebase and retry EXACTLY once.
    rc, out = _git(repo, "push", "origin", "HEAD:%s" % branch)
    if rc == 0:
        return Result(True, True, False, "pushed %s -> %s" % (subject, branch))

    rc_r, out_r = _git(repo, "pull", "--rebase", "origin", branch)
    if rc_r != 0:
        return Result(False, False, True,
                      "push rejected and the rebase failed (SPEC-deploy D-9). Resolve by hand;\n"
                      "this service never force-pushes.\n  push: %s\n  rebase: %s" % (out, out_r))

    rc2, out2 = _git(repo, "push", "origin", "HEAD:%s" % branch)
    if rc2 == 0:
        return Result(True, True, True, "pushed after rebase-retry: %s -> %s" % (subject, branch))

    # Second rejection: fail loudly. The alternative — retry again, or force — is how a
    # service quietly overwrites work it did not author.
    return Result(False, False, True,
                  "push rejected twice (SPEC-deploy D-9): failing loudly rather than retrying\n"
                  "or forcing. The remote is moving faster than this service can rebase, which\n"
                  "is a situation for a human.\n  first: %s\n  second: %s" % (out, out2))


def pull(repo, branch):
    """D-6 — boot's `git pull --rebase`. A repo that isn't one yet is the caller's job (D-3)."""
    if not branch:
        return Result(False, False, False,
                      "no branch configured (SPEC-deploy D-10): set WIKIKB_GIT_BRANCH")
    rc, out = _git(repo, "pull", "--rebase", "origin", branch)
    return Result(rc == 0, False, False, out or "pulled %s" % branch)


def is_dirty(repo):
    """D-11 step 3 — a dirty tree at boot means the pod died mid-build."""
    rc, out = _git(repo, "status", "--porcelain")
    return rc == 0 and bool(out.strip())
