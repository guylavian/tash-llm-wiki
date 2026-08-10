#!/usr/bin/env python3
"""origins_probe.py — the file/source -> reference-note trace, and deleting both together.

stdlib only, NO network, TEMP DIRS ONLY. Every case runs inside its own throwaway vault via
`WIKIKB_VAULT_ROOT` + `WIKIKB_CORPORA_DIR`, never the live tree — this probe's subject is a
DELETE path, so pointing it at real content would be the one mistake it exists to prevent.

WHAT IS ACTUALLY BEING ASSERTED. `origins.py` decides what a deletion removes, and it decides it
from a mapping written by `corpus_to_vault` out of stamps left by `pdf_to_corpus` /
`web_to_corpus`. That is four modules and three file formats between "a PDF arrived" and "these
nine notes go". Each case below pins one joint in that chain:

  1. the id is DERIVED, so a hand-dropped file and an uploaded one are the same file;
  2. the stamps survive the corpus round trip (a PDF that splits into many records still traces
     back to ONE document, and the notes are named by corpus_to_vault, not guessed);
  3. a purge removes notes + corpus records + bodies + the raw file, and removes ONLY that
     origin's — the neighbour must survive untouched;
  4. untraceable records (no origin stamp — every note harvested before this existed) are never
     attributed to anyone, so they can never be swept up by someone else's deletion;
  5. citing pages are REPORTED and left alone;
  6. `plan()` and `purge()` agree, and `plan()` writes nothing;
  7. a source purge takes every page a `match: prefix` entry harvested — both files of each
     <slug>.md/<slug>.json pair — plus the crawl-history rows, without which re-adding the source
     would harvest nothing and the deletion would only LOOK reversible;
  8. `sync_domain` is authoritative per domain: an origin whose records vanished has its note list
     emptied rather than left pointing at deleted files — and it does not touch other domains.

Usage:  python3 _meta/tests/origins_probe.py
Exit code: 0 = all pass, 1 = a case failed.
"""
import json
import os
import shutil
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
META = os.path.dirname(HERE)
sys.path.insert(0, META)

checks = []


def check(name, ok, detail=""):
    checks.append((name, ok))
    print("  %s  %s%s" % ("PASS" if ok else "FAIL", name, ("  — " + detail) if detail and not ok else ""))


def run(env, *argv):
    """One `python3 -m wikikb <tool>` step inside the throwaway vault."""
    p = subprocess.run([sys.executable, "-m", "wikikb"] + list(argv), cwd=META, env=env,
                       capture_output=True, text=True, errors="replace")
    if p.returncode != 0:
        raise AssertionError("step %s failed (exit %d):\n%s" % (argv[0], p.returncode,
                                                                (p.stdout + p.stderr)[-1200:]))
    return p.stdout


def make_vault():
    """A fresh vault + corpus staging dir, with one declared domain. Returns (tmp, env)."""
    tmp = tempfile.mkdtemp(prefix="origins-probe-")
    env = {**os.environ,
           "PYTHONPATH": META + os.pathsep + os.environ.get("PYTHONPATH", ""),
           "PYTHONIOENCODING": "utf-8",
           "WIKIKB_VAULT_ROOT": os.path.join(tmp, "vault"),
           "WIKIKB_CORPORA_DIR": os.path.join(tmp, "corpora"),
           "WIKIKB_MODE": "airgapped"}
    run(env, "bootstrap")
    run(env, "domains", "--add", "demo", "--areas", "widgets",
        "--new-area", "widgets=widget configuration and troubleshooting")
    return tmp, env


def stage(env, name, text):
    """Drop a pre-extracted document into the staging tier. `.txt` is the sealed-box extraction
    path, so this probe needs no poppler on the box running it."""
    d = os.path.join(env["WIKIKB_VAULT_ROOT"], "_sources", "demo", "_raw", "pdfs")
    os.makedirs(d, exist_ok=True)
    with open(os.path.join(d, name), "w", encoding="utf-8") as fh:
        fh.write(text)
    return d


def ingest(env, src):
    run(env, "pdf_to_corpus", "--src", src, "--domain", "demo", "--append", "--apply")
    run(env, "corpus_to_vault", "--domain", "demo", "--apply")


def ledger(env):
    p = os.path.join(env["WIKIKB_VAULT_ROOT"], "_meta", "origins.json")
    if not os.path.isfile(p):
        return []
    with open(p, encoding="utf-8") as fh:
        return json.load(fh)["origins"]


def notes_on_disk(env):
    d = os.path.join(env["WIKIKB_VAULT_ROOT"], "reference", "demo")
    return sorted(os.listdir(d)) if os.path.isdir(d) else []


def corpus_urls(env):
    p = os.path.join(env["WIKIKB_CORPORA_DIR"], "demo", "index.jsonl")
    if not os.path.isfile(p):
        return []
    with open(p, encoding="utf-8") as fh:
        return sorted(json.loads(l)["url"] for l in fh if l.strip())


# --- the cases ---------------------------------------------------------------------------------

def case_trace_and_purge():
    tmp, env = make_vault()
    try:
        # A one-section doc and a MULTI-section one: the second proves a document that fans out
        # into several records still traces back to a single origin, which is the case where
        # "delete the file" could most easily leave notes behind.
        src = stage(env, "alpha.txt", "Alpha Guide\n\nThe alpha widget uses port 9443.\n")
        stage(env, "beta.txt",
              "\n".join(["Beta Guide Chapter One\n\nBeta setup.\n"] * 2 +
                        ["\fBeta Guide Chapter Two\n\nBeta tuning.\n"] * 2))
        ingest(env, src)

        rows = {os.path.basename(r["ref"]): r for r in ledger(env)}
        check("both documents are traced, keyed by their vault-relative path",
              set(rows) == {"alpha.txt", "beta.txt"}, "rows=%s" % sorted(rows))
        check("every traced note actually exists on disk",
              all(os.path.isfile(os.path.join(env["WIKIKB_VAULT_ROOT"], n))
                  for r in rows.values() for n in r["notes"]),
              "notes=%s" % {k: v["notes"] for k, v in rows.items()})

        # The id must be derivable from (kind, domain, path) alone — that is what makes a file
        # dropped in by hand addressable without ever having been registered.
        from wikikb import origins
        want = origins.origin_id("file", "demo", "_sources/demo/_raw/pdfs/alpha.txt")
        check("id is DERIVED from kind|domain|path (a hand-dropped file is addressable)",
              rows["alpha.txt"]["id"] == want, "got=%s want=%s" % (rows["alpha.txt"]["id"], want))

        before_notes, before_urls = notes_on_disk(env), corpus_urls(env)
        alpha_notes = set(rows["alpha.txt"]["notes"])
        beta_notes = set(rows["beta.txt"]["notes"])

        # plan() must not write.
        out = run(env, "files", "--remove", rows["alpha.txt"]["id"], "--dry-run", "--json")
        planned = json.loads(out)
        check("--dry-run changes nothing on disk",
              notes_on_disk(env) == before_notes and corpus_urls(env) == before_urls
              and os.path.isfile(os.path.join(src, "alpha.txt")))
        check("--dry-run's plan is exactly alpha's notes",
              set(planned["notes"]) == alpha_notes,
              "planned=%s alpha=%s" % (sorted(planned["notes"]), sorted(alpha_notes)))

        purged = json.loads(run(env, "files", "--remove", rows["alpha.txt"]["id"], "--json"))
        check("purge removes the plan it reported",
              set(purged["notes"]) == alpha_notes and purged["removed"]["raw"] == 1,
              "purged=%s" % purged.get("removed"))
        left = set("reference/demo/" + n for n in notes_on_disk(env))
        check("ONLY alpha's notes went — the neighbour survives untouched",
              left == beta_notes, "left=%s beta=%s" % (sorted(left), sorted(beta_notes)))
        check("alpha's corpus records went, beta's stayed",
              corpus_urls(env) == sorted(set(before_urls) - set(rows["alpha.txt"]["corpus_urls"])),
              "urls=%s" % corpus_urls(env))
        check("the raw file is gone and the neighbour's is not",
              not os.path.isfile(os.path.join(src, "alpha.txt"))
              and os.path.isfile(os.path.join(src, "beta.txt")))
        check("the ledger row is gone", [r for r in ledger(env) if r["id"] == rows["alpha.txt"]["id"]] == [])
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def case_untraceable_records_are_never_attributed():
    """A corpus record with NO origin stamp — every note harvested before the trace existed — must
    belong to nobody, so no deletion can ever sweep it up."""
    tmp, env = make_vault()
    try:
        src = stage(env, "alpha.txt", "Alpha Guide\n\nThe alpha widget uses port 9443.\n")
        ingest(env, src)

        # Hand-append a legacy-shaped record (no origin_kind/origin_ref), as a pre-trace harvest
        # would have left it, then re-fold.
        cdir = os.path.join(env["WIKIKB_CORPORA_DIR"], "demo")
        os.makedirs(os.path.join(cdir, "bodies"), exist_ok=True)
        with open(os.path.join(cdir, "bodies", "legacy.md"), "w", encoding="utf-8") as fh:
            fh.write("Legacy body with no provenance stamp.\n")
        with open(os.path.join(cdir, "index.jsonl"), "a", encoding="utf-8") as fh:
            fh.write(json.dumps({"title": "Legacy Doc", "url": "pdf://demo/legacy",
                                 "family": "demo", "body_status": "fetched",
                                 "body_file": "bodies/legacy.md"}) + "\n")
        run(env, "corpus_to_vault", "--domain", "demo", "--apply")

        traced = {n for r in ledger(env) for n in r["notes"]}
        check("the untraced note exists but belongs to no origin",
              "reference/demo/demo-legacy.md" in
              ["reference/demo/" + n for n in notes_on_disk(env)]
              and "reference/demo/demo-legacy.md" not in traced,
              "traced=%s on_disk=%s" % (sorted(traced), notes_on_disk(env)))

        row = [r for r in ledger(env) if r["ref"].endswith("alpha.txt")][0]
        run(env, "files", "--remove", row["id"])
        check("purging a traced document leaves the untraceable note standing",
              "demo-legacy.md" in notes_on_disk(env), "left=%s" % notes_on_disk(env))
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def case_citing_pages_reported_not_rewritten():
    tmp, env = make_vault()
    try:
        src = stage(env, "alpha.txt", "Alpha Guide\n\nThe alpha widget uses port 9443.\n")
        ingest(env, src)
        row = ledger(env)[0]
        note_slug = os.path.splitext(os.path.basename(row["notes"][0]))[0]

        page = os.path.join(env["WIKIKB_VAULT_ROOT"], "topics", "demo-widgets.md")
        body = ("---\ntitle: Demo widgets\ntype: topic\ndomain: demo\nslug: demo-widgets\n"
                "summary: how widgets work\nsources:\n  - kb:%s\nstatus: draft\n"
                "updated: 2026-08-08\n---\n\n# Demo widgets\n\n## Sources\n- [[%s]]\n"
                % (note_slug, note_slug))
        with open(page, "w", encoding="utf-8") as fh:
            fh.write(body)

        out = json.loads(run(env, "files", "--remove", row["id"], "--json"))
        check("the citing page is REPORTED as a dependent",
              [d["page"] for d in out["dependents"]] == ["topics/demo-widgets"],
              "dependents=%s" % out["dependents"])
        with open(page, encoding="utf-8") as fh:
            after = fh.read()
        check("...and the page itself is left byte-identical (RETRACT is a human act)",
              after == body)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def case_source_purge_takes_crawl_history():
    """The SOURCE half. One `match: prefix` watchlist entry harvests many pages, so this is the case
    where "delete the source" most easily leaves notes behind — and the crawl-history rows are what
    make the deletion real rather than merely apparent."""
    tmp, env = make_vault()
    try:
        for mod in [m for m in list(sys.modules) if m.startswith("wikikb")]:
            del sys.modules[mod]
        saved = dict(os.environ)
        os.environ.update({k: env[k] for k in ("WIKIKB_VAULT_ROOT", "WIKIKB_CORPORA_DIR")})
        try:
            from wikikb.scrape import sources as srcmod
            from wikikb.scrape import state as statemod

            SRC, OTHER = "https://example.test/docs/", "https://other.test/x"
            srcmod.add(SRC, "demo", match="prefix")
            srcmod.add(OTHER, "demo")

            # Write the raw tier exactly as scrape.py does: one <slug>.md + <slug>.json PAIR per
            # page, each sidecar naming the WATCHLIST SOURCE it came from. Two pages under the
            # prefix source, one under the other.
            raw = os.path.join(env["WIKIKB_VAULT_ROOT"], "_sources", "demo", "_raw", "web")
            os.makedirs(raw, exist_ok=True)
            pages = [(SRC + "a", SRC), (SRC + "b", SRC), (OTHER, OTHER)]
            for url, source_url in pages:
                stem = srcmod.slug_for(url)
                with open(os.path.join(raw, stem + ".md"), "w", encoding="utf-8") as fh:
                    fh.write("# %s\n\nBody for %s.\n" % (url, url))
                with open(os.path.join(raw, stem + ".json"), "w", encoding="utf-8") as fh:
                    json.dump({"url": url, "source_url": srcmod.normalize(source_url),
                               "domain": "demo", "title": url, "captured": "2026-07-01",
                               "body_file": stem + ".md", "extractor": "stdlib"}, fh)
            statemod.update(lambda d: statemod.record(d, srcmod.normalize(SRC), "prefix",
                                                      "CC-MAIN-2026-30", {"new": 2}))
        finally:
            os.environ.clear()
            os.environ.update(saved)

        run(env, "web_to_corpus", "--domain", "demo", "--src", raw, "--append", "--apply")
        run(env, "corpus_to_vault", "--domain", "demo", "--apply")

        rows = {r["ref"]: r for r in ledger(env) if r["kind"] == "source"}
        check("a PREFIX source traces ALL the pages it harvested to ONE origin",
              len(rows.get("https://example.test/docs/", {}).get("notes", [])) == 2,
              "rows=%s" % {k: v["notes"] for k, v in rows.items()})

        from wikikb import origins
        # purge() through the library — the CLI half is `scrape --remove`, whose extra work is
        # dropping the watchlist entry (sources.remove), covered by scrape_probe.
        target = dict(rows["https://example.test/docs/"])
        purged = origins.purge(target, path=os.path.join(env["WIKIKB_VAULT_ROOT"], "_meta",
                                                         "origins.json"))
        check("purge removes both notes and BOTH file pairs (.md + .json) of each page",
              purged["removed"]["notes"] == 2 and purged["removed"]["raw"] == 4,
              "removed=%s" % purged["removed"])
        check("the crawl-history row goes too — else a re-added source would harvest nothing",
              purged["removed"]["scrape_rows"] == 1, "removed=%s" % purged["removed"])
        check("the OTHER source's note and raw pair survive untouched",
              notes_on_disk(env) == ["web-other-test-x.md"]
              and sorted(os.listdir(raw)) == ["other-test-x.json", "other-test-x.md"],
              "notes=%s raw=%s" % (notes_on_disk(env), sorted(os.listdir(raw))))
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def case_sync_domain_is_authoritative_per_domain():
    """`corpus_to_vault` regenerates a whole domain's tier every run, so the trace for THAT domain
    must be rewritten wholesale — and no other domain may move."""
    tmp, env = make_vault()
    try:
        sys.path.insert(0, META)
        os.environ_backup = dict(os.environ)
        os.environ.update({k: env[k] for k in ("WIKIKB_VAULT_ROOT", "WIKIKB_CORPORA_DIR")})
        for mod in [m for m in list(sys.modules) if m.startswith("wikikb")]:
            del sys.modules[mod]
        from wikikb import origins

        origins.register("file", "demo", "_sources/demo/_raw/pdfs/a.pdf")
        origins.register("file", "other", "_sources/other/_raw/pdfs/b.pdf")
        origins.sync_domain("other", {("file", "_sources/other/_raw/pdfs/b.pdf"):
                                      {"notes": ["reference/other/b.md"]}})
        origins.sync_domain("demo", {("file", "_sources/demo/_raw/pdfs/a.pdf"):
                                     {"notes": ["reference/demo/a.md"]}})
        check("sync_domain records the fold-in result",
              origins.get(origins.origin_id("file", "demo", "_sources/demo/_raw/pdfs/a.pdf"))["notes"]
              == ["reference/demo/a.md"])

        # The document is gone from the corpus (extraction removed, file withdrawn): its note list
        # must be EMPTIED, not left pointing at a file this run stopped writing.
        origins.sync_domain("demo", {})
        row = origins.get(origins.origin_id("file", "demo", "_sources/demo/_raw/pdfs/a.pdf"))
        check("an origin absent from the fold-in has its notes emptied, not stale",
              row["notes"] == [], "notes=%s" % row["notes"])
        check("...and the ROW survives (the raw file may still be awaiting a fixed extractor)",
              row is not None)
        other = origins.get(origins.origin_id("file", "other", "_sources/other/_raw/pdfs/b.pdf"))
        check("another domain's rows are untouched by the sync",
              other["notes"] == ["reference/other/b.md"], "other=%s" % other)
    finally:
        os.environ.clear()
        os.environ.update(getattr(os, "environ_backup", {}))
        shutil.rmtree(tmp, ignore_errors=True)


def main():
    print("=" * 78)
    print("ORIGINS PROBE — file/source -> note tracing and complete deletion  (temp vaults only)")
    print("=" * 78)
    for fn in (case_trace_and_purge, case_untraceable_records_are_never_attributed,
               case_citing_pages_reported_not_rewritten, case_source_purge_takes_crawl_history,
               case_sync_domain_is_authoritative_per_domain):
        print("\n%s:" % fn.__name__.replace("case_", "").replace("_", " "))
        try:
            fn()
        except AssertionError as e:
            check("%s did not complete" % fn.__name__, False, str(e))
    failed = [n for n, ok in checks if not ok]
    print("-" * 78)
    print("%d/%d passed%s" % (len(checks) - len(failed), len(checks),
                              "" if not failed else "  — FAILURES ABOVE"))
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
