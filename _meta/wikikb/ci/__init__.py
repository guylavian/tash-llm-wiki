"""wikikb.ci — the merge gate's check logic. stdlib only, no network, no model.

Normative definition: _meta/specs/SPEC-ci.md. Every function here implements a numbered
clause and names it in its docstring; _meta/tests/ci_probe.py asserts each one.

Everything in THIS module is a pure function: inputs are lists of path strings and
commit-message strings, outputs are Verdicts. No git, no filesystem, no clock. That is
what makes the gate testable in its FAILING cases — the ones that matter, and the ones
you cannot conjure by driving a real repository. The impure parts (asking git what
changed, running the suite) live in __main__.py and goldens.py, where they are thin
enough to read.

A Verdict always carries a message, and the message always says what to do. A gate that
fails without explaining itself gets bypassed, and a bypassed gate is worse than none.
"""
import re
from collections import namedtuple

Verdict = namedtuple("Verdict", "ok message")

# The closed commit-type vocabulary (CI-8). Closed on purpose: adding a type is an edit to
# SPEC-ci, not a judgement call made at 2am with a commit half-written.
TYPES = ("spec", "test", "feat", "fix", "refactor", "chore", "docs", "eval", "content")
SUBJECT_RE = re.compile(r"^(%s)\([a-z][a-z-]*\): .+" % "|".join(TYPES))
MERGE_RE = re.compile(r"^(Merge |Revert \"Merge )")

CONTENT_TIER = "vault/"
CODE_TIER = "_meta/"

GOLDEN_DIR = "_meta/eval/"


def _ok(msg=""):
    return Verdict(True, msg)


# --- CI-7: content/code separation, per commit ----------------------------------------------

def separation(paths):
    """CI-7 — one commit may not touch both the content tier and the code tier.

    Per COMMIT, not per PR: a branch that carries both kinds of work is normal and fine;
    a single commit that does is not revertible along either axis, and it lands in two
    different reviewers' laps at once (see CODEOWNERS).
    """
    content = sorted(p for p in paths if p.startswith(CONTENT_TIER))
    code = sorted(p for p in paths if p.startswith(CODE_TIER))
    if not (content and code):
        return _ok()
    return Verdict(False,
                   "content/code separation (CI-7): this commit touches both tiers.\n"
                   "  vault/ (content, LLM-maintained): %s\n"
                   "  _meta/ (code, reviewed as code): %s\n"
                   "Split it: content in one commit, code in another. They have different\n"
                   "owners and different revert semantics — a mixed commit cannot be undone\n"
                   "along either axis." % (", ".join(content[:5]), ", ".join(code[:5])))


# --- CI-8 / CI-9: commit messages -------------------------------------------------------------

def grammar(subject):
    """CI-8 — `type(scope): summary`, closed type vocabulary, lowercase kebab scope."""
    subject = (subject or "").strip()
    if MERGE_RE.match(subject):
        return _ok("merge commit — exempt")
    if SUBJECT_RE.match(subject):
        return _ok()
    return Verdict(False,
                   "commit grammar (CI-8): %r\n"
                   "Expected: <type>(<scope>): <summary>\n"
                   "  type  one of: %s\n"
                   "  scope lowercase kebab-case, e.g. (ci) (build) (taxonomy)\n"
                   "  summary non-empty\n"
                   "Example: fix(build): reject illegal domain names"
                   % (subject, ", ".join(TYPES)))


def signoff(subject, body, paths):
    """CI-9 — an `eval` commit that edits a golden OR a case bank must be signed off.

    Both, and for the same reason. Re-recording a `.out` ratifies a behaviour change as
    intended. Editing a `.jsonl` case bank is if anything the graver act: CLAUDE.md's
    validation-independence rule requires acceptance banks to be blind and FROZEN —
    "committed to git BEFORE the first run, and never edited after seeing results". An
    unsigned bank edit is precisely how a bank gets quietly tuned against the failures it
    just reported, and no machine can tell that apart from a legitimate correction.
    """
    if not (subject or "").strip().startswith("eval("):
        return _ok()
    goldens = [p for p in paths
               if p.startswith(GOLDEN_DIR) and (p.endswith(".out") or p.endswith(".jsonl"))]
    if not goldens:
        return _ok()
    if re.search(r"^Signed-off-by: .+", body or "", re.MULTILINE):
        return _ok()
    return Verdict(False,
                   "eval sign-off (CI-9): this commit edits %s but carries no\n"
                   "`Signed-off-by:` trailer. Re-recording a golden ratifies a behaviour\n"
                   "change as intended; editing a case bank alters the acceptance criteria\n"
                   "themselves (which CLAUDE.md requires to stay blind and frozen). Neither\n"
                   "judgement is machine-verifiable, so both need a name on them.\n"
                   "Fix: git commit --amend -s" % ", ".join(goldens))


# --- CI-10: runtime artifacts ------------------------------------------------------------------
# Matched against the diff's CHANGED PATHS, never against .gitignore: the ignore file already
# carries a `!_meta/eval/*.out` exception, and an already-tracked file stays tracked whatever
# the ignore rules say — which is exactly how a serve.out carrying an absolute developer path
# reached the default branch.
ARTIFACT_RULES = (
    (re.compile(r"(^|/)serve\.(out|err)$"), "captured server stdout/stderr"),
    (re.compile(r"\.err(\.\d+)?$"), "captured stderr"),
    (re.compile(r"\.log(\.\d+)?$"), "run log"),
    (re.compile(r"^_meta/embeddings/"), "built dense index (rebuild with `wikikb embed`)"),
    (re.compile(r"^_meta/tkg/"), "built temporal-knowledge-graph store"),
    (re.compile(r"^graphify-out/"), "Graphify export output"),
)


def artifacts(paths):
    """CI-10 — a PR may not introduce per-run process output or a rebuildable store."""
    bad = []
    for p in paths:
        if p.endswith(".out") and not p.startswith(GOLDEN_DIR):
            bad.append((p, "run output (only %s*.out are goldens)" % GOLDEN_DIR))
            continue
        for rx, why in ARTIFACT_RULES:
            if rx.search(p):
                bad.append((p, why))
                break
    if not bad:
        return _ok()
    return Verdict(False,
                   "runtime artifact (CI-10): these are per-run output or rebuildable state,\n"
                   "not content and not code:\n%s\n"
                   "Remove them from the commit (`git rm --cached <path>`). Note that adding\n"
                   "them to .gitignore does NOT help once they are tracked."
                   % "\n".join("  %s — %s" % (p, why) for p, why in bad))


# --- CI-12 / CI-13 / CI-14: the baseline ratchet ------------------------------------------------

def parse_baseline(text):
    """CI-12 — parse BASELINE.md into {score, date, model, goldens}.

    `score: UNSET…` parses to None, which is NOT the same as 0.0: UNSET means "nothing
    recorded yet, any run sets it", zero would mean "recorded, and everything failed".
    """
    out = {}
    for key in ("score", "date", "model", "goldens"):
        m = re.search(r"^\s*[-*]?\s*%s\s*:\s*(\S.*?)\s*$" % key, text or "", re.MULTILINE)
        out[key] = m.group(1) if m else None
    raw = out.get("score")
    if raw is None or raw.upper().startswith("UNSET"):
        out["score"] = None
    else:
        try:
            out["score"] = float(raw.rstrip("%"))
        except ValueError:
            out["score"] = None
    return out


def parse_report(text):
    """CI-12 — overall score from a grade300 report, or None if it carries no tally.

    grade300 prints no single headline number; it prints one `PASS a/b` per case type. The
    overall score is the pooled ratio over all types — case-weighted, so a type with three
    cases cannot swing the number the way averaging per-type percentages would.
    None (not 0.0) when nothing parses: an unparseable report must be an error, never a
    score of zero that trips the ratchet for the wrong reason.
    """
    pairs = re.findall(r"PASS\s+(\d+)/(\d+)", text or "")
    total = sum(int(b) for _, b in pairs)
    if not pairs or not total:
        return None
    return 100.0 * sum(int(a) for a, _ in pairs) / total


def ratchet(baseline_text, report_text, signed_eval=False):
    """CI-13/CI-14 — an L1 run may not score below the recorded baseline.

    Escape hatch, and only one: a signed-off `eval(...)` commit in the same PR, i.e. a
    human putting their name to "this drop is intended". Same ratification act as CI-9.
    """
    base = parse_baseline(baseline_text)
    score = parse_report(report_text)
    if score is None:
        return Verdict(False,
                       "baseline ratchet (CI-13): the eval report carries no `PASS a/b`\n"
                       "tally, so no score could be derived. Treating that as a pass would\n"
                       "make a broken run indistinguishable from a good one.")
    if base["score"] is None:
        return _ok("baseline UNSET (CI-14) — recording %.1f as the first baseline" % score)
    if score >= base["score"]:
        return _ok("%.1f >= baseline %.1f" % (score, base["score"]))
    if signed_eval:
        return _ok("%.1f below baseline %.1f — accepted: signed-off eval commit in this PR"
                   % (score, base["score"]))
    return Verdict(False,
                   "baseline ratchet (CI-13): scored %.1f, baseline is %.1f (recorded %s,\n"
                   "model %s, goldens %s).\n"
                   "Either fix the regression, or — if the drop is intended — include an\n"
                   "`eval(...)` commit with a `Signed-off-by:` trailer explaining it and\n"
                   "update _meta/eval/BASELINE.md in the same PR."
                   % (score, base["score"], base["date"], base["model"], base["goldens"]))


# --- CI-16: the one quarantined flake -----------------------------------------------------------
# Narrow by construction. The signature is the FULL shape of the accepted failure: the case
# name, and the fact that all five auth assertions passed before the disconnect. A quarantine
# that matched on "MCP-over-HTTP failed" would swallow a real auth regression.
FLAKE_CASE = "MCP-over-HTTP"
FLAKE_EXCEPTION = "RemoteDisconnected"
FLAKE_MUST_PASS = ("'health_open': True", "'no_token_401': True", "'bad_token_401': True",
                   "'good_token_200': True", "'nonascii_401': True")


def quarantinable(selftest_output):
    """CI-16 — True only when a run's SOLE failure is the recorded flake signature.

    Three ways to say no, all of them deliberate: no failure at all (nothing to excuse),
    more than one failure (a run that broke twice is not flaky, it is broken), or an
    MCP failure whose auth assertions did not all pass (that is the regression this case
    exists to catch, wearing the flake's name).
    """
    fails = [ln for ln in (selftest_output or "").splitlines() if ln.strip().startswith("FAIL")]
    if len(fails) != 1:
        return False
    line = fails[0]
    return (FLAKE_CASE in line and FLAKE_EXCEPTION in line
            and all(tok in line for tok in FLAKE_MUST_PASS))
