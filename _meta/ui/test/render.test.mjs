// Hostile-input tests for the renderer (SPEC-ui U-6 / sabotage U-S2). Plain node:test — no npm
// install, so this runs anywhere the repo does, including the sealed network.
import { test } from "node:test";
import assert from "node:assert/strict";
import { parse, safeSlug } from "../src/render.js";

test("plain text passes through as text", () => {
  assert.deepEqual(parse("hello world"), [{ type: "text", value: "hello world" }]);
});

test("a wikilink becomes a link token", () => {
  assert.deepEqual(parse("see [[ldap-federation]] now"), [
    { type: "text", value: "see " },
    { type: "link", slug: "ldap-federation", label: "ldap-federation" },
    { type: "text", value: " now" },
  ]);
});

test("a piped label is used as the label, not as the target", () => {
  const [tok] = parse("[[ldap-federation|LDAP]]");
  assert.equal(tok.slug, "ldap-federation");
  assert.equal(tok.label, "LDAP");
});

test("script tags are TEXT, never markup", () => {
  const toks = parse('<script>alert(1)</script>');
  assert.equal(toks.length, 1);
  assert.equal(toks[0].type, "text");
  assert.match(toks[0].value, /<script>/);          // preserved verbatim, as visible text
});

test("a javascript: target is rejected, not sanitised into a link", () => {
  const toks = parse("[[javascript:alert(1)]]");
  assert.equal(toks[0].type, "text", "must degrade to text rather than invent a destination");
});

test("an onclick payload in the label cannot become an attribute", () => {
  const [tok] = parse("[[real-slug|onclick=alert(1)]]");
  assert.equal(tok.type, "link");
  assert.equal(tok.slug, "real-slug");
  assert.equal(tok.label, "onclick=alert(1)");      // a LABEL, i.e. text content
});

test("path traversal in a slug is rejected", () => {
  assert.equal(safeSlug("../../etc/passwd"), null);
  assert.equal(safeSlug("Ldap-Federation"), null);  // uppercase is not a legal slug
  assert.equal(safeSlug("ldap-federation"), "ldap-federation");
});

test("no code path in the renderer uses innerHTML", async () => {
  const raw = await (await import("node:fs/promises")).readFile(
    new URL("../src/render.js", import.meta.url), "utf8");
  // Strip comments first. Without this the assertion reads PROSE as code and fails on the very
  // comment explaining that innerHTML is not used — a check that grades documentation instead of
  // behaviour, which is both wrong and the kind of thing people disable rather than fix.
  const code = raw.replace(/\/\*[\s\S]*?\*\//g, "").replace(/^\s*\/\/.*$/gm, "");
  assert.equal(/innerHTML|outerHTML|dangerouslySetInnerHTML/.test(code), false);
});
