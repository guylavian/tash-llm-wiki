# SPEC-ui — the console

Status: adopted 2026-08-09 · Phase 6 · branch `factory` · **wired to the live API** (see §8)
Clause IDs are `U-n`; `_meta/tests/ui_contract_probe.py` asserts the ones checkable from Python,
`_meta/ui/test/` covers the renderer, and the bundle check enforces U-2 at build time.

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
**Domains** (declare, inspect coverage, remove), health annunciators.

**U-5a (the line between config and content).** The original wording put "taxonomy management"
out of scope alongside page editing. That conflated two different things, and the distinction is
what decides every future screen:

- **Content editing stays out.** A page carries `sources:`, `provenance:` counts and a status the
  Confidence gate reads. A web editor would have to enforce that contract and cannot, so it would
  become a second write path into content whose rules the UI does not know. The vault is edited by
  the pipeline and by Obsidian.
- **Domain declaration comes in.** `POST/PATCH/DELETE /domains` already enforces every rule
  itself: kebab-case identity, areas that must exist in the flat union, name-consistency across
  the four readers that parse `taxonomy.md`, and a refusal to remove a domain pages still declare.
  A button here calls the same guarded endpoint `wikikb domains` calls. Nothing is bypassed, so
  there is nothing for the UI to get wrong.

The test for any future screen is that sentence: does the API enforce the rule, or would the UI
have to? The first is a screen; the second is a second source of truth.

**U-5b (removal shows its refusal, never routes around it).** `DELETE /domains/<name>` answers
409 while pages still declare the domain. The UI surfaces that refusal and the page count
verbatim; `?force=true` is offered only as an explicit second action, labelled with what it
leaves behind. Withdrawing what a domain *knows* is Operation: RETRACT, not a config edit.

**Still out of scope**: page editing, anything per-user.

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

## 8. State

> The `wikikb-console.jsx` prototype arrived after the first pass and is now wired: its
> flight-strip design, screens and CSS are unchanged, and its entire mock layer is gone.

**Built and verified:** all three bays driven by the live API (U-5) · typed client and generated
manifest (U-9) · contract probe in the suite, mode-aware (U-9) · token screen with a terminal 401
(U-3, U-4) · answer and page bodies through the safe parser (U-6) · strip state derived from the
job runner's completed steps, with poll backoff (U-7) · verbatim log tails (U-8) · nginx sidecar
and initContainer, `ui.enabled: true` (U-1) · bundle build asserting no external resource load,
with every exclusion named and counted (U-2).

**The prototype's simulation is removed, and the probe guards against its return**: no
`setInterval` progression, no `MOCK_*` constants, no hard-coded watchlist. `MERGED` now appears
only when `GET /jobs` reports `done`.

**Not built:** the Vitest suite and the Playwright e2e against a mock server, and therefore
sabotage cases U-S3 (401 mid-session) and U-S4 (a job that never completes) — both need a browser
harness. U-S1 and U-S2 are demonstrated. The live analyst drill (brief §7) is still gated on
Phase 2's A-checks.

**Typography note:** the prototype's Google Fonts `@import` was removed for U-2. The CSS keeps
its local fallback stacks, so the console renders in system condensed/mono rather than Barlow.
Vendor the woff2 files into `_meta/ui/assets/` if exact typography matters — that is the one
visual difference from the prototype.
