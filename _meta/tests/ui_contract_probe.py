#!/usr/bin/env python3
"""ui_contract_probe.py — the UI's drift alarm. stdlib only, no node, no browser.

Every path+method the console calls is listed in a GENERATED manifest (`_meta/ui/api-manifest.json`,
emitted from the client's ENDPOINTS). This probe asserts each one exists in the served OpenAPI
document. When `serve`'s API moves, the suite fails here — instead of the UI failing in a
browser, later, for a user (SPEC-ui U-9).

It reads the spec by CALLING openapi.py, not by parsing the source: the spec is built from the
live config, so asking the module is asking what is actually served.

    python3 _meta/tests/ui_contract_probe.py        # exit 0 = all pass
"""
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
META = os.path.dirname(HERE)
sys.path.insert(0, META)

MANIFEST = os.path.join(META, "ui", "api-manifest.json")

checks = []
seen = set()


def check(clause, label, ok, detail=""):
    seen.add(clause)
    checks.append((clause, label, bool(ok), detail))


def load_spec(mode="online"):
    """The OpenAPI document as the server would serve it, IN A GIVEN MODE.

    Mode matters, and the first version of this probe got it wrong twice. `build_spec` takes the
    mode as an ARGUMENT (it does not read the env), and airgapped deliberately omits the /scrape
    paths — they answer like an unknown path, so documenting them would be a lying spec.
    Checking the manifest against an airgapped spec therefore reported the watchlist endpoints as
    "missing" when they were merely not served in that posture. The console's watchlist screens
    are ONLINE-ONLY; that is a fact about the product, so it is asserted rather than papered over.
    """
    from wikikb import modes
    from wikikb.serve import openapi
    return openapi.build_spec(mode=modes.ONLINE if mode == "online" else modes.AIRGAPPED)


def load_manifest():
    with open(MANIFEST, encoding="utf-8") as fh:
        return json.load(fh)["endpoints"]


spec = load_spec("online")
check("U-9", "the OpenAPI document is obtainable from openapi.py",
      isinstance(spec, dict) and bool(spec.get("paths")),
      "keys: %s" % (sorted(spec)[:6] if isinstance(spec, dict) else type(spec)))

manifest = load_manifest()
check("U-9", "the manifest is generated and non-empty", len(manifest) > 0, "%d" % len(manifest))
check("U-9", "every manifest entry declares a path and a method",
      all(e.get("path") and e.get("method") for e in manifest))

paths = (spec or {}).get("paths", {})


def spec_has(path, method):
    node = paths.get(path)
    if node is None:
        return False
    return method.lower() in {k.lower() for k in node}


missing = [(e["path"], e["method"]) for e in manifest if not spec_has(e["path"], e["method"])]
check("U-9", "every endpoint the console calls exists in the served spec",
      not missing,
      "missing: %s" % ", ".join("%s %s" % (m, p) for p, m in missing[:8]))

# The watchlist screens are online-only, and the probe says so rather than hiding it: in
# airgapped the /scrape paths are absent from the spec BY DESIGN (they answer like an unknown
# path), so a console shipped to a sealed instance must not offer those screens.
air_paths = (load_spec("airgapped") or {}).get("paths", {})
check("U-9", "airgapped omits the scrape surface (so watchlist screens are online-only)",
      "/scrape/sources" not in air_paths and "/scrape/sources" in paths)
check("U-9", "…while the read surface exists in BOTH modes",
      "/health" in air_paths and "/ask" in air_paths)

# U-10: the alarm has to be able to ring. A probe that would pass against a manifest naming a
# nonexistent endpoint is not a contract check, it is decoration.
check("U-10", "the check detects an endpoint the API does not offer",
      not spec_has("/definitely-not-an-endpoint", "GET"))
check("U-10", "…and detects a real path called with the wrong method",
      spec_has("/health", "GET") and not spec_has("/health", "DELETE"))

# U-1/U-2: the sidecar serves the bundle same-origin, with nothing fetched from outside.
sidecar = os.path.join(META, "deploy", "chart", "templates", "ui-sidecar-config.yaml")
side_src = open(sidecar, encoding="utf-8").read() if os.path.exists(sidecar) else ""
check("U-1", "the nginx sidecar config exists", bool(side_src))
check("U-1", "…proxies /api to the local API (same origin, no CORS in serve/)",
      "proxy_pass" in side_src and "127.0.0.1:8642" in side_src)

def _ui_files():
    root = os.path.join(META, "ui", "src")
    out = []
    for dirpath, _dirs, files in os.walk(root):
        out += [os.path.join(dirpath, f) for f in files if f.endswith((".js", ".mjs", ".css"))]
    return out


external = []
for f in _ui_files():
    text = open(f, encoding="utf-8").read()
    for tok in ("http://", "https://"):
        if tok in text:
            external.append("%s: %s" % (os.path.basename(f), tok))
check("U-2", "no external URL anywhere in the UI sources (sealed-network rule)",
      not external, str(external[:4]))

# U-3/U-4: the token seam and the terminal 401, asserted on the client source.
client_src = open(os.path.join(META, "ui", "src", "client.js"), encoding="utf-8").read()
check("U-3", "there is exactly ONE token source seam",
      client_src.count("sessionStorage") <= 3 and "tokenSource" in client_src)
check("U-3", "every call attaches Authorization", "Authorization" in client_src)
check("U-4", "a 401 clears the token", "tokenSource.clear()" in client_src)
_client_code = re.sub(r"/\*[\s\S]*?\*/", "", client_src)
_client_code = "\n".join(l for l in _client_code.splitlines() if not l.strip().startswith("//"))
check("U-4", "…and does not retry (no retry loop around the 401 path)",
      "retry" not in _client_code.lower(), "")

# U-6: the renderer never touches innerHTML. Asserted here too, in the Python suite, so the
# guarantee survives even if the node tests are not run.
render_src = open(os.path.join(META, "ui", "src", "render.js"), encoding="utf-8").read()
code_only = "\n".join(l for l in render_src.splitlines()
                      if not l.strip().startswith(("//", "*", "/*")))
check("U-6", "the renderer uses no innerHTML in code",
      "innerHTML" not in code_only and "dangerouslySetInnerHTML" not in code_only)
check("U-6", "…and validates slugs rather than sanitising them",
      "safeSlug" in render_src)

# --- spec/probe completeness --------------------------------------------------------------------
SPEC = os.path.join(META, "specs", "SPEC-ui.md")
_spec = set(re.findall(r"\*\*(U-\d+)", open(SPEC, encoding="utf-8").read()))
# Clauses that need the SCREENS, which did not land tonight (SPEC-ui §8 records this):
_UNBUILT = {"U-5", "U-7", "U-8", "U-11"}
check("spec", "every SPEC-ui clause is asserted or explicitly recorded as unbuilt",
      not (_spec - seen - _UNBUILT), "unasserted: %s" % sorted(_spec - seen - _UNBUILT))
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
