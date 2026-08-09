#!/usr/bin/env python3
"""wikikb.growth CLI — file, mine, interrogate.

    python3 -m wikikb.growth nightly  --repo . --domain sccm [--stub] [--max-pages 30]
    python3 -m wikikb.growth mine     --repo . --domain sccm --questions file.txt
    python3 -m wikikb.growth backlog  --repo . --misses miss.jsonl
    python3 -m wikikb.growth banks

Exit codes match SPEC-ci CI-4: 0 pass, 1 the checked condition failed, 2 could not run.

`--stub` runs the whole pipeline against the stub backend, which is the only mode available
until the SCP exception lands (SPEC-llm L-14). It proves the plumbing, not the content: a stub
answer is empty text with plausible frontmatter, and roughly a third are deliberately ungrounded
so the reject path is exercised rather than assumed.
"""
import argparse
import os
import sys

from wikikb import growth, llm

OK, FAILED, CANNOT_RUN = 0, 1, 2


def _engine(a, stub):
    backend = llm.StubBackend() if stub else llm.client()
    budget = llm.Budget({"synth": a.token_budget, "ingest": a.token_budget,
                         "judge": a.token_budget})
    return growth.Engine(a.repo, branch=a.branch, backend=backend, budget=budget,
                         max_pages=a.max_pages)


def _read_questions(path):
    with open(path, encoding="utf-8") as fh:
        return [ln.strip() for ln in fh if ln.strip() and not ln.startswith("#")]


def cmd_nightly(a):
    domain = a.domain or growth.domain_for_night(a.night)
    questions = _read_questions(a.questions) if a.questions else []
    if not questions and a.misses:
        questions = [r["query"] for r in growth.read_misses(a.misses)
                     if not a.domain or r.get("domain") == domain]
    if not questions:
        print("no candidate questions (pass --questions or --misses). "
              "Nothing generated — an empty night is a no-op, not a failure.")
        return OK
    eng = _engine(a, a.stub)
    res = eng.nightly(domain=domain, questions=questions, stub=a.stub)
    print("growth nightly [%s]%s" % (domain, "  (STUB — plumbing only)" if a.stub else ""))
    print("  filed:    %d" % res.filed)
    print("  skipped:  %d (already answered)" % res.skipped)
    print("  rejected: %d (gate refused — nothing written)" % res.rejected)
    print("  stopped:  %s" % res.stop_reason)
    print("  branch:   %s   <- review and merge; never served directly (G-3)" % a.branch)
    return OK


def cmd_mine(a):
    if not a.questions or not os.path.isfile(a.questions):
        print("--questions <file> is required and must exist", file=sys.stderr)
        return CANNOT_RUN
    eng = _engine(a, a.stub)
    res = eng.mine(_read_questions(a.questions), domain=a.domain)
    print("growth mine [%s]: filed %d, skipped %d (duplicates, zero spend), rejected %d"
          % (a.domain, res.filed, res.skipped, res.rejected))
    return OK


def cmd_backlog(a):
    if not a.misses:
        print("--misses <file> is required", file=sys.stderr)
        return CANNOT_RUN
    rows = growth.read_misses(a.misses)
    if not rows:
        print("no usable rows in %s" % a.misses)
        return OK
    by_domain = {}
    for r in rows:
        by_domain.setdefault(r.get("domain", "unfiled"), []).append(r)
    print("miss backlog — %d row(s)" % len(rows))
    for dom in sorted(by_domain, key=lambda d: -len(by_domain[d])):
        print("  %-18s %d" % (dom, len(by_domain[dom])))
        for r in by_domain[dom][:3]:
            print("      %s  [%s]" % (r["query"][:70], r.get("outcome", "?")))
    return OK


def cmd_banks(_a):
    print("per-domain eval banks (SPEC-growth G-9) — seeding is team work")
    unseeded = 0
    for dom in growth.DOMAIN_ORDER:
        s = growth.bank_status(dom)
        unseeded += 0 if s["seeded"] else 1
        print("  %-18s %s" % (dom, "%d case(s)" % s["cases"] if s["seeded"] else "UNSEEDED"))
    print("\n%d of %d unseeded. An unseeded bank reports UNSEEDED, never an empty pass — a green"
          % (unseeded, len(growth.DOMAIN_ORDER)))
    print("number over zero cases is worse than no number.")
    return OK


def main(argv=None):
    ap = argparse.ArgumentParser(prog="python3 -m wikikb.growth", description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("verb", nargs="?", choices=["nightly", "mine", "backlog", "banks"])
    ap.add_argument("--repo", default=".")
    ap.add_argument("--branch", default=growth.INBOX_BRANCH)
    ap.add_argument("--domain", default=None)
    ap.add_argument("--questions", default=None)
    ap.add_argument("--misses", default=None)
    ap.add_argument("--night", type=int, default=0, help="rotation index (G-7)")
    ap.add_argument("--max-pages", type=int, default=growth.MAX_PAGES_PER_NIGHT)
    ap.add_argument("--token-budget", type=int, default=200_000)
    ap.add_argument("--stub", action="store_true",
                    help="run against the stub backend (the only mode until the SCP clears)")
    a = ap.parse_args(argv)

    if not a.verb:
        ap.print_help()
        return CANNOT_RUN
    if a.verb in ("nightly", "mine") and not os.path.isdir(os.path.join(a.repo, ".git")):
        print("not a git repository: %s" % a.repo, file=sys.stderr)
        return CANNOT_RUN
    try:
        return {"nightly": cmd_nightly, "mine": cmd_mine,
                "backlog": cmd_backlog, "banks": cmd_banks}[a.verb](a)
    except (llm.AirgappedError, llm.CredentialsError) as e:
        print("cannot run: %s" % e, file=sys.stderr)
        return CANNOT_RUN


if __name__ == "__main__":
    sys.exit(main())
