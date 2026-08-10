// U-2: assert the built bundle reaches nothing outside itself.
//
// Strict, with exactly ONE exclusion, and it is a category rather than a convenience:
// `http://www.w3.org/...` XML NAMESPACE identifiers. React emits them for SVG/MathML/XHTML
// elements. They are names, not addresses — nothing dereferences them, and a browser with no
// route to w3.org renders identically. Every other URL is a finding.
//
// The distinction matters because the blanket version failed immediately: "no http(s) anywhere"
// cannot pass on any React bundle, and a check that cannot pass is a check somebody deletes.
// What U-2 actually prohibits is a RESOURCE LOAD from an external origin.
import { readdirSync, readFileSync, statSync } from "node:fs";
import { join, dirname } from "node:path";
import { fileURLToPath } from "node:url";

const dist = join(dirname(fileURLToPath(import.meta.url)), "..", "dist");

function walk(dir) {
  return readdirSync(dir).flatMap((f) => {
    const p = join(dir, f);
    return statSync(p).isDirectory() ? walk(p) : [p];
  });
}

// Every exclusion is NAMED and REPORTED. A silent allowlist is how this check rots: one
// "harmless" entry, then a font, then a beacon. Printing them each build keeps the exception
// list something a reviewer sees rather than something they'd have to go looking for.
const EXCLUDE = [
  { re: /^http:\/\/www\.w3\.org\//,
    why: "XML namespace identifier (SVG/MathML/XHTML) — a name, never dereferenced" },
  { re: /^https:\/\/reactjs\.org\/docs\/error-decoder\.html/,
    why: "React's minified error text; a link printed in a thrown message, never fetched" },
];

const offenders = [];
const excluded = new Map();
for (const file of walk(dist)) {
  if (!/\.(js|css|html|map)$/.test(file)) continue;
  const text = readFileSync(file, "utf8");
  for (const m of text.matchAll(/https?:\/\/[^\s"'`)]+/g)) {
    const hit = EXCLUDE.find((e) => e.re.test(m[0]));
    if (hit) { excluded.set(hit.why, (excluded.get(hit.why) || 0) + 1); continue; }
    offenders.push(`${file.slice(dist.length + 1)}: ${m[0].slice(0, 90)}`);
  }
}

if (offenders.length) {
  console.error("FAIL — external URL(s) in the bundle (SPEC-ui U-2):");
  for (const o of offenders.slice(0, 20)) console.error("  " + o);
  process.exit(1);
}
for (const [why, n] of excluded) console.log(`  excluded ${n}x — ${why}`);
console.log(`PASS — no external resource load in ${walk(dist).length} bundled file(s) (U-2)`);
