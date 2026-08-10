#!/usr/bin/env python3
"""endpoints_probe.py — every HTTP endpoint serve.py can dispatch is exercised by SOME probe, and
the ones nothing else covered are exercised here. stdlib only, NO network beyond loopback.

Why this file exists. The HTTP surface was covered probe-by-probe as each feature landed —
upload_probe took `/upload`, mode_probe took `/scrape` + `/jobs` + `/ingest`, domains_probe took
`/domains`, selftest took `/mcp` + `/ask`. Nothing owned the QUESTION "is every endpoint covered?",
so the read endpoints that shipped with the original server (`/search`, `/expand`, `/page/<slug>`,
`/docs`) were never requested over a socket by anything, and the scrape watchlist CRUD was only ever
asserted in its HIDDEN form (uploads off -> 404) — its working form was tested one layer down, in
sources.py, where the query-string parsing, the status codes and the JSON shapes do not exist.

  A. THE CENSUS (the durable part). serve.py's five `do_<METHOD>` dispatchers are AST-parsed for
     every path they can match, and the result is diffed against the COVERAGE table below. Add an
     endpoint without giving it a row and this FAILS naming it — which is the only way the claim in
     this docstring stays true after today. The table also names WHICH probe covers each row, so
     "there is a test for it" is checkable rather than remembered.
  B. The read surface over a real socket, against the LIVE vault — reads change nothing, the same
     read-only posture selftest's /ask smoke and upload_probe's /health already use. Handler-level
     coverage is not the same thing: faithfulness_probe calls serve.do_search() in-process, which
     cannot catch a broken `?k=` coercion, a wrong status code, or a slug that escapes the vault.
  C. The two method DECLINES on the MCP mount (GET and DELETE -> 405). A decline is a contract:
     the reference MCP client treats 405 on GET as an expected non-error, and a regression to 404
     or 501 would change what a client concludes about the server.
  D. The scrape watchlist CRUD in its WORKING form (online + --allow-upload), in a TEMP vault so
     the live watchlist is never touched. POST /scrape is exercised only through its refusals —
     they are decided before anything is queued, so this stays a no-network probe.
  E. Job control — the DELETE half of /jobs. mode_probe reads the queue; nothing cancelled or
     cleared it, so the gate (a cancel is a WRITE decision: it decides what does not get written)
     and the malformed-vs-unknown id split were unasserted.

Usage:  python3 wiki/_meta/tests/endpoints_probe.py
Exit code: 0 = all pass, 1 = a case failed, 2 = a server never came up.
"""
import ast
import glob
import http.client
import json
import os
import shutil
import signal
import socket
import subprocess
import sys
import tempfile
import time

HERE = os.path.dirname(os.path.abspath(__file__))       # _meta/tests
META = os.path.dirname(HERE)                            # _meta
sys.path.insert(0, META)  # test bootstrap: make `import wikikb` importable

SERVE_PY = os.path.join(META, "wikikb", "serve", "serve.py")
PY = sys.executable
ENV = {**os.environ, "PYTHONPATH": META + os.pathsep + os.environ.get("PYTHONPATH", "")}

checks = []


def check(name, ok, detail=""):
    checks.append(bool(ok))
    print("  %s  %s%s" % ("PASS" if ok else "FAIL", name, "" if ok else "\n        -> %s" % detail))


# --------------------------------------------------------------------------------------------------
# A. the census
# --------------------------------------------------------------------------------------------------

# A path is dispatched either as a literal or through a module-level regex, and the census has to
# speak both. The template for a regex-matched path is DERIVED FROM THE PATTERN, never written down
# here: `UPLOAD_RE` was `^/upload/…` and became `^/files/…/<file>.pdf` while this probe was being
# written, and a hardcoded table would have gone on reporting the old path as covered. Only the
# GROUP NAMES are local, and an unnamed group degrades to a positional {1} rather than failing.
RE_GROUP_NAMES = {
    "UPLOAD_RE": ("domain", "filename"),
    "INGEST_RE": ("domain",),
    "DOMAIN_PATH_RE": ("domain",),
    "FILE_ID_RE": ("id",),
}
# `path.startswith("/jobs/")` matches a family, not a path — name it the way /openapi.json does.
PREFIX_PATHS = {"/jobs/": "/jobs/{id}", "/page/": "/page/{slug}"}
# Not endpoints: the normalized root every dispatcher computes with `.rstrip("/") or "/"`, and the
# unknown-path literals the handlers compare against.
NOT_ENDPOINTS = {"/"}

# (method, path) -> the probe that exercises it. "self" = this file, case in parentheses.
# A row is a claim that something actually REQUESTS it; the census only checks the table is complete,
# so a row naming a probe that does not exist is caught below, and a wrong probe name is caught by a
# human reading one line.
COVERAGE = {
    ("GET", "/health"):              "mode_probe, upload_probe, domains_probe, selftest",
    ("GET", "/route"):               "self (B), mode_probe, selftest (auth)",
    ("GET", "/search"):              "self (B); faithfulness_probe covers the handler's ranking",
    ("GET", "/ask"):                 "selftest (serve smoke), self (B: the 400 arm)",
    ("GET", "/expand"):              "self (B)",
    ("GET", "/page/{slug}"):         "self (B)",
    ("GET", "/docs"):                "self (B)",
    ("GET", "/openapi.json"):        "mode_probe, domains_probe, self (B)",
    ("GET", "/jobs"):                "mode_probe",
    ("GET", "/jobs/{id}"):           "mode_probe",
    ("DELETE", "/jobs"):             "self (E)",
    ("DELETE", "/jobs/{id}"):        "self (E)",
    ("GET", "/files"):               "upload_probe",
    ("GET", "/files/{id}"):          "upload_probe",
    ("POST", "/files/{domain}/{filename}"): "upload_probe",
    ("DELETE", "/files/{id}"):       "upload_probe",
    ("GET", "/domains"):             "domains_probe",
    ("GET", "/domains/{domain}"):    "domains_probe",
    ("GET", "/scrape/sources"):      "mode_probe, self (D)",
    ("GET", "/scrape/cron"):         "mode_probe, self (D)",
    ("GET", "/mcp"):                 "self (C), selftest",
    ("POST", "/mcp"):                "selftest (JSON-RPC suite), mcp_isolation_probe",
    ("POST", "/ingest/{domain}"):    "mode_probe",
    ("POST", "/domains"):            "domains_probe",
    ("POST", "/scrape"):             "mode_probe (hidden), self (D: mounted + refusals)",
    ("POST", "/scrape/sources"):     "mode_probe (hidden), self (D: the working CRUD)",
    ("POST", "/scrape/cron"):        "mode_probe (hidden), self (D: the toggle)",
    ("PATCH", "/domains/{domain}"):  "domains_probe",
    ("PATCH", "/scrape/sources"):    "mode_probe (hidden), self (D: partial/no-op/identity)",
    ("DELETE", "/mcp"):              "self (C)",
    ("DELETE", "/domains/{domain}"): "domains_probe",
    ("DELETE", "/scrape/sources"):   "mode_probe (hidden), self (D)",
}
PROBE_FILES = ("mode_probe", "upload_probe", "domains_probe", "scrape_probe", "selftest",
               "faithfulness_probe", "mcp_isolation_probe", "self")


def _template(name, pattern):
    """`^/files/([a-z0-9][a-z0-9-]*)/([A-Za-z0-9._-]*\\.pdf)$` -> `/files/{domain}/{filename}`.

    Splits on TOP-LEVEL groups only (character classes and nested groups are part of one field), so
    the literal text between the fields — the part that names the endpoint — survives verbatim.
    """
    body = pattern.lstrip("^").rstrip("$")
    names = RE_GROUP_NAMES.get(name, ())
    out, depth, groups, i = [], 0, 0, 0
    while i < len(body):
        c = body[i]
        if c == "\\":                                   # an escaped literal ("\." in a filename)
            if depth == 0:
                out.append(body[i + 1:i + 2])
            i += 2
            continue
        if c == "[":                                    # a class can contain ( and ) — skip it whole
            i = body.index("]", i + 1) + 1
            continue
        if c == "(":
            depth += 1
        elif c == ")":
            depth -= 1
            if depth == 0:
                out.append("{%s}" % (names[groups] if groups < len(names) else groups + 1))
                groups += 1
        elif depth == 0 and c not in "*+?":             # quantifiers on a literal, not path text
            out.append(c)
        i += 1
    return "".join(out)


def path_regexes():
    """Module-level `NAME_RE = re.compile("…")` -> {NAME: template}, read from the source.

    Reading them instead of importing serve.py keeps the census side-effect-free: importing it runs
    bootstrap against whatever vault the environment resolves to.
    """
    tree = ast.parse(open(SERVE_PY, encoding="utf-8").read())
    out = {}
    for node in tree.body:
        if not isinstance(node, ast.Assign) or len(node.targets) != 1:
            continue
        tgt = node.targets[0]
        val = node.value
        if not (isinstance(tgt, ast.Name) and tgt.id.endswith("_RE")):
            continue
        if not (isinstance(val, ast.Call) and isinstance(val.func, ast.Attribute)
                and val.func.attr == "compile" and val.args
                and isinstance(val.args[0], ast.Constant)):
            continue
        pattern = val.args[0].value
        if isinstance(pattern, str) and pattern.lstrip("^").startswith("/"):
            out[tgt.id] = _template(tgt.id, pattern)
    return out


def dispatched_endpoints():
    """Every (METHOD, path) the Handler's dispatchers can match, read out of the source.

    AST rather than a regex over the text: a path literal inside a comment or a docstring must not
    count, and `path in ("/scrape", …)` (a tuple) has to be seen as three paths, not one string.
    """
    tree = ast.parse(open(SERVE_PY, encoding="utf-8").read())
    re_paths = path_regexes()
    handler = next(n for n in ast.walk(tree)
                   if isinstance(n, ast.ClassDef) and n.name == "Handler")
    found = {}
    for fn in handler.body:
        if not isinstance(fn, ast.FunctionDef) or not fn.name.startswith("do_"):
            continue
        method = fn.name[len("do_"):]
        if method not in ("GET", "POST", "PUT", "PATCH", "DELETE"):
            continue
        paths = set()
        for node in ast.walk(fn):
            if isinstance(node, ast.Constant) and isinstance(node.value, str) \
                    and node.value.startswith("/"):
                paths.add(node.value)
            elif isinstance(node, ast.Name):
                if node.id in re_paths:
                    paths.add(re_paths[node.id])
                elif node.id == "MCP_PATH":
                    paths.add("/mcp")               # the default mount; env-relocatable
        for p in paths:
            p = PREFIX_PATHS.get(p, p)
            if p in NOT_ENDPOINTS:
                continue
            found.setdefault(method, set()).add(p)
    return {(m, p) for m, ps in found.items() for p in ps}


def case_census():
    print("\nA. the census — every dispatched endpoint has a row naming the probe that covers it")
    found = dispatched_endpoints()
    declared = set(COVERAGE)
    missing = sorted(found - declared)
    check("no endpoint is dispatched without a coverage row (add one, and a test, when you add a path)",
          not missing, "uncovered: %s" % (missing,))
    stale = sorted(declared - found)
    check("no coverage row names a path serve.py no longer dispatches",
          not stale, "stale rows: %s" % (stale,))
    bad = sorted(k for k, v in COVERAGE.items()
                 if not any(p in v for p in PROBE_FILES))
    check("every row names at least one known probe", not bad, bad)
    named = {p for v in COVERAGE.values() for p in PROBE_FILES if p in v and p != "self"}
    absent = sorted(p for p in named if not os.path.isfile(os.path.join(HERE, p + ".py")))
    check("every probe a row points at actually exists", not absent, absent)
    print("     %d endpoints dispatched, %d covered" % (len(found), len(declared & found)))


# --------------------------------------------------------------------------------------------------
# the socket harness (same shape as domains_probe / upload_probe)
# --------------------------------------------------------------------------------------------------

def free_port():
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.bind(("127.0.0.1", 0))
    port = s.getsockname()[1]
    s.close()
    return port


def req(port, method, path, body=None, timeout=30, raw=False):
    conn = http.client.HTTPConnection("127.0.0.1", port, timeout=timeout)
    try:
        payload = json.dumps(body).encode() if body is not None else None
        conn.request(method, path, body=payload,
                     headers={"Content-Type": "application/json"} if payload else {})
        r = conn.getresponse()
        data = r.read()
        if raw:
            return r.status, r.getheader("Content-Type") or "", data
        try:
            return r.status, json.loads(data)
        except ValueError:
            return r.status, data
    finally:
        conn.close()


def start_server(port, env_extra=None, allow_upload=False):
    env = dict(ENV)
    env.update(env_extra or {})
    args = [PY, "-m", "wikikb", "serve", "--port", str(port)]
    if allow_upload:
        args.append("--allow-upload")
    proc = subprocess.Popen(args, cwd=META, env=env, stdout=subprocess.PIPE,
                            stderr=subprocess.PIPE, text=True)
    deadline = time.time() + 30
    while time.time() < deadline:
        if proc.poll() is not None:
            break
        try:
            if req(port, "GET", "/health", timeout=1)[0] == 200:
                return proc
        except OSError:
            time.sleep(0.2)
    stop_server(proc)
    print("server on port %d never came up" % port)
    sys.exit(2)


def stop_server(proc):
    if proc.poll() is None:
        try:
            proc.send_signal(signal.SIGINT)
        except (ValueError, OSError, AttributeError):
            proc.terminate()          # Windows Popen.send_signal rejects SIGINT (see upload_probe)
        try:
            proc.wait(timeout=10)
        except subprocess.TimeoutExpired:
            proc.kill()


# --------------------------------------------------------------------------------------------------
# B + C. the read surface, against the live vault (read-only)
# --------------------------------------------------------------------------------------------------

def live_fixture():
    """A (domain, slug) pair that really exists, chosen deterministically from the live vault.

    Hard-coding `keycloak` would make this probe fail on a vault that legitimately holds different
    domains; asking /health is what the endpoints themselves tell a caller to do (do_search's 404
    message says exactly that).
    """
    from wikikb import paths
    doms = sorted(os.path.basename(p) for p in glob.glob(os.path.join(str(paths.WIKI), "reference", "*"))
                  if os.path.isdir(p))
    pages = sorted(glob.glob(os.path.join(str(paths.WIKI), "topics", "*.md")))
    return (doms[0] if doms else None,
            os.path.basename(pages[0])[:-3] if pages else None)


def case_read_surface():
    print("\nB. the read surface over a real socket (live vault, read-only)")
    domain, slug = live_fixture()
    if not domain or not slug:
        check("the live vault has a reference tier and a topic page to read", False,
              "domain=%r slug=%r — case B cannot run" % (domain, slug))
        return
    port = free_port()
    proc = start_server(port, env_extra={"WIKIKB_MODE": "airgapped"})
    try:
        # --- /route
        status, body = req(port, "GET", "/route?q=ldap+user+federation")
        check("GET /route -> 200 {domains:[], confident:bool}",
              status == 200 and isinstance(body.get("domains"), list)
              and isinstance(body.get("confident"), bool), "%s %s" % (status, body))
        check("GET /route with no q -> 400 (not an empty-string route)",
              req(port, "GET", "/route")[0] == 400)

        # --- /search. The handler is rank-tested in faithfulness_probe; what only exists over HTTP
        # is the query-string contract: which params are required, how k is read, what a domain with
        # no reference tier answers.
        status, body = req(port, "GET", "/search?domain=%s&q=ldap&k=3" % domain)
        check("GET /search -> 200, a list of <=k hits carrying id/title/score/snippet",
              status == 200 and isinstance(body, list) and len(body) <= 3
              and all({"id", "title", "score", "snippet"} <= set(h) for h in body),
              "%s %s" % (status, str(body)[:200]))
        check("GET /search honours ?k= (k=1 returns at most one hit)",
              len(req(port, "GET", "/search?domain=%s&q=ldap&k=1" % domain)[1]) <= 1)
        check("GET /search without q -> 400", req(port, "GET", "/search?domain=" + domain)[0] == 400)
        check("GET /search without domain -> 400", req(port, "GET", "/search?q=ldap")[0] == 400)
        status, body = req(port, "GET", "/search?domain=no-such-domain&q=ldap")
        check("GET /search for a domain with no reference tier -> 404 pointing at /health",
              status == 404 and "/health" in body.get("error", ""), "%s %s" % (status, body))

        # --- /expand
        status, body = req(port, "GET", "/expand?domain=%s&q=ldap+federation" % domain)
        check("GET /expand -> 200 {notes:[], previews:[{id,snippet}]} with previews aligned to notes",
              status == 200 and isinstance(body.get("notes"), list)
              and [p["id"] for p in body["previews"]] == body["notes"],
              "%s %s" % (status, str(body)[:200]))
        check("GET /expand without q -> 400", req(port, "GET", "/expand?domain=" + domain)[0] == 400)
        check("GET /expand without domain -> 400", req(port, "GET", "/expand?q=ldap")[0] == 400)

        # --- /page/<slug>
        status, body = req(port, "GET", "/page/" + slug)
        check("GET /page/<slug> -> 200 with frontmatter, body, and the FULL body length beside the slice",
              status == 200 and body.get("slug") == slug and isinstance(body.get("frontmatter"), dict)
              and isinstance(body.get("body"), str)
              and body.get("body_total_chars", -1) >= len(body.get("body", "")),
              "%s %s" % (status, str(body)[:200]))
        total = body.get("body_total_chars", 0)
        check("GET /page/<slug> reports which directory tier the page came from",
              (body.get("path") or "").endswith("/%s.md" % slug), body.get("path"))
        # F1's bounded-slice contract: it only means anything if the REST is reachable.
        status, first = req(port, "GET", "/page/%s?max_chars=200" % slug)
        if total > 200:
            check("GET /page?max_chars= truncates and hands back a next_offset",
                  status == 200 and first.get("truncated") is True
                  and isinstance(first.get("next_offset"), int) and len(first["body"]) <= 200,
                  "%s %s" % (status, {k: v for k, v in first.items() if k != "body"}))
            status, second = req(port, "GET", "/page/%s?offset=%d" % (slug, first["next_offset"]))
            check("...and ?offset= from that next_offset continues the body (every byte reachable)",
                  status == 200 and second["body"] and first["body"] + second["body"] != first["body"],
                  "%s %s" % (status, str(second)[:120]))
        else:
            check("GET /page?max_chars= truncates and hands back a next_offset (page too short — skipped)",
                  status == 200, "%s" % status)
        check("GET /page/<unknown> -> 404", req(port, "GET", "/page/no-such-page-probe-xyz")[0] == 404)
        # SLUG_RE is the traversal guard: it excludes "/" and ".", so a path that is not a bare
        # kebab name never reaches find_page() and never becomes a filesystem path.
        for bad in ("..%2f..%2fetc%2fpasswd", "Not-A-Slug", "-leading-dash"):
            check("GET /page/%s -> 400 (the slug guard, not a filesystem read)" % bad,
                  req(port, "GET", "/page/" + bad)[0] == 400)

        # --- /ask: the full answer path is selftest's smoke (it is seconds of synthesis); what is
        # untested there is the guard, which is what a caller hits first.
        check("GET /ask with no q -> 400", req(port, "GET", "/ask")[0] == 400)

        # --- /docs + /openapi.json: the offline docs page is built from the live spec, so it must
        # be HTML (not the JSON _reply double-encodes) and must name the mount it documents.
        status, ctype, raw = req(port, "GET", "/docs", raw=True)
        check("GET /docs -> 200 text/html naming the paths it documents",
              status == 200 and ctype.startswith("text/html") and b"<" in raw
              and b"/openapi.json" in raw, "%s %s %r" % (status, ctype, raw[:120]))
        status, ctype, raw = req(port, "GET", "/openapi.json", raw=True)
        spec = json.loads(raw) if status == 200 else {}
        check("GET /openapi.json -> 200 application/json, a spec whose paths are the ones served",
              status == 200 and ctype.startswith("application/json")
              and {"/health", "/search", "/expand", "/page/{slug}"} <= set(spec.get("paths", {})),
              "%s %s %s" % (status, ctype, sorted(spec.get("paths", {}))))

        # --- C. the MCP method declines
        print("\nC. the MCP mount's method declines")
        status, body = req(port, "GET", "/mcp")
        check("GET /mcp -> 405 (declining the optional SSE stream is spec-legal; a client reads "
              "405 as an expected non-error, 404 as 'no server here')",
              status == 405 and "POST" in body.get("error", ""), "%s %s" % (status, body))
        status, body = req(port, "DELETE", "/mcp")
        check("DELETE /mcp -> 405 (no stateful sessions are issued, so none can be terminated)",
              status == 405 and "session" in body.get("error", ""), "%s %s" % (status, body))
    finally:
        stop_server(proc)


# --------------------------------------------------------------------------------------------------
# D. the scrape watchlist CRUD in its working form — TEMP vault, online, uploads on
# --------------------------------------------------------------------------------------------------

DOM = "probe-web"
URL = "https://www.example.com/docs/"


def case_scrape_crud():
    print("\nD. the scrape watchlist CRUD over HTTP (temp vault, online + --allow-upload)")
    vault = tempfile.mkdtemp(prefix="wikikb-endpoints-probe-")
    env = {"WIKIKB_VAULT_ROOT": vault,
           "WIKIKB_MODE": "online",
           # A schedule that cannot fire while this probe runs: the toggle below is what is under
           # test, not the harvest it would eventually trigger (which would want the network).
           "WIKIKB_SCRAPE_CRON": "0 3 1 1 *",
           "WIKIKB_SCRAPE_CRON_ENABLED": "0",
           "WIKIKB_AUTO_INGEST": "0"}
    seed = subprocess.run(
        [PY, "-c",
         "import sys; sys.path.insert(0, %r)\n"
         "from wikikb import bootstrap\n"
         "from wikikb.build import domains\n"
         "bootstrap.ensure_startup(label='endpoints_probe')\n"
         "domains.add(%r, ['probe-web-area'], new_areas={'probe-web-area': "
         "'the probe web area — probe documents and probe portals'})\n" % (META, DOM)],
         cwd=META, env={**ENV, **env}, capture_output=True, text=True)
    if seed.returncode != 0:
        check("temp vault seeded with a declared domain", False, (seed.stdout + seed.stderr)[-400:])
        shutil.rmtree(vault, ignore_errors=True)
        return
    port = free_port()
    proc = start_server(port, env_extra=env, allow_upload=True)
    try:
        # --- POST: the stored entry is the CANONICAL url, which is the whole reason the response
        # echoes it rather than returning 201 with no body.
        status, body = req(port, "POST", "/scrape/sources",
                           {"url": "HTTPS://WWW.Example.com/docs/#top", "domain": DOM,
                            "label": "probe"})
        check("POST /scrape/sources -> 201 echoing the CANONICAL url that was stored",
              status == 201 and body.get("added", {}).get("url") == URL, "%s %s" % (status, body))
        status, body = req(port, "POST", "/scrape/sources", {"url": URL, "domain": DOM})
        check("a duplicate POST -> 400 rather than a second entry",
              status == 400, "%s %s" % (status, body))
        status, body = req(port, "POST", "/scrape/sources",
                           {"url": "https://other.test/", "domain": "no-such-domain"})
        check("POST naming an undeclared domain -> 400 at WRITE time (not silently, on every cron tick)",
              status == 400, "%s %s" % (status, body))

        # --- GET reflects it, and reports which extractor is live
        status, body = req(port, "GET", "/scrape/sources")
        check("GET /scrape/sources lists it and names the live extractor",
              status == 200 and [s["url"] for s in body["sources"]] == [URL]
              and "extractor" in body, "%s %s" % (status, str(body)[:200]))

        # --- PATCH is PARTIAL: pausing a source must not reset anything else.
        status, body = req(port, "PATCH", "/scrape/sources", {"url": URL, "enabled": False})
        check("PATCH is partial — {enabled:false} moves only `enabled`, and `label` survives",
              status == 200 and body["changed"] == ["enabled"]
              and body["updated"]["enabled"] is False and body["updated"]["label"] == "probe",
              "%s %s" % (status, body))
        status, body = req(port, "PATCH", "/scrape/sources", {"url": URL, "enabled": False})
        check("a no-op PATCH -> changed:[] with an explicit note (the file is not rewritten)",
              status == 200 and body["changed"] == [] and "note" in body, body)
        status, body = req(port, "PATCH", "/scrape/sources", {"url": URL})
        check("PATCH with nothing but the selector -> 400 naming the patchable fields",
              status == 400 and "nothing to update" in body.get("error", ""), "%s %s" % (status, body))
        status, body = req(port, "PATCH", "/scrape/sources", {"enabled": True})
        check("PATCH without a url -> 400 (the url is what selects the entry)",
              status == 400, "%s %s" % (status, body))
        status, body = req(port, "PATCH", "/scrape/sources", {"url": "https://not-watched.test/",
                                                              "enabled": True})
        check("PATCH on a url that is not on the watchlist -> 404",
              status == 404, "%s %s" % (status, body))
        # The URL is IDENTITY: it names the harvested note and therefore the kb: token citing pages
        # use, so a rename would strand the file under the old slug.
        status, body = req(port, "PATCH", "/scrape/sources", {"url": URL, "new_url": "https://x.test/"})
        check("PATCH cannot rename the url (identity) -> 400",
              status == 400, "%s %s" % (status, body))

        # --- POST /scrape: mounted, and refuses BEFORE queuing anything. Every case here is decided
        # from the body alone, so this probe still opens no outbound socket.
        status, body = req(port, "POST", "/scrape", {"url": URL})
        check("POST /scrape with a url but no domain -> 400 (nothing queued, no fetch)",
              status == 400 and "domain" in body.get("error", ""), "%s %s" % (status, body))
        status, body = req(port, "POST", "/scrape", {"url": URL, "domain": "no-such-domain"})
        check("POST /scrape for an undeclared domain -> 400 pointing at /health",
              status == 400 and "/health" in body.get("error", ""), "%s %s" % (status, body))
        status, body = req(port, "POST", "/scrape", {"url": URL, "domain": DOM, "match": "sideways"})
        check("POST /scrape with an unknown match mode -> 400 naming the valid ones",
              status == 400 and "match must be" in body.get("error", ""), "%s %s" % (status, body))
        status, body = req(port, "POST", "/scrape", {"url": URL, "domain": DOM, "max_indexes": "lots"})
        check("POST /scrape with a non-integer max_indexes -> 400",
              status == 400, "%s %s" % (status, body))
        status, body = req(port, "POST", "/scrape", {"url": URL, "domain": DOM,
                                                     "archives": ["no-such-archive"]})
        check("POST /scrape naming an unknown archive -> 400",
              status == 400, "%s %s" % (status, body))

        # --- POST /scrape/cron: a RUNTIME override that deliberately does not rewrite .env, so the
        # status has to keep reporting the boot default beside the live flag.
        status, body = req(port, "GET", "/scrape/cron")
        check("GET /scrape/cron reports the live flag and the boot default separately",
              status == 200 and body.get("enabled") is False and "env_default" in body
              and "schedule" in body, "%s %s" % (status, body))
        status, body = req(port, "POST", "/scrape/cron", {"enabled": True})
        check("POST /scrape/cron {enabled:true} flips it at runtime",
              status == 200 and body.get("enabled") is True, "%s %s" % (status, body))
        status, body = req(port, "GET", "/scrape/cron")
        check("...the runtime override is visible while the boot default stays false (no .env rewrite)",
              status == 200 and body.get("enabled") is True and body.get("env_default") is False,
              "%s %s" % (status, body))
        req(port, "POST", "/scrape/cron", {"enabled": False})
        status, body = req(port, "POST", "/scrape/cron", {"schedule": "@hourly"})
        check("POST /scrape/cron without `enabled` -> 400 naming the shape it wants",
              status == 400 and "enabled" in body.get("error", ""), "%s %s" % (status, body))

        # --- DELETE, and what it deliberately does NOT do
        status, body = req(port, "DELETE", "/scrape/sources?url=" + URL)
        check("DELETE /scrape/sources?url= -> 200 with the removed entry",
              status == 200 and body.get("removed", {}).get("url") == URL, "%s %s" % (status, body))
        check("...and says what it kept, so the caller need not guess whether notes went with it",
              "note" in body, body)
        status, body = req(port, "DELETE", "/scrape/sources?url=" + URL)
        check("DELETE of an entry that is already gone -> 404", status == 404, "%s %s" % (status, body))
        status, body = req(port, "DELETE", "/scrape/sources")
        check("DELETE with no url at all -> 400 naming both accepted shapes",
              status == 400 and "url" in body.get("error", ""), "%s %s" % (status, body))
        status, body = req(port, "GET", "/scrape/sources")
        check("...and the watchlist is empty again", body.get("sources") == [], body.get("sources"))
    finally:
        stop_server(proc)
        shutil.rmtree(vault, ignore_errors=True)


# --------------------------------------------------------------------------------------------------
# E. job control — the DELETE half of /jobs, which nothing requested before
# --------------------------------------------------------------------------------------------------

def case_job_control():
    print("\nE. job control (temp vault, airgapped — cancelling is mode-independent)")
    vault = tempfile.mkdtemp(prefix="wikikb-jobs-probe-")
    # auto-ingest OFF so nothing can queue a real conversion chain while this talks to the server;
    # every case below is decided before any work would run.
    env = {"WIKIKB_VAULT_ROOT": vault, "WIKIKB_MODE": "airgapped", "WIKIKB_AUTO_INGEST": "0"}
    port_off, port_on = free_port(), free_port()
    off = start_server(port_off, env_extra=env, allow_upload=False)
    try:
        # GET /jobs is a read and stays open; the DELETEs are writes — cancelling a job decides what
        # does NOT get written — so they hide behind --allow-upload like every other write.
        unknown = req(port_off, "DELETE", "/no-such-path")
        check("GET /jobs stays open with uploads off (it is a read)",
              req(port_off, "GET", "/jobs")[0] == 200)
        for path in ("/jobs", "/jobs/deadbeefcafe"):
            check("DELETE %s is byte-identical to an unknown path when uploads are off" % path,
                  req(port_off, "DELETE", path) == unknown,
                  "%s vs %s" % (req(port_off, "DELETE", path), unknown))
    finally:
        stop_server(off)
    on = start_server(port_on, env_extra=env, allow_upload=True)
    try:
        status, body = req(port_on, "DELETE", "/jobs/not-a-job-id")
        check("DELETE /jobs/<malformed> -> 400 (the id shape is checked before the registry)",
              status == 400 and "invalid job id" in body.get("error", ""), "%s %s" % (status, body))
        status, body = req(port_on, "DELETE", "/jobs/deadbeefcafe")
        check("DELETE /jobs/<well-formed but unknown> -> 404, not a silent 200",
              status == 404, "%s %s" % (status, body))
        status, body = req(port_on, "DELETE", "/jobs")
        check("DELETE /jobs -> 200 reporting what it dropped, with the live stats beside it",
              status == 200 and isinstance(body.get("stats"), dict)
              and "pending" in body["stats"], "%s %s" % (status, body))
        # `running` is a SEPARATE opt-in: discarding work that has not started and aborting work in
        # flight are different decisions, so the default must not do the second one.
        status, body = req(port_on, "DELETE", "/jobs?running=true")
        check("DELETE /jobs?running=true is accepted as the separate, explicit opt-in",
              status == 200 and isinstance(body.get("stats"), dict), "%s %s" % (status, body))
        # A DELETE with a declared body must be DRAINED, or the next request on the same keep-alive
        # connection is parsed starting mid-body — the bug this shape exists to prevent.
        conn = http.client.HTTPConnection("127.0.0.1", port_on, timeout=15)
        try:
            conn.request("DELETE", "/jobs", body=b'{"running": false}',
                         headers={"Content-Type": "application/json"})
            first = conn.getresponse()
            first.read()
            conn.request("GET", "/health")
            second = conn.getresponse()
            second.read()
            check("a DELETE /jobs body is drained, so the next request on the same connection is intact",
                  first.status == 200 and second.status == 200,
                  "first=%s second=%s" % (first.status, second.status))
        finally:
            conn.close()
    finally:
        stop_server(on)
        shutil.rmtree(vault, ignore_errors=True)


def main():
    print("=" * 86)
    print("ENDPOINTS PROBE — every dispatched HTTP endpoint is covered, and the gaps are covered here")
    print("=" * 86)
    case_census()
    case_read_surface()
    case_scrape_crud()
    case_job_control()
    failed = len(checks) - sum(checks)
    print("-" * 86)
    print("%d/%d passed%s" % (sum(checks), len(checks), "" if not failed else "  — FAILURES ABOVE"))
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
