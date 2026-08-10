# SPEC-growth — the machinery that makes the wiki accrete

Status: adopted 2026-08-09 · Phase 4 · branch `factory` · **stub-verified** (no live model)
Clause IDs are `G-n`; `_meta/tests/growth_probe.py` asserts each one.

The wiki compounds when answering a question leaves a durable page behind. Doing that by hand
scales with human attention; doing it automatically scales with tokens — and that is exactly why
every clause here is about **what must not be written**. A growth engine with no brakes fills the
vault with confident, ungrounded pages faster than anyone can read them, and the wiki's whole
value is that its pages can be trusted.

This phase consumes `wikikb.llm`'s interface (SPEC-llm) and extends nothing in it.

---

## 1. Filing

**G-1 (the pipeline).** `ask → gate → lint → file`. Nothing skips a step, and the order is not
negotiable: gating an unlinted page judges provenance counts nobody has validated.

**G-2 (a gate-FAIL is never written anywhere).** Not to the vault, not to a draft directory, not
to a "review later" pile. The Confidence gate firing means the answer rests on synthesis the
system cannot ground — and a rejected page parked on disk is a page someone eventually reads
without its banner. The gate used is `quality.lint.gate_banner`, imported read-only: one
implementation of the rule, shared with lint and the CI probes, so growth cannot drift into a
laxer interpretation of its own output.

**G-3 (generated pages land on the inbox branch, never the content branch).** Default
`growth-inbox`. Machine-authored pages are *proposals*; a human merge is what makes them
knowledge. Pushing straight to the branch the service serves would mean the wiki starts
answering from pages nobody reviewed — indistinguishable, at read time, from pages people did.

> **NOT RECORDED.** `OPERATOR-EXCEPTIONS.md` carries no growth-branch line. This phase runs on
> the documented default `growth-inbox` per the orchestration goal's §1 override, and flags it.

**G-4 (one page per commit, grammar-valid).** Each filed page is its own `content(<domain>):`
commit through `ops.gitsync`, so the Phase-0 gate (CI-7/CI-8) applies to machine commits exactly
as to human ones, and a bad page can be reverted without taking good ones with it.

---

## 2. Mining

**G-5 (dedupe before spending).** `growth mine --domain X --questions file.txt` runs the same
filing pipeline over a list. Every candidate is checked against existing `questions/` slugs
**before** a token is spent — the check is free and the answer is not.

---

## 3. Interrogation

**G-6 (nightly, one domain, hard budget).** Reads raw clusters, generates candidate questions,
answers them through the gate, files the passes. Stops at **30 pages or the tier's token cap,
whichever comes first**. Two independent brakes because they fail differently: a token cap alone
permits 400 thin pages, and a page cap alone permits 30 enormous ones.

**G-7 (thin domains first).** Order: `sccm, windows-server, sharepoint, exchange,
active-directory, powershell, cisco-ios-xe, openshift, keycloak`. Growth is worth most where
coverage is thinnest; the domains with 4,000 notes do not need a robot writing more.

---

## 4. The miss log

**G-8 (consumer now, hook later).** Real questions users asked and the wiki answered badly are
the best growth input available. Emitting them needs a change inside `serve/`, which this phase
may not make — so the **consumer and the schema ship now**, and `growth backlog` accepts a
manual file of the same shape. The upstream hook then lands without a consumer change.

Schema (one JSON object per line):

```json
{"ts": "2026-08-09T04:00:00Z", "query": "...", "domain": "sccm",
 "outcome": "no-answer|low-confidence|banner", "route_confidence": 0.0}
```

---

## 5. Evaluation slices

**G-9 (structure now, content later).** Per-domain eval banks get their directory layout and a
runner flag (`--domain X`). **Seeding them is operator and team work** — a bank authored by the
system it grades is not a bank, it is a mirror (CLAUDE.md's validation-independence rule).

---

## 6. Idempotence

**G-10 (a re-run costs nothing and duplicates nothing).** Re-running a night must not create a
second page for the same question, and must not re-spend on an already-filed one. Dedupe is on
both the slug *and* a hash of the normalised question — slugs collide after truncation, and
paraphrases produce different slugs for the same question.

---

## 7. Scheduling

**G-11 (rendered, suspended).** The nightly CronJob ships `suspend: true` until a live model
exists. A schedule that runs against a stub backend produces empty pages on a timer, and the
first person to notice would be whoever reads them.
