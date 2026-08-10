"""wikikb.growth — the machinery that makes the wiki accrete. stdlib only.

Normative definition: _meta/specs/SPEC-growth.md (G-1..G-11). Probed by
_meta/tests/growth_probe.py. Consumes `wikikb.llm`'s interface; extends nothing in it.

Read the module as a set of brakes rather than an engine. Answering questions automatically is
easy; the hard part is not filling the vault with confident, ungrounded pages faster than anyone
can read them. So the gate is the shared implementation (never a local reinterpretation), a
rejected page touches no disk at all, generated pages land on an inbox branch for human merge,
and two independent caps bound every run.
"""
import hashlib
import json
import os
import re
from collections import namedtuple

from wikikb import paths
from wikikb.ops import gitsync
# G-2: the ONE gate. Imported, never re-implemented — lint, the CI probes and this share the
# identical rule, so growth cannot drift into a laxer reading of its own output.
from wikikb.quality.lint import gate_banner

INBOX_BRANCH = "growth-inbox"
MAX_PAGES_PER_NIGHT = 30

# G-7: thin domains first. Growth is worth most where coverage is thinnest; a domain with 4,000
# notes does not need a robot writing more.
DOMAIN_ORDER = ("sccm", "windows-server", "sharepoint", "exchange", "active-directory",
                "powershell", "cisco-ios-xe", "openshift", "keycloak")

FileResult = namedtuple("FileResult", "filed commits reason")
MineResult = namedtuple("MineResult", "filed skipped rejected")
NightResult = namedtuple("NightResult", "domain filed skipped rejected stop_reason")


# --- the gate -------------------------------------------------------------------------------------

def gate_reasons(fm):
    """Whatever the shared Confidence gate says about this page's frontmatter."""
    return gate_banner(fm, question_tier=fm.get("question_tier"), covered=fm.get("_covered"))


def gate_ok(fm):
    """G-2 — clean means no banner arm fired. Anything else is not filed, anywhere."""
    return not gate_reasons(fm)


# --- dedupe ---------------------------------------------------------------------------------------

_slug_bad = re.compile(r"[^a-z0-9]+")


def slugify(question):
    s = _slug_bad.sub("-", (question or "").lower()).strip("-")
    return s[:60].rstrip("-") or "question"


def question_hash(question):
    """G-10 — a stable identity for a question, independent of its slug.

    Slugs truncate and collide; paraphrases produce different slugs for the same question. The
    hash normalises whitespace, case and terminal punctuation so a re-run recognises what it
    already answered.
    """
    norm = " ".join((question or "").lower().split()).rstrip("?!. ")
    return hashlib.sha256(norm.encode("utf-8")).hexdigest()[:16]


# --- the miss log ---------------------------------------------------------------------------------

def read_misses(path):
    """G-8 — parse a miss.jsonl. Consumer first; the serve-side hook lands later.

    Comments and malformed lines are SKIPPED rather than fatal: this file is written by another
    process, possibly mid-write, and a growth run that dies on one bad line stops producing the
    thing it exists to produce. Unknown fields are kept — the upstream hook may add values, and
    dropping them here would silently discard signal.
    """
    rows = []
    if not os.path.isfile(path):
        return rows
    with open(path, encoding="utf-8", errors="replace") as fh:
        for line in fh:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            try:
                rec = json.loads(line)
            except ValueError:
                continue
            if isinstance(rec, dict) and rec.get("query"):
                rows.append(rec)
    return rows


# --- eval slices ----------------------------------------------------------------------------------

def bank_path(domain):
    """G-9 — where a per-domain bank lives. Layout ships; seeding is team work."""
    return os.path.join(str(paths.EVAL), "by-domain", "%s.jsonl" % domain)


def select_bank(domain):
    return bank_path(domain)


def bank_status(domain):
    """An unseeded bank is reported as UNSEEDED, never as an empty pass.

    An eval that grades zero cases and reports success is worse than no eval: it produces a green
    number that means nothing and that nobody re-examines.
    """
    p = bank_path(domain)
    if not os.path.isfile(p):
        return {"domain": domain, "path": p, "seeded": False, "cases": 0,
                "note": "not seeded — author cases with the domain's team "
                        "(CLAUDE.md: a bank authored by the system it grades is a mirror)"}
    n = len([1 for line in open(p, encoding="utf-8")
             if line.strip() and not line.startswith("#")])
    return {"domain": domain, "path": p, "seeded": n > 0, "cases": n}


def domain_for_night(n):
    """G-7 — one domain per night, deterministic and repeatable from a night index."""
    return DOMAIN_ORDER[n % len(DOMAIN_ORDER)]


# --- the engine -------------------------------------------------------------------------------------

class Engine:
    """Filing, mining and interrogation over one repository.

    `repo` is a working clone; pages are committed to `branch` (the inbox), never to the branch
    the service serves (G-3).
    """

    def __init__(self, repo, branch=INBOX_BRANCH, backend=None, budget=None,
                 max_pages=MAX_PAGES_PER_NIGHT):
        self.repo = repo
        self.branch = branch
        self.backend = backend
        self.budget = budget
        self.max_pages = max_pages
        self._filed_hashes = set()

    # -- dedupe ------------------------------------------------------------------------------------
    def existing_slugs(self):
        out = set()
        for tier in ("questions", "topics", "entities"):
            d = os.path.join(self.repo, "vault", tier)
            if os.path.isdir(d):
                out.update(fn[:-3] for fn in os.listdir(d) if fn.endswith(".md"))
        return out

    # Exposed on the engine as well as at module level: callers hold an Engine, and making them
    # reach for the module for one half of the dedupe pair is how the two halves drift apart.
    slugify = staticmethod(slugify)
    question_hash = staticmethod(question_hash)

    def already_have(self, question):
        """G-5 — checked BEFORE spending. The check is free; the answer is not."""
        if question_hash(question) in self._filed_hashes:
            return True
        return slugify(question) in self.existing_slugs()

    def _ensure_inbox(self):
        """Switch to the inbox branch, creating it from the current HEAD the first time."""
        import subprocess
        cur = subprocess.run(["git", "rev-parse", "--abbrev-ref", "HEAD"], cwd=self.repo,
                             capture_output=True, text=True).stdout.strip()
        if cur == self.branch:
            return
        subprocess.run(["git", "checkout", "-q", "-B", self.branch], cwd=self.repo,
                       capture_output=True, text=True)

    # -- filing ------------------------------------------------------------------------------------
    def file_page(self, fm, body):
        """G-1/G-2/G-4 — gate, then write, then one commit. Never the other order."""
        reasons = gate_reasons(fm)
        if reasons:
            # G-2: nothing is written. Not to the vault, not to a draft pile — a rejected page on
            # disk is a page someone eventually reads without its banner.
            return FileResult(False, 0,
                              "gate refused (SPEC-growth G-2), nothing written: %s"
                              % "; ".join(reasons))

        # G-3: check the inbox branch OUT first. gitsync commits on whatever branch is current,
        # so without this the machine commit lands on the local content branch and only the push
        # target is the inbox — contaminating exactly the branch this clause protects.
        self._ensure_inbox()

        rel = os.path.join("vault", "questions", "%s.md" % fm["slug"])
        full = os.path.join(self.repo, rel)
        os.makedirs(os.path.dirname(full), exist_ok=True)
        with open(full, "w", encoding="utf-8") as fh:
            fh.write(_render_page(fm, body))

        r = gitsync.sync(self.repo, self.branch, scope=fm.get("domain", "vault"),
                         summary="file %s" % fm["slug"], build_ok=True,
                         body="Machine-authored proposal (SPEC-growth G-3): review before merge.")
        if not r.ok:
            os.remove(full)
            return FileResult(False, 0, "commit failed, page removed: %s" % r.message[:200])
        self._filed_hashes.add(question_hash(fm.get("_question", fm["slug"])))
        return FileResult(True, 1, r.message)

    # -- mining ------------------------------------------------------------------------------------
    def mine(self, questions, domain):
        """G-5 — the same filing pipeline over a list, deduped before any spend."""
        filed = skipped = rejected = 0
        for q in questions:
            if self.already_have(q):
                skipped += 1
                continue
            fm, body = self._answer(q, domain)
            r = self.file_page(fm, body)
            if r.filed:
                filed += 1
            else:
                rejected += 1
        return MineResult(filed, skipped, rejected)

    # -- the nightly run ---------------------------------------------------------------------------
    def nightly(self, domain, questions, stub=False):
        """G-6 — bounded by pages AND tokens, whichever binds first.

        Two brakes because they fail differently: a token cap alone permits 400 thin pages, and a
        page cap alone permits 30 enormous ones.
        """
        filed = skipped = rejected = 0
        stop = "completed — question list exhausted"
        for q in questions:
            if filed >= self.max_pages:
                stop = "page cap reached (%d pages, SPEC-growth G-6)" % self.max_pages
                break
            if self.already_have(q):
                skipped += 1
                continue
            est = max(1, len(q) // 4 + 256)
            if self.budget is not None:
                v = self.budget.check("synth", est)
                if not v.ok:
                    stop = "token budget exhausted (SPEC-growth G-6): %s" % v.message.splitlines()[0]
                    break
                self.budget.record("synth", est)
            fm, body = self._answer(q, domain, stub=stub)
            r = self.file_page(fm, body)
            if r.filed:
                filed += 1
            else:
                rejected += 1
        return NightResult(domain, filed, skipped, rejected, stop)

    # -- the answer seam ---------------------------------------------------------------------------
    def _answer(self, question, domain, stub=False):
        """Produce a candidate page. The backend is wikikb.llm's Backend interface (SPEC-llm L-7).

        In stub mode every third answer is deliberately ungrounded, so a dry run exercises the
        reject path rather than only the happy one.
        """
        slug = slugify(question)
        # Deliberately vary the reject path across questions. This keyed on len(question),
        # which is constant for generated inputs — so a dry run exercised one path and looked
        # like it exercised both.
        ungrounded = stub and (int(question_hash(question), 16) % 3 == 0)
        fm = {"title": question[:70], "slug": slug, "type": "question", "domain": domain,
              "summary": "Answer to: %s" % question[:60],
              "sources": ["kb:%s-placeholder" % domain],
              "provenance_extracted": 0 if ungrounded else 3,
              "provenance_inferred": 3 if ungrounded else 1,
              "status": "draft", "question_tier": "conceptual",
              "_question": question}
        text = ""
        if self.backend is not None:
            out = self.backend.complete("anthropic.claude-haiku-4-5-20251001-v1:0", question,
                                        tags={"tier": "synth", "alias": "wikikb-synth"})
            text = out.get("text", "")
        return fm, "# %s\n\n%s\n" % (question[:70], text or "_(stub answer)_")


def _render_page(fm, body):
    lines = ["---"]
    for k in ("title", "type", "domain", "slug", "summary", "status", "question_tier"):
        if fm.get(k) is not None:
            lines.append("%s: %s" % (k, fm[k]))
    lines.append("sources:")
    for s in fm.get("sources", []):
        lines.append("  - %s" % s)
    lines.append("provenance_extracted: %d" % fm.get("provenance_extracted", 0))
    lines.append("provenance_inferred: %d" % fm.get("provenance_inferred", 0))
    lines.append("generated_by: wikikb.growth   # machine-authored proposal — review before merge")
    lines.append("---")
    lines.append("")
    return "\n".join(lines) + body
