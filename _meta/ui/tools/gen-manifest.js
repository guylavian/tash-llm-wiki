// Emit api-manifest.json from the client's ENDPOINTS list. Run by the build; the output is what
// ui_contract_probe.py checks against openapi.py (SPEC-ui U-9).
import { writeFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";
import { ENDPOINTS } from "../src/client.js";

const here = dirname(fileURLToPath(import.meta.url));
const out = join(here, "..", "api-manifest.json");
writeFileSync(out, JSON.stringify({ endpoints: ENDPOINTS }, null, 2) + "\n");
console.log(`wrote ${out} (${ENDPOINTS.length} endpoints)`);
