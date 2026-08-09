// The typed API client. Every call the console makes goes through here, and `npm run manifest`
// (or tools/gen-manifest.js) emits api-manifest.json from ENDPOINTS — which ui_contract_probe.py
// then checks against openapi.py (SPEC-ui U-9).
//
// One list, one place. A fetch written inline in a component is a call the drift alarm cannot
// see, and the whole point of the alarm is that the UI fails in the test suite rather than in
// somebody's browser three weeks later.

export const ENDPOINTS = [
  { id: "health",         method: "GET",    path: "/health" },
  { id: "route",          method: "GET",    path: "/route" },
  { id: "search",         method: "GET",    path: "/search" },
  { id: "ask",            method: "GET",    path: "/ask" },
  { id: "expand",         method: "GET",    path: "/expand" },
  { id: "page",           method: "GET",    path: "/page/{slug}" },
  { id: "jobs",           method: "GET",    path: "/jobs" },
  { id: "job",            method: "GET",    path: "/jobs/{id}" },
  { id: "upload",         method: "PUT",    path: "/upload/{domain}/{filename}" },
  { id: "ingest",         method: "POST",   path: "/ingest/{domain}" },
  { id: "scrapeSources",  method: "GET",    path: "/scrape/sources" },
  { id: "scrapeAdd",      method: "POST",   path: "/scrape/sources" },
  { id: "scrapeUpdate",   method: "PATCH",  path: "/scrape/sources" },
  { id: "scrapeRemove",   method: "DELETE", path: "/scrape/sources" },
  { id: "scrapeRun",      method: "POST",   path: "/scrape" },
  { id: "scrapeCron",     method: "GET",    path: "/scrape/cron" },
  { id: "domains",        method: "GET",    path: "/domains" },
  { id: "domainAdd",      method: "POST",   path: "/domains" },
  { id: "domainRead",     method: "GET",    path: "/domains/{domain}" },
  { id: "domainUpdate",   method: "PATCH",  path: "/domains/{domain}" },
  { id: "domainRemove",   method: "DELETE", path: "/domains/{domain}" },
];

// U-3: the ONE token seam. Phase 1's oauth2-proxy replaces this object and nothing else — a
// token read directly inside components would make that swap a rewrite instead of a deletion.
export const tokenSource = {
  get() { return sessionStorage.getItem("wikikb-token") || ""; },
  set(t) { sessionStorage.setItem("wikikb-token", t); },
  clear() { sessionStorage.removeItem("wikikb-token"); },
};

export class Unauthorized extends Error {}

function fill(path, params = {}) {
  return path.replace(/\{(\w+)\}/g, (_, k) => {
    if (params[k] === undefined) throw new Error(`missing path param ${k} for ${path}`);
    return encodeURIComponent(params[k]);
  });
}

export async function call(id, { params = {}, query = {}, body, onUnauthorized } = {}) {
  const ep = ENDPOINTS.find((e) => e.id === id);
  if (!ep) throw new Error(`unknown endpoint ${id}`);

  const qs = new URLSearchParams(
    Object.entries(query).filter(([, v]) => v !== undefined && v !== "")
  ).toString();
  const url = `/api${fill(ep.path, params)}${qs ? `?${qs}` : ""}`;

  const res = await fetch(url, {
    method: ep.method,
    headers: {
      Authorization: `Bearer ${tokenSource.get()}`,
      ...(body !== undefined ? { "Content-Type": "application/json" } : {}),
    },
    body: body === undefined ? undefined : (typeof body === "string" ? body : JSON.stringify(body)),
  });

  if (res.status === 401) {
    // U-4: terminal. Clear, hand control back to the token screen, and DO NOT retry — retrying
    // an unauthorised call in a loop turns one expired token into a self-inflicted outage.
    tokenSource.clear();
    if (onUnauthorized) onUnauthorized();
    throw new Unauthorized("401 — token cleared, sign in again");
  }
  if (!res.ok) {
    // U-8: verbatim. "Something went wrong" is the sentence that costs an operator twenty minutes.
    const text = await res.text().catch(() => "");
    throw new Error(`${ep.method} ${url} -> ${res.status}\n${text.slice(0, 2000)}`);
  }
  const ct = res.headers.get("Content-Type") || "";
  return ct.includes("json") ? res.json() : res.text();
}
