// Emit api-manifest.json from the client's ENDPOINTS list. The output is what
// ui_contract_probe.py checks against openapi.py (SPEC-ui U-9), so the manifest is GENERATED —
// a hand-maintained list would drift from the calls it claims to describe, which is the exact
// failure the alarm exists to catch.
import { writeFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";
import { ENDPOINTS } from "../src/client.js";

const here = dirname(fileURLToPath(import.meta.url));
const out = join(here, "..", "api-manifest.json");
writeFileSync(out, JSON.stringify({ endpoints: ENDPOINTS }, null, 2) + "\n");
console.log(`wrote api-manifest.json (${ENDPOINTS.length} endpoints)`);
