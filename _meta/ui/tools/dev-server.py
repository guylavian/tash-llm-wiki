#!/usr/bin/env python3
"""Local dev server for the console — the same contract the nginx sidecar provides.

    python3 tools/dev-server.py [--port 8173] [--api http://127.0.0.1:8642]

Serves `dist/` and proxies `/api/` to the running API, so the browser sees ONE origin exactly as
it will in the pod. Without this you would need CORS to develop, and CORS in `serve/` is the
thing SPEC-ui U-1 exists to avoid — a security decision taken in the API to satisfy a UI.

stdlib only, no dependency, works offline: this has to be runnable inside the sealed network for
the same reason the bundle has to be.
"""
import argparse
import http.server
import os
import urllib.error
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
DIST = os.path.join(HERE, "..", "dist")

HOP_BY_HOP = {"connection", "keep-alive", "transfer-encoding", "upgrade", "te", "trailer",
              "proxy-authorization", "proxy-authenticate"}


class Handler(http.server.SimpleHTTPRequestHandler):
    api = "http://127.0.0.1:8642"

    def __init__(self, *a, **kw):
        super().__init__(*a, directory=DIST, **kw)

    # --- proxy ------------------------------------------------------------------------------
    def _proxy(self):
        target = self.api.rstrip("/") + self.path[len("/api"):]
        length = int(self.headers.get("Content-Length") or 0)
        body = self.rfile.read(length) if length else None
        req = urllib.request.Request(target, data=body, method=self.command)
        for k, v in self.headers.items():
            if k.lower() not in HOP_BY_HOP and k.lower() != "host":
                req.add_header(k, v)
        try:
            with urllib.request.urlopen(req, timeout=120) as r:
                self._relay(r.status, r.headers, r.read())
        except urllib.error.HTTPError as e:
            # Relay the REAL status and body — a dev server that turns a 401 into a 500 hides
            # exactly the behaviour U-4 is about.
            self._relay(e.code, e.headers, e.read())
        except urllib.error.URLError as e:
            msg = ('{"error": "dev-server cannot reach the API at %s: %s"}' % (self.api, e)).encode()
            self._relay(502, {"Content-Type": "application/json"}, msg)

    def _relay(self, status, headers, body):
        self.send_response(status)
        for k, v in (headers.items() if hasattr(headers, "items") else headers.items()):
            if k.lower() not in HOP_BY_HOP and k.lower() != "content-length":
                self.send_header(k, v)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    # --- routing ----------------------------------------------------------------------------
    def do_GET(self):
        if self.path.startswith("/api"):
            return self._proxy()
        # SPA routing: unknown paths belong to the app, mirroring the sidecar's try_files. /api
        # is matched FIRST above, so a mistyped API call still fails as an API call instead of
        # quietly returning index.html (which is how a fetch ends up parsing HTML as JSON).
        path = self.translate_path(self.path)
        if not os.path.exists(path) and "." not in os.path.basename(self.path):
            self.path = "/index.html"
        return super().do_GET()

    def do_POST(self):
        return self._proxy()

    do_PUT = do_PATCH = do_DELETE = do_POST

    def log_message(self, fmt, *args):
        print("dev %s" % (fmt % args), flush=True)


def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    # NOT 5173: that is Vite's default, and a machine running any other front-end project
    # ends up with two listeners on it — one on IPv4, one on IPv6 — after which
    # `localhost:5173` resolves to whichever the OS prefers and you debug the wrong server.
    ap.add_argument("--port", type=int, default=8173)
    ap.add_argument("--api", default="http://127.0.0.1:8642")
    a = ap.parse_args()

    if not os.path.isdir(DIST):
        raise SystemExit("no dist/ — run `npm run build` first")

    Handler.api = a.api
    print("console  http://127.0.0.1:%d" % a.port)
    print("api      %s  (proxied at /api)" % a.api)
    http.server.ThreadingHTTPServer(("127.0.0.1", a.port), Handler).serve_forever()


if __name__ == "__main__":
    main()
