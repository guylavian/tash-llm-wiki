// Rendering API content safely (SPEC-ui U-6).
//
// This is not a hypothetical hardening exercise. The vault ingests SCRAPED WEB PAGES: a
// harvested note is attacker-influenced content that a reviewer may never have read, and it
// reaches this renderer with the same shape as a hand-written page. So the rule is absolute —
// API content becomes TEXT NODES, and the only structure we add is the one we parsed ourselves.
//
// There is no innerHTML in this file, and none anywhere else that touches API content. A
// renderer that is "usually safe" is a renderer someone will extend.

const WIKILINK = /\[\[([^\]|\n]+)(?:\|([^\]\n]*))?\]\]/g;

/**
 * Parse page/answer text into a flat token list. Pure: no DOM, so it is testable in node and
 * cannot accidentally construct markup.
 *
 * Tokens: {type:"text", value} | {type:"link", slug, label}
 */
export function parse(text) {
  const out = [];
  let last = 0;
  const src = String(text == null ? "" : text);
  for (const m of src.matchAll(WIKILINK)) {
    if (m.index > last) out.push({ type: "text", value: src.slice(last, m.index) });
    const rawSlug = (m[1] || "").trim();
    const label = (m[2] === undefined ? rawSlug : m[2]).trim();
    const slug = safeSlug(rawSlug);
    // An unusable slug degrades to TEXT rather than to a link with a sanitised-looking target.
    // A link that goes somewhere unexpected is worse than a link that isn't one.
    out.push(slug ? { type: "link", slug, label: label || slug }
                  : { type: "text", value: m[0] });
    last = m.index + m[0].length;
  }
  if (last < src.length) out.push({ type: "text", value: src.slice(last) });
  return out;
}

/**
 * A slug is kebab-case per CLAUDE.md. Anything else is not "sanitised" — it is REJECTED.
 * Stripping bad characters would turn `javascript:alert(1)` into a plausible-looking slug and
 * silently invent a destination.
 */
export function safeSlug(s) {
  return /^[a-z0-9][a-z0-9-]*$/.test(s || "") ? s : null;
}

/**
 * Build DOM from tokens. Text becomes text nodes; links become anchors whose href is built from
 * a validated slug, never from page content.
 */
export function renderInto(el, text, { onNavigate } = {}) {
  while (el.firstChild) el.removeChild(el.firstChild);
  for (const tok of parse(text)) {
    if (tok.type === "text") {
      el.appendChild(document.createTextNode(tok.value));
      continue;
    }
    const a = document.createElement("a");
    a.appendChild(document.createTextNode(tok.label));   // label is TEXT, always
    a.setAttribute("href", `#/page/${encodeURIComponent(tok.slug)}`);
    a.dataset.slug = tok.slug;
    if (onNavigate) {
      a.addEventListener("click", (e) => { e.preventDefault(); onNavigate(tok.slug); });
    }
    el.appendChild(a);
  }
  return el;
}
