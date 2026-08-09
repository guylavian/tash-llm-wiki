# SPEC-ui — the console

Status: adopted 2026-08-09 · Phase 6 · branch `factory` · **partial** (see §8)
Clause IDs are `U-n`; `_meta/tests/ui_contract_probe.py` asserts the ones that are checkable
from Python, and `_meta/ui/test/` covers the renderer.

> **MISSING INPUT.** The brief says to wire "the existing flight-strip console
> (`wikikb-console.jsx` prototype)". That file does not exist anywhere in the repo. This phase
> therefore builds from the contract rather than wiring a prototype, and §8 records honestly
> which parts landed.

---

## 1. Serving

**U-1 (nginx sidecar, same origin).** The SPA is served by an nginx sidecar in the wikikb pod:
static assets, plus `/api/` proxied to `127.0.0.1:8642`. Same-origin comes from the sidecar, not
from CORS — **zero diffs to `serve/`**. A CORS policy would be a security decision taken in the
API to satisfy a UI, which is the wrong place for it.

**U-2 (self-contained bundle, zero CDN).** Every font, style and script is local. This UI has to
run unchanged inside the sealed network, where a CDN reference is not a slow load — it is a blank
page. The build asserts no external URL appears in the output.

---

## 2. Auth

**U-3 (scaffold posture, one seam).** A token screen; the token lives in `sessionStorage`; every
fetch carries `Authorization: Bearer`. Any `401` clears the token and returns to the screen.

The token source sits behind **one interface** so that Phase 1's oauth2-proxy replaces it without
a single screen changing. That is the whole point of the seam: the scaffold posture (D-18) is
temporary by design, and a token read directly in twelve components would make replacing it a
rewrite.

**U-4 (a 401 must not produce a retry storm).** Clearing the token and showing the screen is
terminal for that request. Retrying an unauthorised call in a loop is how a UI turns one expired
token into a denial of service against its own API.

---

## 3. Screens

**U-5.** Ingest (PDF upload, URL harvest, a strip board polling `GET /jobs`), Ask/Browse (verdict
stamp, `kb:` citations, wikilinks resolving through `/page/{slug}`, expand), Watchlist CRUD,
health annunciators.

**Explicitly out of scope**: page editing, taxonomy management, anything per-user. The vault is
edited by the pipeline and by Obsidian; a web editor would be a second write path into content
whose provenance rules the UI does not enforce.

---

## 4. Safety

**U-6 (API content renders inert).** Page and answer content is rendered as **text**, with
wikilinks parsed by our own renderer. Never `innerHTML`, never `dangerouslySetInnerHTML`, on
anything that came from the API.

This is not hypothetical: the vault ingests scraped web pages, and a harvested note is attacker-
influenced content that a reviewer may never have read. The renderer must make a page containing
`<script>` or `[[link|onclick=...]]` render as visible, harmless text.

---

## 5. Honesty

**U-7 (every UI state maps to an API truth).** No optimistic "MERGED" before the job reports it.
A strip shows what `GET /jobs` says and nothing more — a UI that guesses ahead of the backend is
indistinguishable from one that is lying, at exactly the moment someone is trying to diagnose
something.

**U-8 (errors surface verbatim).** Job failures show the real log tail, not an invented friendly
message. "Something went wrong" is the sentence that costs an operator twenty minutes.

---

## 6. Contract

**U-9 (the drift alarm).** The client emits a generated `api-manifest.json` of every path+method
it calls. `ui_contract_probe.py` asserts each one exists in `openapi.py`. When `serve`'s API
moves, the suite fails — instead of the UI failing in a browser, later, for a user.

**U-10 (a needed-but-absent endpoint is a proposal, not an invention).** If a screen needs
something the API does not offer, that is an upstream ask. Inventing a client-side approximation
produces a UI that disagrees with the system it displays.

---

## 7. Sabotage

**U-11.** Each of these must be *seen* failing: remove an endpoint from the mock → contract probe
red; inject `<script>` and `[[link|onclick]]` payloads → renders inert; 401 mid-session → token
screen, no retry storm; a job that never completes → shows RUNNING honestly with poll backoff.

---

## 8. What landed tonight, and what did not

Recorded here rather than in a report, because a spec that describes unbuilt things as built is
the most expensive kind of documentation.

**Landed:** this spec · the typed API client and its generated manifest (U-9) · the contract
probe, wired into the suite · the wikilink/text renderer and its hostile-input tests (U-6) · the
nginx sidecar and configmap (U-1, U-2) · sabotage U-S1 and U-S2 demonstrated.

**Not landed:** the React screens (U-5), the Vitest suite, the Playwright e2e against a mock, and
sabotage U-S3/U-S4 — those need the screens to exist. The live analyst drill (§7 of the brief) is
gated on Phase 2's A-checks, which did not complete.

The pieces that landed are the ones that keep working when the API moves and the ones that fail
loudly if it does; the screens are the part that a prototype was supposed to supply.
