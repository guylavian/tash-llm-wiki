"""wikikb.ci.goldens — CI-6: every kb: citation in a recorded golden still resolves.

The goldens are `_meta/eval/*.out` (recorded run output) plus the `*.jsonl` case banks.
There is no `goldens/` directory; anyone looking for one will conclude the check has no
inputs, so the discovery rule is written down here and asserted by ci_probe.

Resolution goes through `crosslink.resolve_any` — the SAME resolver the build uses to
write each page's `## Sources` block. Importing it read-only is the point: a second
implementation of "does this token resolve" would drift from the first, and then the gate
would be enforcing a rule the product doesn't follow. Zero diff to build/.

This is the cheap, no-model half of "does the recorded answer still stand". It cannot
tell you the answer is still *right* — that is L1's job. It can tell you a citation has
gone dangling, which is the moment a recorded answer starts fabricating provenance.
"""
import json
import os
import re

from wikikb import paths
from wikikb.build import crosslink
from wikikb.ci import Verdict

EVAL = str(paths.EVAL)

# kb: tokens as they appear in goldens and case banks. Deliberately conservative about the
# trailing edge: a token runs until whitespace, a quote, a comma or a closing bracket, so a
# JSON string or a prose sentence both yield the token and nothing after it.
KB_TOKEN_RE = re.compile(r"\bkb:[A-Za-z0-9][A-Za-z0-9._/-]*")
DOMAIN_RE = re.compile(r'"domain"\s*:\s*"([a-z][a-z0-9-]*)"')


def golden_files():
    """Every recorded golden: the .out run recordings plus the .jsonl case banks."""
    if not os.path.isdir(EVAL):
        return []
    return sorted(os.path.join(EVAL, fn) for fn in os.listdir(EVAL)
                  if fn.endswith(".out") or fn.endswith(".jsonl"))



def citation_tokens():
    """[(token, domain-or-None, where)] for every kb: citation in every golden."""
    out = []
    for path in golden_files():
        rel = os.path.relpath(path, os.path.dirname(EVAL))
        with open(path, encoding="utf-8", errors="replace") as fh:
            for n, line in enumerate(fh, 1):
                if "kb:" not in line:
                    continue
                for tok in KB_TOKEN_RE.findall(line):
                    m = DOMAIN_RE.search(line)
                    out.append((tok, m.group(1) if m else None, "%s:%d" % (rel, n)))
    return out


def verify(extra=()):
    """CI-6 — resolve every golden citation; `extra` injects synthetic tokens (probe use).

    A token with a known domain must resolve in THAT domain. A token from a plain-text
    recording, which carries no domain, must resolve in at least one — the recording did
    not record which domain it meant, and inventing one would manufacture failures.
    """
    idx = crosslink.build_ref_index()
    refs = crosslink.build_refs_index()
    all_domains = sorted(idx)
    unresolved = []
    tokens = list(citation_tokens()) + list(extra)
    for tok, domain, where in tokens:
        # A domain that has no reference tier at all is reported as such rather than as a
        # dangling token: resolve_any would return None for every token in it, and "this
        # citation is broken" would send the reader hunting for a note when the real answer
        # is "that whole domain's corpus is missing". (resolve_any itself is total — it
        # does `idx.get(domain) or {}` — so this is about the MESSAGE, not about a crash.)
        if domain and domain not in idx:
            unresolved.append((tok, "%s — no reference tier for this domain" % domain, where))
            continue
        doms = [domain] if domain else all_domains
        if not any(crosslink.resolve_any(tok, d, idx, refs) for d in doms):
            unresolved.append((tok, domain or "any", where))
    if not unresolved:
        return Verdict(True, "%d kb: citations across %d goldens all resolve"
                             % (len(tokens), len(golden_files())))
    return Verdict(False,
                   "golden citation integrity (CI-6): %d citation(s) in the recorded\n"
                   "goldens no longer resolve to a reference note:\n%s\n"
                   "A recorded answer whose citation has gone dangling is fabricating its\n"
                   "own provenance the next time it is served. Either the note moved (fix\n"
                   "the token) or it was removed (re-record the golden with a signed-off\n"
                   "eval commit — CI-9)."
                   % (len(unresolved),
                      "\n".join("  %s (domain %s) at %s" % t for t in unresolved[:20])))


def load_jsonl(path):
    """Case banks are JSONL with `#` comment lines — used by callers that want the records."""
    out = []
    with open(path, encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            if line and not line.startswith("#"):
                out.append(json.loads(line))
    return out
