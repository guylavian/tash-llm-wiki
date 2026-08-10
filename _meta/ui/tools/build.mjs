// Build the bundle and stamp it, so "is this the current build?" is answerable from the screen.
//
// The index.html gets a cache-busting query on the module URL. Without it a browser can hold a
// stale console.js across a hard reload, and "the UI doesn't work" becomes indistinguishable
// from "the UI you are looking at is three fixes old" — which cost a full debugging round.
import { execFileSync } from "node:child_process";
import { readFileSync, writeFileSync, mkdirSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const ui = join(here, "..");
const stamp = new Date().toISOString().replace(/[-:]/g, "").slice(0, 15);

mkdirSync(join(ui, "dist", "assets"), { recursive: true });
execFileSync("npx", ["esbuild", "src/main.jsx", "--bundle", "--format=esm", "--minify",
  "--outfile=dist/assets/console.js", "--loader:.jsx=jsx", "--jsx=automatic",
  `--define:__BUILD__="${stamp}"`], { cwd: ui, stdio: "inherit" });

const html = readFileSync(join(ui, "index.html"), "utf8")
  .replace('src="/assets/console.js"', `src="/assets/console.js?b=${stamp}"`);
writeFileSync(join(ui, "dist", "index.html"), html);
console.log(`stamped build ${stamp}`);
