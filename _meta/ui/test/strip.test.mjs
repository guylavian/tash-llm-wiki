// The strip board's state machine (SPEC-ui U-7), tested against a REAL /jobs payload.
//
// The fixture is not synthetic: it is an actual response captured from a running server, and it
// is here because the first version of toStrip passed every shape I invented and then mapped the
// real one wrong — blaming RAW for a failure at pdf_to_corpus. A PDF job has no step that maps to
// RAW (the upload happened before the job existed), which is exactly the case an assumed shape
// does not contain.
import { test } from "node:test";
import assert from "node:assert/strict";
import { readFileSync, writeFileSync } from "node:fs";
import { fileURLToPath } from "node:url";
import { dirname, join } from "node:path";

const here = dirname(fileURLToPath(import.meta.url));

// toStrip lives in the JSX module; extract it so this runs under plain node with no build step.
const src = readFileSync(join(here, "..", "src", "wikikb-console.jsx"), "utf8");
const slice = src.slice(src.indexOf("const STAGES"), src.indexOf("export default function"))
  .replace("export function toStrip", "function toStrip") + "\nexport { toStrip, STAGES };";
const tmp = join(here, ".toStrip.generated.mjs");
writeFileSync(tmp, slice);
const { toStrip, STAGES } = await import(tmp);

const bays = (s) => STAGES.map((b, i) =>
  i === s.failedBay ? "FAIL" : i < s.stage ? "done" : i === s.stage && s.status !== "failed" ? "run" : "wait");

test("real payload: a PDF job failing at pdf_to_corpus blames CORPUS, not RAW", () => {
  const job = JSON.parse(readFileSync(join(here, "fixtures", "jobs-pdf-fail.json"), "utf8")).jobs[0];
  const s = toStrip(job);
  assert.deepEqual(bays(s), ["done", "FAIL", "wait", "wait"]);
  assert.equal(s.status, "failed");
});

test("real payload: the log tail is the runner's own text, verbatim", () => {
  const job = JSON.parse(readFileSync(join(here, "fixtures", "jobs-pdf-fail.json"), "utf8")).jobs[0];
  assert.match(toStrip(job).log[0], /--src not found/);
});

test("a completed job reaches MERGED across every bay", () => {
  const s = toStrip({
    id: "x", kind: "ingest", state: "done",
    steps: ["pdf_to_corpus", "corpus_to_vault", "build"],
    results: [{ step: "pdf_to_corpus", exit: 0, log: ["ok"] },
              { step: "corpus_to_vault", exit: 0, log: ["ok"] },
              { step: "build", exit: 0, log: ["lint: clean"] }],
  });
  assert.deepEqual(bays(s), ["done", "done", "done", "done"]);
  assert.equal(s.status, "done");
});

test("a scrape failing at its own RAW step DOES blame RAW", () => {
  const s = toStrip({
    id: "y", kind: "scrape", state: "failed",
    steps: ["scrape", "web_to_corpus", "corpus_to_vault", "build"],
    results: [{ step: "scrape", exit: 1, log: ["not-indexed"] }],
  });
  assert.deepEqual(bays(s), ["FAIL", "wait", "wait", "wait"]);
});

test("a running job shows RUNNING, never a guessed completion", () => {
  const s = toStrip({
    id: "z", kind: "ingest", state: "running",
    steps: ["pdf_to_corpus", "corpus_to_vault", "build"], results: [],
  });
  assert.equal(s.status, "running");
  assert.equal(s.failedBay, -1);
  assert.ok(s.stage < STAGES.length, "an unfinished job must not paint every bay done");
});
