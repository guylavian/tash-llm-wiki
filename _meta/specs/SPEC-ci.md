# SPEC-ci — the merge gate contract

Status: adopted 2026-08-09 · Phase 0 · branch `factory`

This is the normative definition of what CI enforces on this repo. Every clause has an
ID (`CI-n`); `_meta/tests/ci_probe.py` asserts each one, and commits that change gate
behaviour cite the clause they change. A clause with no probe assertion is not part of
the gate — it is an aspiration, and this file does not hold aspirations.

The gate exists because this repo's failure mode is **silent**. A stale golden, a
fabricated citation, a content edit smuggled into a code commit: none of them crash,
none of them look wrong in a diff, and all of them are cheap to catch mechanically and
expensive to catch by reading. Everything below is a mechanism for one of those.

---

## 1. Layers

**CI-1.** The gate has exactly three layers, distinguished by *what they need*, not by
what they check:

| Layer | Runs on | Needs | Budget |
|---|---|---|---|
| **L0** | every push / PR | nothing but the repo and a stdlib Python | < 5 min |
| **L1** | pre-merge + nightly | model credentials | unbounded |
| **L2** | with L1 | L1's report + `_meta/eval/BASELINE.md` | seconds |

**CI-2 (L0 determinism).** L0 opens no socket, invokes no model, installs nothing, and
reads no clock-dependent state. Two runs of L0 on the same commit return the same
verdict. Any check that cannot meet this belongs in L1.

**CI-3 (runners are dumb).** All check logic lives in `_meta/wikikb/ci/` as stdlib-only
functions with a CLI entrypoint (`python3 -m wikikb.ci <check>`). `.woodpecker.yml`
(canonical, our stack) and `.github/workflows/ci.yml` (so GitHub branch protection has
statuses to require) are thin wrappers that call those entrypoints and nothing else.
Logic expressed in YAML cannot be probed, so it is forbidden — the probe is the reason,
not the style.

**CI-4 (exit codes).** Every `wikikb.ci` entrypoint exits `0` = pass, `1` = the checked
condition failed, `2` = the check could not run (bad arguments, missing input). A
failure and an inability to check are never the same exit code, because "green" must
never be reachable by breaking the checker.

---

## 2. L0 — the every-PR gate

**CI-5 (build idempotence).** CI runs `python3 -m wikikb build` in the checkout and then
asserts `git status --porcelain` is empty. The generated artifacts (routing indexes,
crosslink `## Sources` blocks, tags, reference indexes) are committed, so a PR that
changes pages without re-running `build` leaves the vault describing itself
incorrectly. There is no `build --check`; this is the equivalent, and `build` is
verified idempotent on a clean tree. `lint` and the full selftest follow.

**CI-6 (golden integrity).** The goldens are `_meta/eval/*.out` (recorded run output)
plus the `*.jsonl` case banks. There is no `goldens/` directory. Every `kb:` citation
token appearing in any of them must resolve to a live reference note via
`crosslink.resolve_any(token, domain, idx, refs)` — the same resolver the build uses,
imported read-only. One unresolved citation fails the check. This is the cheap, no-model
half of "does the recorded answer still stand": a citation that no longer resolves is a
fabricated citation the moment anyone serves it.

**CI-7 (separation, per-commit).** A **single commit** whose changed paths include both
`vault/` and `_meta/` fails. Content and code are separate tiers with separate review
paths (see `CODEOWNERS`), and a mixed commit cannot be reverted along either axis. The
test is per-commit, not per-PR: a long-lived branch legitimately carries commits of both
kinds. The check is a pure function over one commit's path list — it takes no git object
and is probed with literal lists.

**CI-8 (commit grammar).** Every commit subject in `base..head` matches:

```
^(spec|test|feat|fix|refactor|chore|docs|eval|content)\([a-z-]+\): .+
```

Merge commits are exempt (they are generated). The vocabulary is closed: a new type is a
change to this clause, not a judgement call at commit time.

**CI-9 (eval sign-off).** A commit of type `eval` whose diff touches `_meta/eval/*.out`
**or `_meta/eval/*.jsonl`** must carry a `Signed-off-by:` line in its body. Re-recording a
golden ratifies a behaviour change as intended. Editing a case bank is if anything graver:
CLAUDE.md's validation-independence rule requires acceptance banks to be blind and frozen
— "committed to git BEFORE the first run, and never edited after seeing results" — and an
unsigned bank edit is exactly how a bank gets tuned against the failures it just reported.
Neither judgement can be verified mechanically, so both take a name. Pure function over
(subject, body, paths).

**CI-10 (artifacts).** The check operates on the diff's **changed paths**, never on
ignore rules — `.gitignore` already carries a `!_meta/eval/*.out` exception, and a file
that is already tracked stays tracked no matter what the ignore file says. A PR fails if
it introduces any of: `*.out` outside `_meta/eval/`, `*.err`, `*.log`, a built
embeddings store, a tkg store, a graph json, or `serve.out`/`serve.err` anywhere. These
are per-run process output; one of them reached `main` already, carrying an
absolute path from a developer's machine.

---

## 3. L1 — the model layer

**CI-11 (credentials are explicit).** L1 runs the full 300-trap eval. Credentials come
from runner secrets (`WIKI_LLM_API_KEY`, `WIKI_LLM_API_BASE`, `WIKI_LLM_MODEL`). When
they are absent, L1 prints `SKIPPED: no credentials` and exits **2** — never 0. A gate
that reports green because it could not run is worse than no gate, and this is the exact
shape that mistake takes.

---

## 4. L2 — the baseline ratchet

**CI-12 (baseline format).** `_meta/eval/BASELINE.md` records: `score`, `date`,
`model`, and `goldens` (the commit hash of the last signed-off `eval` commit touching
`_meta/eval/*.out`). It is parsed, not read by eye.

**CI-13 (the ratchet).** An L1 report scoring below the recorded baseline fails, unless
the same PR contains an `eval(...)` commit carrying `Signed-off-by:` — the same
ratification act as CI-9. The comparator is a pure function: `(baseline text, report
text) -> verdict`. Scoring at or above baseline always passes.

**CI-14 (UNSET).** A baseline of `UNSET` means no score has been recorded yet: any score
sets it, none fails. This is the honest bootstrap state, and it is distinguishable from
a score of zero.

---

## 5. Hooks

**CI-15 (hooks are convenience; CI is enforcement).** `_meta/hooks/commit-msg` and
`_meta/hooks/pre-commit` call the same `wikikb.ci` entrypoints as the runners (grammar,
artifacts), installed with `make hooks` (`git config core.hooksPath _meta/hooks`). They
exist to move a five-second failure off the CI queue and onto the developer's terminal.
They are **not** part of the gate: hooks are per-clone, opt-in, and bypassable with
`--no-verify`. No clause may be enforced by a hook alone.

---

## 6. Quarantine

**CI-16 (the one quarantined flake).** Per `OPERATOR-EXCEPTIONS.md` (P3), the selftest's
MCP-over-HTTP case is known-flaky: observed 1 failure in 3 full runs, presenting as
`RemoteDisconnected` *after* all five auth assertions pass, i.e. downstream of the
security-relevant part of the case. The L0 runner therefore reruns the **whole suite
once** when a run's *only* failure matches that signature, and reports the occurrence in
its output either way. `selftest.py` is not modified.

Three constraints on this, because a quarantine is a hole in the gate:
- It applies to **one** signature. A second failure in the same run, or a different
  signature, fails immediately with no rerun.
- A rerun that fails again fails the gate.
- The occurrence is always reported, so the flake rate stays visible instead of being
  silently absorbed. The upstream fix (a `--only` flag on `selftest.py`, so the case can
  be characterised standalone without 4-minute full-suite runs) is on the operator
  checklist; when it lands, this clause is deleted, not widened.

---

## 7. Ownership

**CI-17.** `CODEOWNERS` routes `vault/taxonomy.md` and `_meta/specs/` to @guylavian,
`_meta/` to @guylavian and gorlik, with per-domain `vault/reference/<domain>/` stanzas
present but commented out until team onboarding. Taxonomy is the file every page's
`domain:` is validated against and the file whose careless edit produced this phase's
first blocker; it is owned deliberately.
