// The Domains bay (SPEC-ui U-5a/U-5b), driven in a real DOM.
//
// Domain declaration is the ONE config surface the console owns, and it earns that only because
// the API enforces every rule itself. So what is tested here is not validation — it is that the
// UI faithfully relays what the API says, especially when the API refuses.
import { test, before, after } from "node:test";
import assert from "node:assert/strict";
import { execFileSync } from "node:child_process";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";
import { rmSync } from "node:fs";

const here = dirname(fileURLToPath(import.meta.url));
const ui = join(here, "..");
const bundle = join(here, ".console.generated.mjs");

let React, act, createRoot, dom, calls, mod;
const roots = [];

before(async () => {
  execFileSync("npx", ["esbuild", "src/wikikb-console.jsx", "--bundle", "--format=esm",
    `--outfile=${bundle}`, "--loader:.jsx=jsx", "--jsx=automatic",
    "--external:react", "--external:react/jsx-runtime", "--external:react-dom"],
    { cwd: ui, stdio: "pipe" });
  const { JSDOM } = await import("jsdom");
  dom = new JSDOM('<!doctype html><html><body><div id=root></div></body></html>',
                  { url: "http://127.0.0.1:8173" });
  for (const k of ["window", "document", "navigator", "HTMLElement", "HTMLInputElement",
                   "Event", "MouseEvent", "sessionStorage"])
    global[k] = k === "window" ? dom.window : dom.window[k];
  calls = [];
  global.fetch = async (url, opts = {}) => {
    calls.push(`${opts.method || "GET"} ${url}`);
    const u = String(url);
    if ((opts.method) === "DELETE") {
      return { ok: false, status: 409, headers: { get: () => "application/json" },
               text: async () => "keycloak is still in use: 214 page(s) declare it." };
    }
    const body = u.includes("/domains")
      ? { domains: [{ domain: "keycloak", shape: "corpus-backed",
                      "tiers-covered": ["conceptual", "support-kb"], areas: ["authn", "ha"] }],
          areas: ["authn", "ha", "troubleshooting"] }
      : u.includes("/health") ? { status: "ok", mode: "online", domains: ["keycloak"], pages: 486 }
      : { jobs: [] };
    return { ok: true, status: 200, headers: { get: () => "application/json" },
             json: async () => body, text: async () => "" };
  };
  React = await import("react");
  act = React.act;
  ({ createRoot } = await import("react-dom/client"));
  global.IS_REACT_ACT_ENVIRONMENT = true;
  mod = await import(bundle);
});

async function open() {
  // A FRESH container per test. Mounting a second root onto the same node leaves the previous
  // render in the tree, so querySelector then finds stale elements and every assertion after the
  // first test reads the wrong screen — which is exactly how this failed the first time.
  document.body.innerHTML = "";
  // Clear the stored token too. It persists across tests — which is the app working as intended
  // (U-3: sessionStorage for the tab) — and made every test after the first skip the sign-in
  // screen, so #tok was absent and the failure surfaced as an unrelated setter error.
  sessionStorage.clear();
  const host = document.createElement("div");
  document.body.appendChild(host);
  const root = createRoot(host);
  roots.push(root);
  await act(async () => { root.render(React.createElement(mod.default)); });
  const setter = Object.getOwnPropertyDescriptor(dom.window.HTMLInputElement.prototype, "value").set;
  const type = async (sel, v) => {
    const el = document.querySelector(sel);
    await act(async () => { setter.call(el, v); el.dispatchEvent(new dom.window.Event("input", { bubbles: true })); });
  };
  const click = async (pred) => {
    const b = [...document.querySelectorAll("button")].find(pred);
    assert.ok(b, "button not found");
    await act(async () => { b.dispatchEvent(new dom.window.MouseEvent("click", { bubbles: true })); });
    return b;
  };
  await type("#tok", "t");
  await click((b) => b.textContent.includes("Sign in"));
  await click((b) => b.textContent.includes("DOMAINS"));
  return { type, click };
}

// The console polls GET /jobs on a timer, so an un-unmounted root keeps a handle open and the
// test FILE is reported as failing even when every assertion passed. Unmounting runs the effect
// cleanup that clears it.
after(async () => {
  for (const r of roots) await act(async () => r.unmount());
  rmSync(bundle, { force: true });
});

test("the bay lists declared domains with the fields the gate actually reads", async () => {
  await open();
  const text = document.body.textContent;
  assert.match(text, /Declared domains/);
  assert.match(text, /keycloak/);
  assert.match(text, /conceptual, support-kb/, "tiers-covered drives the gate's H1 arm");
  assert.match(text, /corpus-backed/);
});

test("only EXISTING areas are offered — a new one needs a described entry in the union", async () => {
  const { click } = await open();
  const areas = [...document.querySelectorAll("button")]
    .filter((b) => ["authn", "ha", "troubleshooting"].includes(b.textContent));
  assert.equal(areas.length, 3);
  await click((b) => b.textContent === "authn");
});

test("declare is disabled until a name AND at least one area are chosen", async () => {
  const { type, click } = await open();
  const btn = () => [...document.querySelectorAll("button")].find((b) => b.textContent.includes("Declare domain"));
  assert.equal(btn().disabled, true);
  await type("#domName", "vmware-vsphere");
  assert.equal(btn().disabled, true, "a name alone is not enough — areas are the router's profile");
  await click((b) => b.textContent === "authn");
  assert.equal(btn().disabled, false);
});

test("a 409 refusal is surfaced verbatim, and force is a separate labelled act (U-5b)", async () => {
  const { click } = await open();
  await click((b) => b.textContent === "REMOVE");
  assert.match(document.body.textContent, /still in use: 214 page\(s\)/,
    "the API's own refusal text, not a paraphrase");
  const force = [...document.querySelectorAll("button")].find((b) => b.textContent.includes("force"));
  assert.ok(force, "force must be offered explicitly, never applied automatically");
  assert.match(force.textContent, /KEEPS every page/,
    "the button says what force leaves behind — removal drops the declaration, never the knowledge");
});

test("declaring issues a POST rather than editing taxonomy client-side", async () => {
  const { type, click } = await open();
  calls.length = 0;
  await type("#domName", "vmware-vsphere");
  await click((b) => b.textContent === "authn");
  await click((b) => b.textContent.includes("Declare domain"));
  assert.ok(calls.some((c) => c.startsWith("POST") && c.includes("/domains")));
});
