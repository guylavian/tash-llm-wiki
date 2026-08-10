#!/usr/bin/env python3
"""files.py — the CLI mirror of `/files`: what documents this vault holds, and removing one whole.

stdlib only, no network — so it works on a sealed box and on a box where nothing is serving, the
same property `scrape --list/--add/--remove` has for the watchlist. It is a thin front end over
`wikikb/origins.py`; the semantics (what a purge removes, in what order, and why citing pages are
reported rather than rewritten) live there, not here.

    python3 -m wikikb files --list                       # every document + what it became
    python3 -m wikikb files --list --domain keycloak
    python3 -m wikikb files --show 3f9a1c2b7d40          # one, with its notes and dependents
    python3 -m wikikb files --add ./guide.pdf --domain keycloak     # stage it (then: --ingest)
    python3 -m wikikb files --remove 3f9a1c2b7d40 --dry-run        # what would go
    python3 -m wikikb files --remove 3f9a1c2b7d40                  # the file AND its notes

THE ID IS DERIVED, NOT MINTED (`origins.origin_id`): a PDF copied into
`_sources/<domain>/_raw/pdfs/` by hand in Finder gets the same id as one uploaded over HTTP, so
`--list` shows both and `--remove` removes either. That is the whole reason `--list` merges the
staging directory with the ledger instead of just printing the ledger.

--add STAGES, IT DOES NOT INGEST. It copies the document into the staging tier and registers it;
turning it into reference notes is `pdf_to_corpus -> corpus_to_vault -> build`, which the command
prints. Conversion is minutes of work with its own failure modes, and folding it silently into a
copy would make "the file is in place" and "the wiki has it" the same command with two very
different failure surfaces.
"""
import argparse
import hashlib
import json
import os
import shutil
import sys

from wikikb import origins as originsmod
from wikikb import paths

sys.dont_write_bytecode = True


def _rel(p):
    try:
        return os.path.relpath(p, str(paths.ROOT))
    except ValueError:
        return p


def cmd_list(args):
    items = originsmod.files_view(args.domain)
    if args.json:
        print(json.dumps(items, indent=2, ensure_ascii=False))
        return
    if not items:
        print("no documents staged (%s)" % _rel(str(paths.WIKI / "_sources" / "*" / "_raw" / "pdfs")))
        return
    print("%-12s  %-9s  %-16s  %5s  %s" % ("ID", "STATUS", "DOMAIN", "NOTES", "FILE"))
    for it in items:
        print("%-12s  %-9s  %-16s  %5d  %s" % (
            it["id"], it["status"], it.get("domain") or "?", it.get("note_count") or 0,
            it.get("name") or it.get("ref") or ""))
    by = {}
    for it in items:
        by[it["status"]] = by.get(it["status"], 0) + 1
    print("\n%d document(s): %s" % (len(items), ", ".join("%d %s" % (v, k) for k, v in sorted(by.items()))))
    if by.get("missing"):
        print("  'missing' = the ledger knows notes it produced, but the file itself is gone from "
              "the staging tier (deleted outside the API). --remove still cleans up the notes.")


def cmd_show(args):
    row = _find(args.show)
    if row is None:
        raise SystemExit("files ▸ no such file: %s (see --list)" % args.show)
    row = dict(row)
    row["dependents"] = originsmod.citing_pages(row.get("notes") or [])
    if args.json:
        print(json.dumps(row, indent=2, ensure_ascii=False))
        return
    print("id       %s\nstatus   %s\ndomain   %s\nfile     %s"
          % (row["id"], row["status"], row.get("domain"), row.get("ref")))
    if row.get("bytes") is not None:
        print("bytes    %s" % row["bytes"])
    print("notes    %d" % len(row.get("notes") or []))
    for n in row.get("notes") or []:
        print("         %s" % n)
    if row["dependents"]:
        print("cited by %d page(s) — these would be left with dangling links by --remove:"
              % len(row["dependents"]))
        for d in row["dependents"]:
            print("         %s  -> %s" % (d["page"], ", ".join(d["notes"])))


def _find(file_id):
    for it in originsmod.files_view():
        if it["id"] == file_id:
            return it
    return None


def cmd_add(args):
    from wikikb.build import tags
    if args.domain not in tags.load_domains():
        raise SystemExit("files ▸ unknown domain %r — declare it first "
                         "(python3 -m wikikb domains --add %s ...)" % (args.domain, args.domain))
    src = args.add
    if not os.path.isfile(src):
        raise SystemExit("files ▸ not a file: %s" % src)
    name = args.name or os.path.basename(src)
    dest_dir = str(paths.WIKI / "_sources" / args.domain / "_raw" / "pdfs")
    dest = os.path.join(dest_dir, name)
    if os.path.exists(dest):
        raise SystemExit("files ▸ already staged: %s (remove it first: --remove %s)"
                         % (name, originsmod.origin_id(
                             "file", args.domain, "_sources/%s/_raw/pdfs/%s" % (args.domain, name))))
    os.makedirs(dest_dir, exist_ok=True)
    shutil.copy2(src, dest)
    with open(dest, "rb") as fh:
        blob = fh.read()
    rel = "_sources/%s/_raw/pdfs/%s" % (args.domain, name)
    row = originsmod.register("file", args.domain, rel, name=name, bytes=len(blob),
                              sha256=hashlib.sha256(blob).hexdigest())
    print("staged  %s  [%s]  id=%s" % (rel, args.domain, row["id"]))
    print("NEXT: python3 -m wikikb pdf_to_corpus --src %s --domain %s --append --apply"
          % (dest_dir, args.domain))
    print("      python3 -m wikikb corpus_to_vault --domain %s --apply" % args.domain)
    print("      python3 -m wikikb build")


def cmd_remove(args):
    row = _find(args.remove)
    if row is None:
        raise SystemExit("files ▸ no such file: %s (see --list)" % args.remove)
    if args.dry_run:
        p = originsmod.plan(row)
        print(json.dumps(p, indent=2, ensure_ascii=False) if args.json else _render_plan(p, dry=True))
        return
    p = originsmod.purge(row)
    if args.json:
        print(json.dumps(p, indent=2, ensure_ascii=False))
        return
    print(_render_plan(p, dry=False))
    print("NEXT: python3 -m wikikb build   (regenerate the index/crosslinks/tkg over what is left)")


def _render_plan(p, dry):
    verb = "would remove" if dry else "removed"
    got = p.get("removed") or {}
    lines = ["%s %s [%s]" % ("PLAN for" if dry else "PURGED", p.get("ref"), p.get("kind"))]
    for label, key in (("reference notes", "notes"), ("raw files", "raw"),
                       ("corpus records", "corpus_records"), ("corpus bodies", "corpus_bodies"),
                       ("crawl-history rows", "scrape_rows")):
        n = got.get(key) if not dry else len(p.get(key) or [])
        lines.append("  %s %d %s" % (verb, n or 0, label))
    for rel in (p.get("notes") or [])[:20]:
        lines.append("    %s" % rel)
    if len(p.get("notes") or []) > 20:
        lines.append("    … and %d more" % (len(p["notes"]) - 20))
    if p.get("dependents"):
        lines.append("  WARNING: %d page(s) cite these notes and are NOT rewritten — re-source or "
                     "drop the claim (CLAUDE.md, Operation: RETRACT):" % len(p["dependents"]))
        for d in p["dependents"]:
            lines.append("    %s -> %s" % (d["page"], ", ".join(d["notes"])))
    if dry:
        lines.append("  (nothing was deleted — re-run without --dry-run)")
    return "\n".join(lines)


def main():
    ap = argparse.ArgumentParser(prog="python3 -m wikikb files", description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--list", action="store_true", help="list every staged document + what it became")
    ap.add_argument("--show", metavar="ID", help="one document, with its notes and citing pages")
    ap.add_argument("--add", metavar="PATH", help="stage a document into a domain's raw tier")
    ap.add_argument("--remove", metavar="ID",
                    help="delete the document AND the reference notes it produced")
    ap.add_argument("--domain", help="with --list: filter; with --add: the target domain (required)")
    ap.add_argument("--name", help="with --add: store under this filename instead of the source's")
    ap.add_argument("--dry-run", action="store_true", help="with --remove: report, delete nothing")
    ap.add_argument("--json", action="store_true", help="machine-readable output")
    args = ap.parse_args()

    chosen = [a for a in (args.list, args.show, args.add, args.remove) if a]
    if len(chosen) > 1:
        raise SystemExit("files ▸ use one of --list / --show / --add / --remove at a time")
    try:
        if args.show:
            cmd_show(args)
        elif args.add:
            if not args.domain:
                raise SystemExit("files ▸ --add requires --domain")
            cmd_add(args)
        elif args.remove:
            cmd_remove(args)
        else:
            cmd_list(args)                 # the default: `wikikb files` lists
    except originsmod.OriginError as e:
        raise SystemExit("files ▸ %s" % e)


if __name__ == "__main__":
    main()
