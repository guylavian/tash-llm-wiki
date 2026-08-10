#!/usr/bin/env python3
"""upload_probe.py — behaviour probe for the /files write surface (serve.py). stdlib only,
no network (loopback only).

WHY: the trust-boundary checklist (CLAUDE.md, PLAN-graphify-pdf-upload.md Phase 2) lives entirely
inside do_POST/do_upload; this drives the REAL server over a REAL loopback socket (not the do_upload
function in isolation), so what's asserted is the actual HTTP framing — status codes, Content-Length
handling, connection lifecycle — not a mock of it. Mirrors selftest.py's #49 "serve smoke" pattern
(ephemeral port, poll /health, SIGINT -> clean exit) but as its own script since it needs two server
instances (disabled vs --allow-upload) and http.client (not urllib) for raw, unnormalized request paths.

The upload moved from `PUT /upload/<domain>/<file>.pdf` to `POST /files/<domain>/<file>.pdf` on
2026-08-08, when the surface grew a full CRUD. The retired PUT is probed too: it must still answer a
404 identical to an unknown path, because DELETING do_PUT would make the stdlib answer 501
"Unsupported method" — a different response, and therefore a fingerprint.

Two servers, spawned in turn on ephemeral loopback ports:
  1. WITHOUT --allow-upload  — POST and DELETE must be byte-identical (status + body) to an unknown
     GET path, so a disabled write surface is unfingerprintable; GET /files stays open (a read).
  2. WITH --allow-upload     — happy-path store, traversal-path rejection, oversize-Content-Length
     rejection (must not hang), non-%PDF-body rejection (415), duplicate-upload rejection (409),
     and the CRUD round trip: the stored file appears in GET /files with a derived id, reads back at
     GET /files/<id>, previews under ?dry_run=true without deleting, and DELETE removes it.

Any file this probe stores under _sources/keycloak/_raw/pdfs/ is removed in a `finally`, AND its row
is dropped from the live origin ledger — the raw tier is immutable ground truth and the ledger is
vault data, so a stray probe artifact in either would violate that.

Usage:  python3 wiki/_meta/tests/upload_probe.py
Exit code: 0 = all pass, 1 = a case failed, 2 = a server never came up.
"""
import http.client
import json
import os
import signal
import socket
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))      # _meta/tests
META = os.path.dirname(HERE)                            # _meta
sys.path.insert(0, META)  # test bootstrap: make `import wikikb` importable
# WIKI comes from wikikb.paths — the ONE definition. Re-deriving it here as
# `os.path.dirname(META)` silently broke when content moved under <repo>/vault/ (2026-08-05),
# and it also ignored WIKIKB_VAULT_ROOT, so a sandboxed run probed the live tree.
from wikikb import origins as _origins  # noqa: E402 — the ledger this probe must not pollute
from wikikb import paths as _paths  # noqa: E402 — must follow the sys.path bootstrap
WIKI = str(_paths.WIKI)
PY = sys.executable
ENV = {**os.environ, "PYTHONPATH": META + os.pathsep + os.environ.get("PYTHONPATH", ""),
       # A stored upload now TRIGGERS the conversion chain by default (serve.AUTO_INGEST). This
       # probe stores five fixture PDFs, so leaving that on would run pdf_to_corpus →
       # corpus_to_vault → build against the LIVE vault — rewriting reference/keycloak/ and the
       # whole link graph as a side effect of a trust-boundary test. The probe's subject is the
       # boundary, not the chain (mode_probe.py covers the runner), so it opts out explicitly.
       "WIKIKB_AUTO_INGEST": "0",
       # Likewise: an inherited WIKIKB_MODE from the operator's shell must not change what is
       # being probed here.
       "WIKIKB_MODE": "airgapped"}

PROBE_DOMAIN = "keycloak"                               # declared in taxonomy.md, corpus-backed but
                                                         # the _raw/ drop convention is domain-shape-agnostic
PROBE_NAME = "zz-upload-probe-%d.pdf" % os.getpid()     # unique per run; never collides with a real drop
PROBE_DIR = os.path.join(WIKI, "_sources", PROBE_DOMAIN, "_raw", "pdfs")
PROBE_PATH = os.path.join(PROBE_DIR, PROBE_NAME)
# The vault-relative path the API reports and the ledger keys on — POSIX separators on EVERY
# platform. `stored` is a JSON field, not a local filesystem path, so a Windows server must not
# hand a client `_sources\keycloak\...`; the same normalized form is what origin_id() hashes,
# so an id minted on Windows matches one minted on Linux for the same file.
PROBE_REL = "_sources/%s/_raw/pdfs/%s" % (PROBE_DOMAIN, PROBE_NAME)
PDF_BYTES = b"%PDF-1.4\n%% upload_probe.py fixture\n"

checks = []


def check(name, ok, detail=""):
    checks.append((name, ok))
    print("  %s  %s%s" % ("PASS" if ok else "FAIL", name, ("  — " + detail) if detail and not ok else ""))


def free_port():
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.bind(("127.0.0.1", 0))
    port = s.getsockname()[1]
    s.close()
    return port


def raw_request(port, method, path, body=None, headers=None, timeout=5):
    """http.client, not urllib — it sends `path` on the wire EXACTLY as given, with no ../ or
    percent-decoding normalization, so a traversal attempt reaches the server unmangled."""
    conn = http.client.HTTPConnection("127.0.0.1", port, timeout=timeout)
    try:
        conn.request(method, path, body=body, headers=headers or {})
        r = conn.getresponse()
        return r.status, r.read()
    finally:
        conn.close()


def start_server(port, allow_upload):
    args = [PY, "-m", "wikikb", "serve", "--port", str(port)]
    if allow_upload:
        args.append("--allow-upload")
    proc = subprocess.Popen(args, cwd=META, env=ENV, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    deadline = time.time() + 5
    up = False
    while time.time() < deadline and not up:
        try:
            status, _ = raw_request(port, "GET", "/health", timeout=0.5)
            up = status == 200
        except OSError:
            time.sleep(0.2)
    if not up:
        stop_server(proc)
        print("server on port %d never came up" % port)
        sys.exit(2)
    return proc


def stop_server(proc):
    if proc.poll() is None:
        try:
            proc.send_signal(signal.SIGINT)
        except (ValueError, OSError, AttributeError):
            # Windows Popen.send_signal accepts only SIGTERM/CTRL_*_EVENT and raises ValueError for
            # SIGINT, which crashed this probe in its own `finally` before it could report. Same
            # fallback as mode_probe.py.
            proc.terminate()
        try:
            proc.wait(timeout=5)
        except subprocess.TimeoutExpired:
            proc.kill()


def cleanup():
    try:
        if os.path.isfile(PROBE_PATH):
            os.remove(PROBE_PATH)
    except OSError:
        pass
    # The ledger is VAULT DATA, so a probe row left in it is exactly the stray artifact the file
    # cleanup exists to prevent. Dropped by id, and by every id this probe could have minted —
    # the non-%PDF and oversize attempts are refused before registration, but a future change to
    # the order of those checks must not silently start leaking rows.
    for name in (PROBE_NAME, "not-a-pdf-probe.pdf", "oversize-probe.pdf"):
        rel = "_sources/%s/_raw/pdfs/%s" % (PROBE_DOMAIN, name)
        try:
            _origins.forget(_origins.origin_id("file", PROBE_DOMAIN, rel))
        except Exception:                      # noqa: BLE001 — cleanup must never mask a real failure
            pass
    # Only remove pdfs/ and _raw/ if THIS probe emptied them out again — never touch
    # _sources/<domain>/ itself (pre-existing, may hold real hand-authored notes).
    for d in (PROBE_DIR, os.path.dirname(PROBE_DIR)):
        try:
            if os.path.isdir(d) and not os.listdir(d):
                os.rmdir(d)
        except OSError:
            pass


def run_disabled():
    port = free_port()
    proc = start_server(port, allow_upload=False)
    try:
        get_status, get_body = raw_request(port, "GET", "/no-such-path")
        post_status, post_body = raw_request(port, "POST", "/files/%s/x.pdf" % PROBE_DOMAIN, body=PDF_BYTES)
        check("disabled server: POST /files byte-identical (status+body) to an unknown GET path",
              post_status == get_status == 404 and post_body == get_body,
              "post=(%s,%r) get=(%s,%r)" % (post_status, post_body, get_status, get_body))
        del_status, del_body = raw_request(port, "DELETE", "/files/000000000000")
        check("disabled server: DELETE /files/<id> byte-identical to an unknown GET path",
              del_status == get_status == 404 and del_body == get_body,
              "delete=(%s,%r)" % (del_status, del_body))
        # The RETIRED verb. A deleted do_PUT would leak the stdlib's 501 and confirm the method once
        # existed here; it must be the same hidden 404 as everything else.
        put_status, put_body = raw_request(port, "PUT", "/upload/%s/x.pdf" % PROBE_DOMAIN, body=PDF_BYTES)
        check("retired PUT /upload -> the same hidden 404, never a stdlib 501",
              put_status == get_status == 404 and put_body == get_body,
              "put=(%s,%r)" % (put_status, put_body))
        # GET /files is a READ and stays open even with the write surface off — same rule as
        # GET /scrape/sources: listing what is already in the vault changes nothing.
        status, _ = raw_request(port, "GET", "/files")
        check("disabled server: GET /files stays open (it is a read)", status == 200, "status=%s" % status)
    finally:
        stop_server(proc)


def run_enabled():
    port = free_port()
    proc = start_server(port, allow_upload=True)
    try:
        # happy path
        status, data = raw_request(port, "POST", "/files/%s/%s" % (PROBE_DOMAIN, PROBE_NAME), body=PDF_BYTES)
        obj = json.loads(data) if status == 201 else {}
        stored_ok = obj.get("stored") == PROBE_REL and "next" in obj
        on_disk = os.path.isfile(PROBE_PATH) and open(PROBE_PATH, "rb").read() == PDF_BYTES
        check("happy path: 201 + stored/next, file lands under _sources/<domain>/_raw/pdfs/",
              status == 201 and stored_ok and on_disk, "status=%s body=%r on_disk=%s" % (status, data, on_disk))

        # traversal path rejected — raw ".." in the request-target, never normalized by http.client,
        # so UPLOAD_RE simply fails to match (its groups exclude "/") and it falls into the same
        # hidden 404 as the disabled case; nothing is ever written outside _sources/.
        status, data = raw_request(port, "POST", "/files/%s/../../etc/passwd.pdf" % PROBE_DOMAIN, body=PDF_BYTES)
        check("traversal path rejected (unmatched -> hidden 404, no write)",
              status == 404, "status=%s body=%r" % (status, data))

        # oversize Content-Length rejected WITHOUT hanging — declare > the 50 MB cap but only send a
        # few real bytes; the server must 413 off the header alone, never blocking on rfile.read().
        t0 = time.time()
        status, data = raw_request(port, "POST", "/files/%s/oversize-probe.pdf" % PROBE_DOMAIN, body=b"tiny",
                                   headers={"Content-Length": str(50 * 1024 * 1024 + 1)})
        elapsed = time.time() - t0
        check("oversize Content-Length -> 413, no hang",
              status == 413 and elapsed < 4.0, "status=%s elapsed=%.2fs body=%r" % (status, elapsed, data))

        # non-%PDF body rejected
        status, data = raw_request(port, "POST", "/files/%s/not-a-pdf-probe.pdf" % PROBE_DOMAIN, body=b"hello world")
        check("non-%PDF body -> 415", status == 415, "status=%s body=%r" % (status, data))

        # duplicate upload rejected — same filename as the happy-path upload above, O_EXCL -> 409
        status, data = raw_request(port, "POST", "/files/%s/%s" % (PROBE_DOMAIN, PROBE_NAME), body=PDF_BYTES)
        check("duplicate upload -> 409, no overwrite", status == 409, "status=%s body=%r" % (status, data))

        # --- the CRUD round trip -------------------------------------------------------------
        # The id must be the DERIVED one (sha1 of kind|domain|path), not a minted uuid: that is
        # what makes a hand-dropped file addressable by the same route as an uploaded one.
        want_id = _origins.origin_id("file", PROBE_DOMAIN, PROBE_REL)
        check("upload returns the DERIVED id (a hand-dropped file gets the same one)",
              obj.get("id") == want_id, "got=%r want=%r" % (obj.get("id"), want_id))

        status, data = raw_request(port, "GET", "/files?domain=%s" % PROBE_DOMAIN)
        listing = json.loads(data) if status == 200 else {}
        row = next((f for f in listing.get("files", []) if f["id"] == want_id), None)
        check("GET /files lists the upload as `pending` (staged, not yet ingested)",
              status == 200 and row is not None and row.get("status") == "pending"
              and row.get("on_disk") is True,
              "status=%s row=%r" % (status, row))

        status, data = raw_request(port, "GET", "/files/%s" % want_id)
        one = json.loads(data) if status == 200 else {}
        check("GET /files/<id> reads it back with notes + dependents",
              status == 200 and one.get("ref") == PROBE_REL and one.get("notes") == []
              and one.get("dependents") == [],
              "status=%s body=%r" % (status, data[:200]))

        # dry_run must run the same plan and execute NONE of it — the file survives.
        status, data = raw_request(port, "DELETE", "/files/%s?dry_run=true" % want_id)
        plan = json.loads(data) if status == 200 else {}
        check("DELETE ?dry_run=true reports the plan and deletes nothing",
              status == 200 and plan.get("dry_run") is True
              and PROBE_REL in (plan.get("raw") or []) and os.path.isfile(PROBE_PATH),
              "status=%s on_disk=%s body=%r" % (status, os.path.isfile(PROBE_PATH), data[:200]))

        status, data = raw_request(port, "DELETE", "/files/%s" % want_id)
        gone = json.loads(data) if status == 200 else {}
        check("DELETE /files/<id> removes the staged file and the ledger row",
              status == 200 and gone.get("deleted") is True
              and (gone.get("removed") or {}).get("raw") == 1
              and not os.path.isfile(PROBE_PATH),
              "status=%s on_disk=%s body=%r" % (status, os.path.isfile(PROBE_PATH), data[:200]))

        status, _ = raw_request(port, "GET", "/files/%s" % want_id)
        check("GET /files/<deleted id> -> 404", status == 404, "status=%s" % status)
    finally:
        stop_server(proc)


def main():
    print("=" * 70)
    print("FILES PROBE — POST/GET/DELETE /files  (probe file: %s)" % PROBE_NAME)
    print("=" * 70)
    try:
        run_disabled()
        run_enabled()
    finally:
        cleanup()
    failed = [n for n, ok in checks if not ok]
    print("-" * 70)
    print("%d/%d passed%s" % (len(checks) - len(failed), len(checks), "" if not failed else "  — FAILURES ABOVE"))
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
