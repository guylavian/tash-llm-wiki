#!/usr/bin/env python3
"""origins.py — what produced which note, and how to take both away together. stdlib, no network.

An ORIGIN is anything outside the vault that gets converted INTO the vault:

    kind "file"    an uploaded/dropped document  -> _sources/<domain>/_raw/pdfs/<name>.pdf
    kind "source"  a watchlist website           -> _sources/<domain>/_raw/web/<slug>.{md,json}

Both feed the same chain (`*_to_corpus` -> `corpus_to_vault` -> `build`) and both come out the far
end as immutable reference notes under `reference/<domain>/`. What was missing until now is the
EDGE: nothing recorded that `server-guide.pdf` became those nine notes. So removing a source
removed a line from a JSON file and left everything it had produced behind, indistinguishable from
notes nobody could account for — and the only documented way to withdraw it was to hand-retract
each page by name.

This module is that edge, plus the operation it makes possible:

    register()      an origin exists (an upload landed, a source was added)
    sync_domain()   after a corpus->vault fold: THIS origin produced THESE notes
    purge()         delete an origin AND everything downstream of it, in one act

WHERE THE MAPPING COMES FROM, AND WHY NOT FROM GUESSWORK. Each corpus record carries
`origin_kind` + `origin_ref` (stamped by `pdf_to_corpus` / `web_to_corpus`, which are the only
places that still know which file or URL a record came from). `corpus_to_vault` is what NAMES the
reference note, so it is what writes the mapping — one place, at the moment the fact exists.
Re-deriving it later from slug shapes would be a heuristic, and a heuristic that decides what to
DELETE is not one worth having. Records with no origin stamp (the 800 pre-existing Keycloak notes,
anything harvested before this file existed) simply have no row: they are unaccounted for, which is
honest, rather than being attributed to a guess.

PURGE IS DESTRUCTIVE AND SAYS SO. It removes, in order: the reference notes, the corpus records +
their body files, the raw-tier file(s), the scrape ledger rows (a source's crawl history — see
below), and finally the ledger row itself. It does NOT rewrite synthesis pages that cited those
notes: a page's claim and its provenance are an authored thing, so purge REPORTS every citing page
(`dependents`) and leaves Operation: RETRACT to a human. A dangling citation that is reported is
strictly better than a silent edit to someone's prose.

THE SCRAPE LEDGER ROWS GO TOO, and that is not incidental. `vault/_meta/scrape-state.json` records
"(source, crawl) processed" as permanently true. Purging a source's notes while keeping those rows
would mean a re-added source harvests NOTHING — every crawl already marked done — so the deletion
would look reversible and not be. Dropping them makes re-adding the source a real re-harvest.

DRY RUN IS THE DEFAULT SHAPE. `plan()` computes the full blast radius and touches nothing; `purge()`
takes that plan and executes it. Every caller (HTTP, CLI) can therefore show what would go before it
goes, and the HTTP layer's `?dry_run=true` is the same code path, not a second implementation.
"""
import hashlib
import json
import os
import re
import tempfile
import time

from wikikb import paths

VERSION = 1
KINDS = ("file", "source")
# Bounded like every other network-reachable list here: /files can append to this ledger, and an
# unbounded one is an unbounded scan on every list call.
MAX_ORIGINS = 20000


class OriginError(ValueError):
    """Bad kind/ref, unknown id, or a target outside the vault. Surfaced as text — 400/404 over
    HTTP, a SystemExit line on the CLI."""


# --- identity -----------------------------------------------------------------------------------

def origin_id(kind, domain, ref):
    """The stable id for an origin — `sha1(kind|domain|ref)[:12]`.

    DERIVED, not minted, and that is the point: a PDF dropped into `_raw/pdfs/` by hand (no API call,
    no registration) gets the SAME id as one uploaded through `POST /files`, so `GET /files` can
    list both and `DELETE /files/<id>` can remove either. A uuid would have made the id an artifact
    of how the file arrived, leaving hand-dropped files permanently unaddressable.
    """
    if kind not in KINDS:
        raise OriginError("kind must be one of %s (got %r)" % (", ".join(KINDS), kind))
    key = "%s|%s|%s" % (kind, domain or "", ref or "")
    return hashlib.sha1(key.encode("utf-8")).hexdigest()[:12]


ID_RE = re.compile(r"^[0-9a-f]{12}$")


# --- the file -----------------------------------------------------------------------------------

def _blank():
    return {"version": VERSION, "origins": []}


def load(path=None):
    """The ledger. A missing file is an empty ledger — a vault that has ingested nothing is normal.

    A CORRUPT one raises rather than reading as empty: "nothing has been ingested" and "your ledger
    is unparseable" must not look the same, or a bad hand-edit would present as a purge that
    silently found nothing to delete.
    """
    p = str(path or paths.ORIGINS)
    if not os.path.isfile(p):
        return _blank()
    try:
        with open(p, encoding="utf-8") as fh:
            doc = json.load(fh)
    except (OSError, ValueError) as e:
        raise OriginError("cannot read the origin ledger %s: %s" % (p, e))
    if not isinstance(doc, dict) or not isinstance(doc.get("origins"), list):
        raise OriginError('%s: expected {"version":1,"origins":[...]}' % p)
    return doc


def save(doc, path=None):
    """Atomic write (tmp + os.replace) — same rule as every other vault-resident JSON here: a job
    runner can be folding a corpus in while the API lists the ledger, and a torn read would take the
    listing down with a parse error."""
    p = str(path or paths.ORIGINS)
    os.makedirs(os.path.dirname(p) or ".", exist_ok=True)
    doc["version"] = VERSION
    fd, tmp = tempfile.mkstemp(dir=os.path.dirname(p) or ".", prefix=".origins-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as fh:
            json.dump(doc, fh, ensure_ascii=False, indent=2)
            fh.write("\n")
        os.replace(tmp, p)
    except BaseException:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise
    return p


def update(mutate, path=None):
    """Load fresh -> mutate -> save. **The only supported way to write the ledger.**

    Same rule, and the same past bug, as `scrape/state.py`: this file has independently-written
    halves (an upload registers a row; a fold-in rewrites that row's notes), and a caller holding a
    stale in-memory copy would roll the other half back on save.
    """
    doc = load(path)
    mutate(doc)
    save(doc, path)
    return doc


# --- reading ------------------------------------------------------------------------------------

def _rows(doc):
    return [r for r in doc.get("origins", []) if isinstance(r, dict)]


def list_origins(kind=None, domain=None, path=None):
    out = []
    for r in _rows(load(path)):
        if kind and r.get("kind") != kind:
            continue
        if domain and r.get("domain") != domain:
            continue
        out.append(r)
    return out


def get(origin_id_, path=None):
    """One row by id, or None."""
    for r in _rows(load(path)):
        if r.get("id") == origin_id_:
            return r
    return None


# --- writing ------------------------------------------------------------------------------------

def register(kind, domain, ref, path=None, **meta):
    """Record that an origin EXISTS, before it has produced anything. Idempotent — a re-upload
    updates the row's metadata rather than adding a second one.

    Called at the moment the raw material lands (upload, watchlist add), NOT at fold-in time, so a
    file that fails extraction is still listable and still deletable. An origin that only appeared
    once its conversion succeeded would leave a broken PDF sitting in the raw tier with no id and no
    way to remove it through the API that put it there.
    """
    oid = origin_id(kind, domain, ref)
    today = time.strftime("%Y-%m-%d")

    def mutate(doc):
        for r in _rows(doc):
            if r.get("id") == oid:
                r.update({k: v for k, v in meta.items() if v is not None})
                r["updated"] = today
                return
        if len(doc["origins"]) >= MAX_ORIGINS:
            raise OriginError("origin ledger full (%d); purge some before adding more" % MAX_ORIGINS)
        row = {"id": oid, "kind": kind, "domain": domain, "ref": ref,
               "added": today, "updated": today, "notes": [], "corpus_urls": []}
        row.update({k: v for k, v in meta.items() if v is not None})
        doc["origins"].append(row)

    update(mutate, path)
    return get(oid, path)


def forget(origin_id_, path=None):
    """Drop the LEDGER ROW only — no files. The bookkeeping half of `purge()`, split out because
    `sources.remove()` needs it on its own when a watchlist entry never harvested anything."""
    removed = [None]

    def mutate(doc):
        keep = []
        for r in _rows(doc):
            if r.get("id") == origin_id_ and removed[0] is None:
                removed[0] = r
            else:
                keep.append(r)
        doc["origins"] = keep

    update(mutate, path)
    return removed[0]


TRACED = ("notes", "corpus_urls", "raw_stems")


def sync_domain(domain, mapping, path=None):
    """Record the fold-in result for ONE domain: `mapping` is {(kind, ref): {"notes":[relpaths],
    "corpus_urls":[urls], "raw_stems":[stems]}} for every origin the corpus index accounts for.

    AUTHORITATIVE FOR THIS DOMAIN, because `corpus_to_vault` regenerates the whole reference tier
    from the whole corpus index on every `--apply`: an origin present in the ledger but absent from
    `mapping` no longer accounts for any note, so its lists are EMPTIED rather than left holding
    slugs that were deleted or renamed. (The row itself survives — the raw file may still be sitting
    there awaiting a fixed extractor, and dropping the row would strand it exactly as before.)
    Origins of other domains are untouched.

    Returns the number of rows whose note list actually moved.
    """
    today = time.strftime("%Y-%m-%d")
    changed = [0]

    def mutate(doc):
        seen = set()
        for r in _rows(doc):
            if r.get("domain") != domain:
                continue
            key = (r.get("kind"), r.get("ref"))
            seen.add(key)
            got = mapping.get(key) or {}
            fresh = {f: sorted(set(got.get(f) or [])) for f in TRACED}
            if any(r.get(f) != fresh[f] for f in TRACED):
                r.update(fresh)
                r["updated"] = today
                changed[0] += 1
        # Origins the corpus knows about that were never registered: a PDF dropped straight into
        # _raw/pdfs/ and ingested from the CLI never passed through register(). Backfilling the row
        # here is what makes the CLI path and the API path produce the same, listable, deletable
        # state — the alternative is a note tier only half of which can be traced.
        for (kind, ref), got in sorted(mapping.items(), key=lambda kv: (kv[0][0], kv[0][1] or "")):
            if (kind, ref) in seen:
                continue
            if len(doc["origins"]) >= MAX_ORIGINS:
                break
            row = {"id": origin_id(kind, domain, ref), "kind": kind, "domain": domain, "ref": ref,
                   "added": today, "updated": today,
                   "discovered": True}     # never seen by register() — found by tracing the corpus
            row.update({f: sorted(set(got.get(f) or [])) for f in TRACED})
            if kind == "file":
                row["path"] = ref
                row["name"] = os.path.basename(ref)
            doc["origins"].append(row)
            changed[0] += 1

    update(mutate, path)
    return changed[0]


# --- the blast radius ---------------------------------------------------------------------------

def _in_vault(abs_path):
    """True when `abs_path` really resolves inside the vault. Belt-and-braces before any unlink:
    the ledger is a JSON file a human can edit, so a `ref` of `../../etc/passwd` is reachable input
    to a delete path, and shape checks upstream are not a substitute for resolving the symlinks that
    actually exist on disk."""
    root = os.path.realpath(str(paths.WIKI)) + os.sep
    return os.path.realpath(abs_path).startswith(root)


def raw_files(row):
    """The raw-tier file(s) an origin owns, vault-relative.

    A file origin is one document (plus its `.txt` sibling when a pre-extracted one was shipped for
    the sealed-box path). A SOURCE origin is every page it harvested — which for `match: prefix` is
    many, each under its own URL-derived slug — and each page is a `<slug>.md` + `<slug>.json` PAIR.
    The two always go together: deleting a body and keeping its sidecar leaves `web_to_corpus`
    reporting a permanent orphan, and the reverse leaves a sidecar claiming a body that is gone.

    `raw_stems` is recorded at fold-in time (each corpus record carries the stem `scrape.py` wrote),
    never recomputed from the source URL here — for a prefix source the source URL is not the page
    URL, so re-deriving would find one file and miss the other twenty.
    """
    out = []
    kind, domain = row.get("kind"), row.get("domain")
    if kind == "file":
        rel = row.get("path") or row.get("ref")
        if rel:
            out.append(rel)
            stem, ext = os.path.splitext(rel)
            if ext.lower() == ".pdf":
                out.append(stem + ".txt")          # the sealed-box pre-extraction, if it exists
    elif kind == "source":
        for stem in sorted(set(row.get("raw_stems") or [])):
            base = "_sources/%s/_raw/web/%s" % (domain, stem)
            out += [base + ".md", base + ".json"]
    return [p for p in out if p]


def citing_pages(note_rels):
    """Synthesis pages that link to any of `note_rels` — the DEPENDENTS a purge would strand.

    Matches the generated `## Sources` wikilinks `crosslink.py` writes (`[[note-slug]]` /
    `[[note-slug|Title]]`), which is the edge that actually connects a page to a reference note.
    Reported, never rewritten: see the module docstring.
    """
    slugs = {os.path.splitext(os.path.basename(r))[0] for r in note_rels}
    if not slugs:
        return []
    hits = []
    for d in paths.PAGE_DIRS:
        full = os.path.join(str(paths.WIKI), d)
        if not os.path.isdir(full):
            continue
        for fn in sorted(os.listdir(full)):
            if not fn.endswith(".md"):
                continue
            p = os.path.join(full, fn)
            try:
                with open(p, encoding="utf-8", errors="replace") as fh:
                    text = fh.read()
            except OSError:
                continue
            found = sorted(s for s in slugs
                           if re.search(r"\[\[%s(?:\|[^\]\n]*)?\]\]" % re.escape(s), text))
            if found:
                hits.append({"page": "%s/%s" % (d, fn[:-3]), "notes": found})
    return hits


def plan(row):
    """Everything `purge(row)` would remove. Reads only.

    Returns {"id","kind","domain","ref","notes","raw","corpus_records","corpus_bodies",
             "scrape_rows","dependents"} — all vault-relative except `corpus_*`, which live in the
    staging corpus (repo-relative, outside the vault by default).
    """
    domain = row.get("domain")
    notes = [n for n in (row.get("notes") or [])
             if os.path.isfile(os.path.join(str(paths.WIKI), n))]
    raw = [r for r in raw_files(row) if os.path.isfile(os.path.join(str(paths.WIKI), r))]
    urls = set(row.get("corpus_urls") or [])
    records, bodies = [], []
    idx = os.path.join(str(paths.CORPORA), domain or "", "index.jsonl")
    if urls and os.path.isfile(idx):
        for rec in _read_index(idx):
            if rec.get("url") in urls:
                records.append(rec.get("url"))
                bf = rec.get("body_file")
                if bf and os.path.isfile(os.path.join(str(paths.CORPORA), domain, bf)):
                    bodies.append(bf)
    scrape_rows = _scrape_state_keys(row) if row.get("kind") == "source" else []
    return {"id": row.get("id"), "kind": row.get("kind"), "domain": domain, "ref": row.get("ref"),
            "notes": notes, "raw": raw, "corpus_records": records, "corpus_bodies": bodies,
            "scrape_rows": scrape_rows, "dependents": citing_pages(notes)}


def _read_index(idx):
    out = []
    try:
        with open(idx, encoding="utf-8") as fh:
            for line in fh:
                line = line.strip()
                if not line:
                    continue
                try:
                    out.append(json.loads(line))
                except ValueError:
                    continue                       # a hand-mangled line must not block a purge
    except OSError:
        pass
    return out


def _scrape_state_keys(row):
    """This source's key in scrape-state.json, if it has crawl history. The ledger is keyed by the
    canonical source URL (the match mode rides INSIDE the row), so there is at most one."""
    from wikikb.scrape import state as statemod
    try:
        doc = statemod.load()
    except Exception:                              # noqa: BLE001 — a corrupt ledger is the scraper's
        return []                                   # problem to report, not a reason to block a purge
    ref = row.get("ref") or ""
    return [ref] if ref in (doc.get("sources") or {}) else []


# --- the destructive half -----------------------------------------------------------------------

def purge(row, path=None, keep_row=False):
    """Execute `plan(row)`: delete the notes, the corpus records + bodies, the raw file(s), the
    scrape ledger rows, and (unless `keep_row`) the ledger row itself.

    ORDER MATTERS. Notes first, then the corpus, then the raw material — i.e. downstream before
    upstream. Interrupted halfway, the vault is left in a state the ordinary chain repairs: raw
    material still present with its derived notes gone is exactly "not yet ingested", which the next
    `POST /ingest/<domain>` fixes. The reverse order would leave notes in the immutable tier that
    nothing on disk can any longer account for — unrepairable except by hand.

    Returns the executed plan with a `removed` count per category.
    """
    p = plan(row)
    wiki = str(paths.WIKI)
    removed = {"notes": 0, "raw": 0, "corpus_records": 0, "corpus_bodies": 0, "scrape_rows": 0}

    for rel in p["notes"]:
        target = os.path.join(wiki, rel)
        if _in_vault(target) and _unlink(target):
            removed["notes"] += 1

    domain = p["domain"]
    if p["corpus_records"]:
        idx = os.path.join(str(paths.CORPORA), domain, "index.jsonl")
        drop = set(p["corpus_records"])
        kept = [r for r in _read_index(idx) if r.get("url") not in drop]
        _rewrite_index(idx, kept)
        removed["corpus_records"] = len(drop)
    for bf in p["corpus_bodies"]:
        if _unlink(os.path.join(str(paths.CORPORA), domain, bf)):
            removed["corpus_bodies"] += 1

    for rel in p["raw"]:
        target = os.path.join(wiki, rel)
        if _in_vault(target) and _unlink(target):
            removed["raw"] += 1

    if p["scrape_rows"]:
        from wikikb.scrape import state as statemod

        def mutate(doc):
            for k in p["scrape_rows"]:
                statemod.forget(doc, k)            # its own verb: one place knows the row shape

        try:
            statemod.update(mutate)
            removed["scrape_rows"] = len(p["scrape_rows"])
        except Exception:                          # noqa: BLE001 — the files are already gone; a
            pass                                    # ledger write failure must not fake a failed purge

    if not keep_row:
        forget(row.get("id"), path)
    else:
        def clear(doc):
            for r in _rows(doc):
                if r.get("id") == row.get("id"):
                    r["notes"], r["corpus_urls"] = [], []
                    r["updated"] = time.strftime("%Y-%m-%d")
        update(clear, path)

    p["removed"] = removed
    p["row_kept"] = bool(keep_row)
    return p


def _unlink(target):
    try:
        os.unlink(target)
        return True
    except OSError:
        return False


def _rewrite_index(idx, records):
    """Rewrite index.jsonl atomically. Not an in-place edit: the job runner may be reading it, and a
    truncated corpus index is the one file whose partial state destroys a ground-truth tier on the
    next `corpus_to_vault --apply`."""
    d = os.path.dirname(idx) or "."
    fd, tmp = tempfile.mkstemp(dir=d, prefix=".index-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as fh:
            for r in records:
                fh.write(json.dumps(r, ensure_ascii=False) + "\n")
        os.replace(tmp, idx)
    except BaseException:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise


# --- discovery: raw files nobody registered ------------------------------------------------------

PDF_DIR = ("_sources", "%s", "_raw", "pdfs")


def scan_files(domain=None):
    """Every document sitting in a domain's PDF staging dir, as origin-shaped dicts.

    `GET /files` is the union of THIS and the ledger, because the two answer different halves of
    "what files does this vault have?": the ledger knows what a file produced, the disk knows what is
    actually there. A file present on disk with no ledger row is not yet ingested; a row with no file
    is an origin whose raw material was removed out from under it. Both are real states an operator
    needs to see, and neither is visible from one source alone.
    """
    wiki = str(paths.WIKI)
    doms = [domain] if domain else _domains_with_raw(wiki)
    out = []
    for dom in doms:
        d = os.path.join(wiki, "_sources", dom, "_raw", "pdfs")
        if not os.path.isdir(d):
            continue
        for fn in sorted(os.listdir(d)):
            if fn.startswith("."):
                continue
            full = os.path.join(d, fn)
            if not os.path.isfile(full):
                continue
            rel = "_sources/%s/_raw/pdfs/%s" % (dom, fn)
            try:
                st = os.stat(full)
            except OSError:
                continue
            out.append({"id": origin_id("file", dom, rel), "kind": "file", "domain": dom,
                        "ref": rel, "path": rel, "name": fn,
                        "bytes": st.st_size, "mtime": int(st.st_mtime)})
    return out


def _domains_with_raw(wiki):
    base = os.path.join(wiki, "_sources")
    if not os.path.isdir(base):
        return []
    return sorted(d for d in os.listdir(base) if os.path.isdir(os.path.join(base, d)))


def files_view(domain=None, path=None):
    """The merged file listing `GET /files` serves: on-disk staging joined to the ledger by id.

    `status` is derived, never stored — a stored status is a second source of truth that goes stale
    the moment someone deletes a file in Obsidian:
        pending   on disk, no notes yet (never ingested, or extraction failed)
        ingested  on disk, produced notes
        missing   ledger row whose raw file is gone (notes may still be standing)
    """
    on_disk = {r["id"]: r for r in scan_files(domain)}
    rows = {r["id"]: r for r in list_origins(kind="file", domain=domain, path=path)}
    out = []
    for oid in sorted(set(on_disk) | set(rows)):
        disk, row = on_disk.get(oid), rows.get(oid, {})
        item = dict(row)
        item.update({k: v for k, v in (disk or {}).items() if v is not None})
        item["id"] = oid
        item.setdefault("notes", [])
        item["note_count"] = len(item.get("notes") or [])
        item["on_disk"] = bool(disk)
        item["status"] = ("missing" if not disk else
                          "ingested" if item["note_count"] else "pending")
        out.append(item)
    return out
