"""bootstrap.py — the vault is SELF-CREATING: ensure its skeleton exists before any tool reads it.
stdlib only, no network.

THE FAILURE THIS EXISTS FOR. Every tool here resolves content through `paths.WIKI`, which is
`<repo>/vault` or whatever `WIKIKB_VAULT_ROOT` points at — and until now *nothing* created that
tree. Point the code at a fresh directory (a brand-new clone of the toolchain, an empty bind mount
at `/data/vault`, a `WIKIKB_VAULT_ROOT` on a new host) and the tools do not fail loudly: they scan
a directory that isn't there, find zero pages, and serve an EMPTY WIKI that looks healthy. That is
exactly the trap docker-compose.yml warns about in prose ("seed the host directory FIRST or you
will serve an empty wiki") — a warning in a comment is not a mechanism.

WHAT IT CREATES — the minimum a vault needs to be lintable, indexable, and writable:
  * the vault root itself,
  * the four synthesis page tiers (`paths.PAGE_DIRS`) — the dirs every scanner walks,
  * the raw tiers `reference/` + `references/` + `_sources/` — where INGEST lands notes,
  * `_meta/`, the ONE directory every vault-resident metadata file lives in (see paths.py),
  * `_meta/taxonomy.md`, the LOAD-BEARING file: with no domains declared, `lint` rejects every page
    and `index` builds nothing, so a vault without it is not merely empty but unusable. The seed
    carries the section headings the parsers read plus the inert ADD-DOMAIN template, and NO
    declared domain — a domain is a human decision (ADD DOMAIN step 2), never bootstrapped.
  * `_meta/manifest.json`, seeded byte-equivalent to `manifest.load()`'s in-memory default.

IT ALSO MIGRATES, which is the one thing here that touches an existing file. Metadata used to be
scattered across the vault root (`taxonomy.md`, `.manifest.json`, `scrape-sources.json`,
`.scrape-state.json`, `.eval-lock`); as of 2026-08-08 it all lives under `_meta/`. `paths.py` names
only the NEW locations, so a vault still holding the old ones would look empty of taxonomy — every
page failing lint as "unknown domain" — which is precisely the silent-empty-vault failure this
module exists to prevent. So the move happens HERE, before any tool reads: it is a rename, not a
rewrite; it runs before the seed step (or a fresh seed would shadow the real taxonomy); and if BOTH
locations somehow hold a file, NEITHER is touched and the collision is reported, because guessing
which of two taxonomies is authoritative is not a decision a bootstrap gets to make.

WHAT IT WILL NOT DO:
  * **Never overwrite content.** Every action is create-if-absent or move-if-the-target-is-free. A
    vault that already has `_meta/taxonomy.md` keeps its own, whatever state it is in — repair is
    INGEST/LINT's job, not this module's, and silently rewriting a hand-authored taxonomy would
    destroy the domain declarations the whole wiki validates against.
  * **Never invent content.** No pages, no domains, no generated indexes (`index.md` /
    `index.<domain>.md` are `wikikb index`'s output — hand-seeding them would create the exact
    stale-generated-index state lint warns about).
  * **Never mask a bad path by failing.** A read-only or unwritable vault yields a warning and the
    tool runs on; only a NON-DIRECTORY at the vault path raises, because that is a
    misconfiguration no amount of retrying fixes.

VISIBILITY IS THE SAFETY VALVE. Auto-creation is one typo away from silently serving a fresh empty
vault out of `WIKIKB_VAULT_ROOT=/data/valut` — so anything created prints one line to STDERR naming
the resolved path (the same reason `serve.main()` prints `vault=…` at startup). `WIKIKB_BOOTSTRAP=0`
turns the automatic hook off entirely for operators who want the old "missing means missing".
"""
import json
import os
import sys
from pathlib import Path

from wikikb import paths

ENV_VAR = "WIKIKB_BOOTSTRAP"          # =0 disables the automatic startup hook (explicit CLI still works)

# The dirs a vault must have. PAGE_DIRS is imported, not re-listed — adding a fifth page tier there
# must not require remembering to add it here too (the copy-paste bug paths.py's comment describes).
RAW_DIRS = ("reference", "references", "_sources")
META_DIR = paths.VAULT_META.name          # "_meta" — the vault's metadata directory
REQUIRED_DIRS = tuple(paths.PAGE_DIRS) + RAW_DIRS + (META_DIR,)

# Where each metadata file USED to sit at the vault root, and where it lives now. Vault-RELATIVE on
# both sides so this works against an arbitrary --vault root, not only the resolved one; the
# right-hand sides are asserted against paths.py below, so a future rename there cannot silently
# leave this table pointing at the old name.
LEGACY_META = (
    ("taxonomy.md",         META_DIR + "/taxonomy.md"),
    (".manifest.json",      META_DIR + "/manifest.json"),
    ("scrape-sources.json", META_DIR + "/scrape-sources.json"),
    (".scrape-state.json",  META_DIR + "/scrape-state.json"),
    (".eval-lock",          META_DIR + "/eval.lock"),
)
# The two whose destination an env var can move OUT of the vault entirely. Migrating those would
# write a file nothing then reads, so they are skipped while the override is in force.
_ENV_OVERRIDDEN = {"scrape-sources.json": "WIKIKB_SCRAPE_SOURCES",
                   ".scrape-state.json": "WIKIKB_SCRAPE_STATE"}

# Seeded files, keyed by the SAME vault-relative path the migration targets.
TAXONOMY_REL = META_DIR + "/taxonomy.md"
MANIFEST_REL = META_DIR + "/manifest.json"

# The table above is vault-relative strings; paths.py is the authority. Renaming a metadata file
# there while leaving this table pointing at the old name would migrate a vault into a location
# nothing reads — the exact silent-empty-vault failure this module exists to prevent — so the two
# are checked against each other at import, where a mismatch is a startup error rather than a
# mystery three tools later. (The scrape pair is skipped: an env override legitimately moves it.)
for _rel, _p in ((TAXONOMY_REL, paths.TAXONOMY), (MANIFEST_REL, paths.MANIFEST),
                 (META_DIR + "/eval.lock", paths.EVAL_LOCK)):
    assert paths.WIKI / _rel == _p, "bootstrap layout disagrees with paths.py: %s vs %s" % (_rel, _p)
del _rel, _p

# Seeded byte-equivalent to manifest.load()'s default so `manifest status` on a fresh vault behaves
# identically whether or not the file is on disk.
MANIFEST_SEED = {"generated": None, "sources": {}}

# NOTE on the Areas/Kinds/Versions sections below: tags.load_taxonomy() harvests EVERY backticked
# lowercase token under those three headings into the tag vocabulary, and it does not skip HTML
# comments. So the prose here deliberately carries no backticks — a helpful `like-this` example
# would silently become a legal tag. The Domains template is safe as-is: its `<domain>` placeholders
# fail the kebab-only pattern DOMAIN_RE requires, which is why it can ship inert.
TAXONOMY_SEED = """# Wiki tag taxonomy — controlled vocabulary

Seeded by `wikikb bootstrap`. This is the **only** source of legal `tags:` values and the
**only** place domains are declared: `tags.py` / `lint.py` / `index.py` parse this file, so
until a domain is declared under `## Domains`, lint rejects every page's `domain:` and
`index` builds nothing. Fill it in per CLAUDE.md, Operation: ADD DOMAIN.

A page's `tags:` should carry **one or more `area`**, optionally **one `kind`**, and
optionally **version** tags when the page is version-specific. Example:

```yaml
tags: [federation, concept, v26.6]
```

## Areas
<!-- One token per line, kebab-case, in the same shape as the Kinds entries below:
     a dash, the token in backticks, an em-dash, then what it covers.
     Areas are a FLAT UNION across every domain; each domain's areas: must be a subset. -->

## Kinds
- `concept` — broad synthesis / how-something-works (usually topics/)
- `config-option` — a single config key / flag / setting
- `cli` — a command-line tool or command
- `endpoint` — an HTTP endpoint or protocol surface
- `procedure` — a step-by-step task
- `troubleshooting` — a diagnosis/fix page
- `anti-pattern` — a page centered on a common wrong implementation (paired with the rule it violates)
- `failure-mode` — a page centered on the observable fault/symptom a wrong implementation produces

## Versions
<!-- One product version per line as a backticked token, e.g. a dash then v1.2 in backticks.
     Only add versions this vault actually distinguishes between. -->

## Domains
The `domain:` **frontmatter facet** (required on every page) partitions the wiki by
technology. It is *not* a tag — `lint.py` validates each page's `domain:` against the
`- domain: <name>` lines below, and `index.py` reads each block to build that domain's
`index.<domain>.md`.

Each domain also declares `- tiers-covered:` — the coarse knowledge tiers actually
ingested, from this fixed, deliberately tiny set (do **not** grow it into an ontology):
conceptual (how it works: product docs/guides), support-kb (break-fix / known-issue /
patch knowledge), scenarios (end-to-end deployment & operations playbooks). A QUERY
classifies the question's tier; if the routed domain does not cover it, the **Confidence
gate** fires `Out of corpus coverage`.

<!-- Template — copy per new technology (placeholders are ignored by lint/index):
### <domain>
- domain: <domain>
- areas: [...]                       # also add any NEW area to ## Areas above
- shape: notes-first | corpus-backed
- sources: [_sources/<domain>/]      # + corpora/<domain>/ if corpus-backed
- review-moc: <domain>-implementation-review
- tiers-covered: [conceptual]        # coarse tiers ingested: conceptual | support-kb | scenarios
-->

## Synonyms (normalized away by `tags.py --normalize`)
<!-- One rewrite per line: a dash, the alias in backticks, an arrow, the canonical area in backticks. -->
"""


class BootstrapError(RuntimeError):
    """A vault path that cannot be a vault (a file / non-directory sits there).

    Distinct from an OSError on creation: that one is transient-ish (permissions, read-only mount)
    and tools continue; this one means the configured path is wrong.
    """


def enabled():
    """False only when WIKIKB_BOOTSTRAP is explicitly off. Absent ⇒ on (a fresh vault should just
    work); the escape hatch is for operators who want a missing vault to stay missing."""
    return os.environ.get(ENV_VAR, "").strip().lower() not in ("0", "false", "no", "off")


def vault_root(root=None):
    return Path(root).expanduser().resolve() if root else paths.WIKI


def _migrations(vault):
    """[(legacy_rel, new_rel)] for metadata still sitting at the vault root, plus [(legacy, new)]
    collisions where BOTH exist. Reads the filesystem; moves nothing."""
    moves, collisions = [], []
    for legacy, new in LEGACY_META:
        env = _ENV_OVERRIDDEN.get(legacy)
        if env and os.environ.get(env):
            continue                       # its destination is not in this vault — see _ENV_OVERRIDDEN
        old_p, new_p = vault / legacy, vault / new
        if not old_p.is_file():
            continue                       # already migrated, or never existed
        if new_p.exists():
            collisions.append((legacy, new))
        else:
            moves.append((legacy, new))
    return moves, collisions


def plan(root=None):
    """(vault, actions) — what ensure() WOULD do, doing nothing. `actions` is a list of
    (kind, relpath) with kind in {"root", "dir", "move", "file"}, in execution order.

    A "move" carries `legacy -> new` as its relpath so a --dry-run reads as what it is.
    """
    vault = vault_root(root)
    actions = []
    if not vault.is_dir():
        if vault.exists():
            raise BootstrapError(
                "vault path %s exists but is not a directory — check WIKIKB_VAULT_ROOT" % vault)
        actions.append(("root", "."))
    for d in REQUIRED_DIRS:
        p = vault / d
        if not p.is_dir():
            if p.exists():
                raise BootstrapError("%s exists but is not a directory" % p)
            actions.append(("dir", d))
    # MIGRATE BEFORE SEEDING. Reversing these two would create an empty `_meta/taxonomy.md`, which
    # then makes the real one at the root look like a collision — and the vault would come up with
    # no domains declared while its actual taxonomy sat one directory away, untouched.
    moves, collisions = _migrations(vault)
    for legacy, new in moves:
        actions.append(("move", "%s -> %s" % (legacy, new)))
    for legacy, new in collisions:
        # Reported, never resolved: two files claiming to be the same metadata is a state a human
        # has to look at. Neither is touched, and the tool runs on against the NEW one (which is
        # what paths.py names), so the outcome is at least the documented layout.
        actions.append(("collision", "%s and %s both exist — left alone; delete the stale one" % (legacy, new)))
    # A file a MOVE is about to provide is not missing. Testing only `exists()` here would queue a
    # seed for the very path the migration is about to fill and then write it second — replacing a
    # real 22 KB taxonomy with the 3 KB empty seed, i.e. silently undeclaring every domain in the
    # vault. The whole point of migrating before seeding is defeated unless the seed check knows
    # what the migration is going to do.
    incoming = {new for _, new in moves}
    for rel in (TAXONOMY_REL, MANIFEST_REL):
        if not (vault / rel).exists() and rel not in incoming:
            actions.append(("file", rel))
    return vault, actions


def _write_seed(path, rel):
    if rel == TAXONOMY_REL:
        path.write_text(TAXONOMY_SEED, encoding="utf-8")
    else:
        path.write_text(json.dumps(MANIFEST_SEED, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def ensure(root=None, dry_run=False):
    """Create the missing pieces of the vault skeleton and migrate legacy metadata into `_meta/`.
    Idempotent; returns (vault, created) where `created` is the list of relpaths acted on (empty ⇒
    the vault was already complete and already migrated).

    Raises BootstrapError for a non-directory at a required path, OSError if creation fails.
    """
    vault, actions = plan(root)
    created = []
    for kind, rel in actions:
        if kind == "collision":
            created.append(rel)            # reported by the caller; nothing to do
            continue
        if kind == "move":
            legacy, new = rel.split(" -> ", 1)
            if not dry_run:
                (vault / new).parent.mkdir(parents=True, exist_ok=True)
                # os.replace, not copy: the file must exist at exactly one path afterwards, or the
                # next run sees a collision it did not have. Atomic on POSIX and Windows alike.
                os.replace(str(vault / legacy), str(vault / new))
            created.append(rel)
            continue
        target = vault if rel == "." else vault / rel
        if not dry_run:
            if kind == "file":
                _write_seed(target, rel)
            else:
                # parents=True so a never-mounted path like /srv/llm-wiki/vault works on a fresh
                # host; the stderr notice is what keeps a typo'd parent chain from being invisible.
                target.mkdir(parents=True, exist_ok=True)
        created.append(rel)
    return vault, created


def ensure_startup(label="wikikb", stream=None):
    """The automatic hook every entry point calls. Never raises, never exits: a tool must not die
    because the vault could not be prepared — it should run and report its own emptiness.

    Prints ONE line to stderr when it created something (or could not), and nothing at all on the
    overwhelmingly common path where the vault is already complete.
    """
    stream = stream or sys.stderr
    if not enabled():
        return []
    try:
        vault, created = ensure()
    except BootstrapError as e:
        print("%s bootstrap: REFUSED — %s" % (label, e), file=stream)
        return []
    except OSError as e:
        print("%s bootstrap: could not prepare vault %s — %s (continuing)"
              % (label, vault_root(), e), file=stream)
        return []
    if created:
        fresh = created[0] == "."
        print("%s bootstrap: %s vault %s (%s)" % (
            label, "created" if fresh else "repaired", vault,
            ", ".join(r for r in created if r != ".") or "root only"), file=stream)
    return created


def main():
    import argparse

    ap = argparse.ArgumentParser(
        prog="python3 -m wikikb bootstrap", description=__doc__,
        formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--vault", help="prepare THIS path instead of the resolved vault "
                                   "(default: %s)" % paths.WIKI)
    ap.add_argument("--dry-run", action="store_true", help="report what is missing, create nothing")
    args = ap.parse_args()
    try:
        vault, created = ensure(args.vault, dry_run=args.dry_run)
    except (BootstrapError, OSError) as e:
        print("bootstrap: FAILED: %s" % e)
        sys.exit(2)
    print("bootstrap: vault %s" % vault)
    if not created:
        print("bootstrap: complete — nothing to do")
    else:
        for rel in created:
            if " and " in rel and "both exist" in rel:
                verb = "COLLISION:"       # neither file was touched — see plan()
            elif " -> " in rel:
                verb = "would move" if args.dry_run else "moved"
            else:
                verb = "would create" if args.dry_run else "created"
            print("bootstrap: %s %s" % (verb, "the vault root" if rel == "." else rel))
        if not args.dry_run:
            print("bootstrap: next: declare a domain in %s (CLAUDE.md, Operation: ADD "
                  "DOMAIN), then `python3 -m wikikb build`" % TAXONOMY_REL)
    sys.exit(0)


if __name__ == "__main__":
    main()
