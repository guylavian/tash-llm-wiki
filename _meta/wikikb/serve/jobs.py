#!/usr/bin/env python3
"""jobs.py — the background job runner behind the ingest write surface. stdlib only, no network.

WHY THIS EXISTS: an upload has to TRIGGER the conversion chain (pdf → corpus → immutable reference
notes → crosslinked Markdown), and that chain is minutes of work, not milliseconds. Running it
inside the request handler would blow past `Handler.timeout = 30` and hold a worker thread for the
duration — the client would see a dead connection while the ingest was still running and writing to
the vault. So the PUT stores the file, hands the chain to this runner, and returns a job id the
caller polls at `GET /jobs/<id>`.

DESIGN — the three properties that matter:

  1. ONE WORKER, SERIALIZED. A single daemon thread drains the queue. `wikikb build` regenerates
     the indexes, the crosslink graph and the tkg store from the whole vault; two of them running
     concurrently would interleave writes to the same generated files. Serializing is not a
     performance compromise here, it is the correctness requirement.
  2. NOTHING STARTS AT IMPORT. The thread spawns on the first `submit()`, mirroring serve.py's "no
     socket opens at import time" rule — importing this module from a probe or from `mcp.py` must
     not fork a worker.
  3. BOUNDED EVERYTHING. Queue depth, retained job records, and captured log lines all have caps.
     A job record is held in memory and reachable over HTTP; unbounded output from a chatty
     subprocess would otherwise be a slow memory leak with a network-facing read path.
  4. A SLOW STEP MUST LOOK SLOW, NOT DEAD. Step output is STREAMED into the job as it arrives
     (`_run_step`/`_pump`) rather than buffered until the child exits. With one worker, a legitimately
     long step — a watchlist scrape walking twelve crawl indexes takes ~18 minutes — blocks the whole
     queue; if it also reports nothing while it does so, "working" and "wedged" are indistinguishable
     to anyone polling `/jobs/<id>`, and the only available remedy looks like restarting the server.
  5. THE BACKLOG IS DRAINABLE WITHOUT A RESTART (`cancel` / `clear`). One `POST /scrape` with no
     domain queues a job per watchlist domain; getting that wrong should cost a DELETE, not a
     process restart that also kills the job making real progress.

Job state is deliberately IN-MEMORY and lost on restart. The durable record of what was ingested is
the vault itself plus `.manifest.json` — a job row is progress reporting, not provenance, and
persisting it would create a second source of truth about ingest history that could disagree with
the manifest. NOTE THE COROLLARY, because it is regularly misread: a restart ALREADY discards the
entire queue, so there is nothing on disk for a startup hook to clean up. A queue that looks like it
survived a restart is a queue that was RE-SUBMITTED after it (the same `POST /scrape` fanning out
over the same watchlist) — which is a reason to bound the fan-out or cancel it, never a reason to
add job cleanup to `bootstrap.py` (which runs in every child step process too).
"""
import os
import subprocess
import sys
import threading
import time
import uuid
from collections import OrderedDict, deque

from wikikb import paths

# --- caps -------------------------------------------------------------------------------------
MAX_QUEUED = 32            # submissions refused past this (429) rather than queued unboundedly
MAX_RETAINED = 100         # finished job records kept for polling; oldest evicted first
MAX_LOG_LINES = 60         # per step, tail-kept — enough to see the failure, bounded against a
MAX_LOG_CHARS = 8000       # runaway subprocess; both caps apply, whichever bites first
MAX_LINE_CHARS = 500       # one runaway line must not eat the whole char budget by itself
# A full chain on a large vault is minutes. Generous ceiling, still finite: a wedged subprocess must
# not park the single worker forever, because that would silently stall every later job.
STEP_TIMEOUT = int(os.environ.get("WIKIKB_JOB_TIMEOUT") or 1800)

QUEUED, RUNNING, DONE, FAILED, CANCELLED = "queued", "running", "done", "failed", "cancelled"


def _cap(lines):
    """Last MAX_LOG_LINES lines, also capped at MAX_LOG_CHARS. The TAIL, not the head: when a step
    fails, the traceback and the error summary are at the end."""
    out, total = [], 0
    for line in reversed(list(lines)[-MAX_LOG_LINES:]):
        total += len(line) + 1
        if total > MAX_LOG_CHARS:
            break
        out.append(line)
    return list(reversed(out))


def _tail(text):
    """`_cap` over raw combined output. Kept as the text-in entry point."""
    if not text:
        return []
    return _cap(text.replace("\r\n", "\n").rstrip("\n").split("\n"))


def _kill(proc):
    """Terminate, then kill if it will not go. A wedged or cancelled step must not outlive the job
    that owned it — an orphan `build` would keep writing the generated files the next job rebuilds."""
    try:
        proc.terminate()
        try:
            proc.wait(timeout=5)
            return
        except subprocess.TimeoutExpired:
            pass
        proc.kill()
        proc.wait(timeout=5)
    except Exception:                       # noqa: BLE001 — already exited, or no permission to
        pass                                 # signal it; either way there is nothing left to do


def _child_env():
    """Env for a step subprocess.

    PYTHONPATH: the dispatcher is run from `_meta/` by contract, but a serve process may have been
    started from anywhere — putting META on the path makes the child's `import wikikb` work either
    way, exactly as the probes do it.
    PYTHONIOENCODING: without it a step that prints the ⚠ banner or an em-dash dies with a
    UnicodeEncodeError on a Windows console codepage — the step would "fail" for a reason that has
    nothing to do with the ingest. The Dockerfile sets this globally for the same reason.

    WIKIKB_VAULT_ROOT / WIKIKB_CORPORA_DIR are RE-EXPORTED ABSOLUTE, and this is load-bearing.
    `paths.py` resolves both with Path(...).resolve(), i.e. against the CURRENT WORKING DIRECTORY.
    Steps run with `cwd=_meta/` (below), while the serve process is typically started from the repo
    root — so a RELATIVE value like `WIKIKB_VAULT_ROOT=./vault-blank` means the parent and the child
    resolve two DIFFERENT vaults (`<repo>/vault-blank` vs `_meta/vault-blank`). Observed 2026-08-07:
    a scrape job's first step created and then harvested into `_meta/vault-blank`, found the empty
    watchlist there, reported "nothing to do", and the chain died at corpus_to_vault — while the
    server's own /scrape/sources went on listing the source from the real vault. Nothing looked
    wrong anywhere except the one bootstrap line naming the wrong directory.

    Pinning the PARENT's already-resolved paths removes the cwd dependency entirely: the child is
    told exactly which vault to use rather than being left to re-derive it. This is why `--src` was
    already passed absolute (see ingest_steps/scrape_steps) — the same rule, applied to the env
    instead of to one flag, so it covers every path a step resolves for itself.
    """
    meta = str(paths.META)
    env = dict(os.environ)
    env["PYTHONPATH"] = meta + os.pathsep + env.get("PYTHONPATH", "")
    env["PYTHONIOENCODING"] = "utf-8"
    env["WIKIKB_VAULT_ROOT"] = str(paths.WIKI)
    env["WIKIKB_CORPORA_DIR"] = str(paths.CORPORA)
    return env


class Job:
    """One queued unit of work: an ordered list of (name, wikikb-argv) steps run to completion or
    to the first failure."""

    def __init__(self, kind, steps, domain=None, detail=None, coalesce_key=None):
        self.id = uuid.uuid4().hex[:12]
        self.kind = kind
        self.domain = domain
        self.steps = steps                     # [(name, [argv...]), ...]
        self.detail = detail or {}
        self.coalesce_key = coalesce_key
        self.state = QUEUED
        self.created = time.time()
        self.started = None
        self.finished = None
        self.results = []                      # [{step, exit, seconds, log:[...]}]
        self.error = None
        # LIVE progress. `results` only gains an entry when a step ENDS, so a step that legitimately
        # runs for 18 minutes (a watchlist scrape walking 12 crawl indexes) used to report an empty
        # `results` and nothing else for its whole duration — from `GET /jobs/<id>` that is
        # indistinguishable from a wedged worker, which is exactly how "it is stuck on jobs that do
        # nothing" gets diagnosed. These three fields make a slow step legible as slow.
        self.log = deque(maxlen=MAX_LOG_LINES)  # tail of the step running RIGHT NOW
        self.last_output = None                 # epoch of the most recent line — the liveness signal
        self.cancelled = False
        self._proc = None                       # the running child, so cancel() can reach it
        self._proc_lock = threading.Lock()

    def to_dict(self):
        d = {
            "id": self.id,
            "kind": self.kind,
            "state": self.state,
            "created": self.created,
            "started": self.started,
            "finished": self.finished,
            "steps": [name for name, _ in self.steps],
            "results": self.results,
        }
        if self.domain:
            d["domain"] = self.domain
        if self.detail:
            d["detail"] = self.detail
        if self.error:
            d["error"] = self.error
        if self.cancelled:
            d["cancelled"] = True
        if self.state in (RUNNING, QUEUED):
            done_names = {r["step"] for r in self.results}
            pending = [name for name, _ in self.steps if name not in done_names]
            d["current_step"] = pending[0] if pending and self.state == RUNNING else None
        if self.state == RUNNING:
            # `idle_seconds` is the number that answers "is it stuck?". It falls back to time-since-
            # start before the first line arrives, so it is never null while a step is in flight.
            since = self.last_output or self.started or self.created
            d["log"] = list(self.log)
            d["last_output"] = self.last_output
            d["idle_seconds"] = round(time.time() - since, 1)
        return d


class Runner:
    """Single-worker FIFO job runner. One instance per process (see the module-level `RUNNER`)."""

    def __init__(self, start_worker=True):
        """start_worker=False queues without ever draining — the seam mode_probe.py uses to assert
        the coalescing rule deterministically. Racing a live worker to observe a QUEUED job would
        make that test flaky, and the alternative (letting the probe run a REAL ingest chain to
        observe it) would mutate the vault."""
        self._lock = threading.Lock()
        self._cv = threading.Condition(self._lock)
        self._pending = []                     # FIFO of Job
        self._jobs = OrderedDict()             # id -> Job (insertion-ordered, for retention)
        self._worker = None
        self._autostart = start_worker

    # --- submission ---------------------------------------------------------------------------

    def submit(self, job):
        """Enqueue `job`, or return the already-queued job it coalesces with.

        COALESCING: an ingest step processes the WHOLE `_raw/pdfs/` directory for its domain, so a
        second still-queued ingest for that same domain would redo byte-identical work — and, worse,
        run a second full `build`. Dropping five rapid uploads onto one pending job is therefore not
        a shortcut, it is the correct semantics: the one job that eventually runs sees all five
        files. A job already RUNNING is never coalesced into — it may have listed the directory
        before the newest file landed — so a fresh job is queued behind it.

        Returns (job, coalesced: bool). Raises RuntimeError when the queue is full.
        """
        with self._lock:
            if job.coalesce_key is not None:
                for q in self._pending:
                    if q.coalesce_key == job.coalesce_key and q.state == QUEUED:
                        return q, True
            if len(self._pending) >= MAX_QUEUED:
                raise RuntimeError("job queue full (%d pending); retry once the backlog drains"
                                   % MAX_QUEUED)
            self._jobs[job.id] = job
            self._pending.append(job)
            self._evict_locked()
            self._ensure_worker_locked()
            self._cv.notify()
            return job, False

    def get(self, job_id):
        with self._lock:
            return self._jobs.get(job_id)

    def list(self, limit=50):
        with self._lock:
            return list(self._jobs.values())[-limit:][::-1]      # newest first

    def stats(self):
        with self._lock:
            running = next((j.id for j in self._jobs.values() if j.state == RUNNING), None)
            return {"pending": len(self._pending), "retained": len(self._jobs),
                    "worker": bool(self._worker and self._worker.is_alive()),
                    # The queue IN ORDER, so a caller can see its own position instead of inferring
                    # it — with one worker, position is the only honest ETA available.
                    "queue": [j.id for j in self._pending], "running": running}

    # --- cancellation -------------------------------------------------------------------------
    #
    # WHY THIS EXISTS. The queue is in-memory, so before this the ONLY way to drain a mistaken
    # fan-out (one `POST /scrape` with no domain queues a job per watchlist domain — 18 of them here,
    # each walking up to 12 crawl indexes) was to restart the server. That is a bad trade twice over:
    # it also kills the job currently making real progress, and it loses every finished job's log.
    # Cancelling is the operation that was actually wanted; restarting was the workaround.

    def cancel(self, job_id):
        """Cancel ONE job — dropped from the queue if still pending, child killed if running.
        Returns the Job, or None for an unknown id. A finished job is returned untouched."""
        with self._lock:
            job = self._jobs.get(job_id)
            if job is None:
                return None
            if job.state == QUEUED:
                self._pending = [j for j in self._pending if j is not job]
                job.cancelled = True
                job.state = CANCELLED
                job.finished = time.time()
                job.error = "cancelled before it started"
                return job
            if job.state != RUNNING:
                return job                     # already done/failed/cancelled — nothing to cancel
            job.cancelled = True
            proc = job._proc
        # Kill OUTSIDE the lock: terminate-then-wait is seconds, and holding the runner lock for it
        # would block every poll of /jobs for that whole time.
        if proc is not None:
            _kill(proc)
        return job

    def clear(self, running=False):
        """Drop every QUEUED job. `running=True` also kills the one in flight.

        The default LEAVES the running job alone: it is usually the one doing real work, and killing
        it is a strictly separate decision from discarding a backlog that has not started.
        """
        with self._lock:
            dropped = list(self._pending)
            self._pending = []
            for j in dropped:
                j.cancelled = True
                j.state = CANCELLED
                j.finished = time.time()
                j.error = "cancelled: queue cleared"
            live = None
            if running:
                live = next((j for j in self._jobs.values() if j.state == RUNNING), None)
                if live is not None:
                    live.cancelled = True
            proc = live._proc if live is not None else None
        if proc is not None:
            _kill(proc)
        return {"cancelled": [j.id for j in dropped],
                "killed_running": live.id if live is not None else None}

    # --- internals ----------------------------------------------------------------------------

    def _evict_locked(self):
        """Drop the oldest FINISHED records past MAX_RETAINED. A queued/running job is never
        evicted — its id has been handed to a client that is entitled to poll it."""
        if len(self._jobs) <= MAX_RETAINED:
            return
        for jid, j in list(self._jobs.items()):
            if len(self._jobs) <= MAX_RETAINED:
                break
            if j.state in (DONE, FAILED, CANCELLED):
                del self._jobs[jid]

    def _ensure_worker_locked(self):
        if not self._autostart:
            return
        if self._worker is None or not self._worker.is_alive():
            self._worker = threading.Thread(target=self._run_forever, name="wikikb-jobs",
                                            daemon=True)
            self._worker.start()

    def _run_forever(self):
        while True:
            with self._cv:
                while not self._pending:
                    self._cv.wait()
                job = self._pending.pop(0)
                job.state = RUNNING
                job.started = time.time()
            try:
                self._run_job(job)
            except Exception as e:                      # noqa: BLE001 — the worker must outlive any
                job.state = FAILED                       # single bad job; a dead worker would wedge
                job.error = "runner error: %s" % e       # the queue with no way to notice
            finally:
                if job.state == RUNNING:
                    job.state = DONE
                job.finished = time.time()

    def _run_job(self, job):
        for name, argv in job.steps:
            if job.cancelled:                  # cancelled between two steps — stop before the next
                job.state = CANCELLED
                job.error = "cancelled before step %r" % name
                return
            t0 = time.time()
            rc, lines = self._run_step(job, argv)
            job.results.append({"step": name, "exit": rc, "seconds": round(time.time() - t0, 1),
                                "log": _cap(lines)})
            if rc != 0:
                if job.cancelled:
                    # A cancelled step exits non-zero because we killed it. Reporting that as
                    # `failed` would make a deliberate act look like a broken chain.
                    job.state = CANCELLED
                    job.error = "cancelled during step %r" % name
                    return
                job.state = FAILED
                # The chain STOPS at the first failure — same contract as `wikikb build`. Continuing
                # past a failed pdf_to_corpus would run corpus_to_vault against a stale index and
                # write reference notes that do not correspond to the uploaded file.
                job.error = "step %r failed (exit %d)" % (name, rc)
                return
        job.state = DONE

    def _run_step(self, job, argv):
        """Run one step, STREAMING its combined output into `job.log` as each line arrives.

        This used to be `subprocess.run(capture_output=True)`, which holds every byte until the child
        EXITS. For the short steps that shape was invisible; for the long ones it was the whole
        problem — an 18-minute scrape reported nothing at all until it was over, so "working" and
        "wedged" looked identical to anyone polling `/jobs/<id>`. Reading line by line costs one
        extra thread per step and turns that into a live tail plus an `idle_seconds` clock.

        Returns (exit_code, lines). The pipe is the ONLY thing that changed: cwd, env, the timeout
        and the merged stdout+stderr all keep their previous meaning.
        """
        cmd = [sys.executable, "-m", "wikikb"] + argv
        job.log.clear()                        # the buffer is per-STEP; results[] keeps the history
        job.last_output = None
        try:
            proc = subprocess.Popen(cmd, cwd=str(paths.META), env=_child_env(),
                                    stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                                    text=True, encoding="utf-8", errors="replace", bufsize=1)
        except OSError as e:                   # a step that cannot even start is a failed step, not
            return -1, ["could not start step: %s" % e]     # a dead worker
        with job._proc_lock:
            job._proc = proc
        pump = threading.Thread(target=self._pump, args=(job, proc),
                                name="wikikb-job-log", daemon=True)
        pump.start()
        try:
            rc = proc.wait(timeout=STEP_TIMEOUT)
        except subprocess.TimeoutExpired:
            _kill(proc)
            rc = -1
            job.log.append("step exceeded WIKIKB_JOB_TIMEOUT (%ds) — killed" % STEP_TIMEOUT)
        pump.join(timeout=5)                   # let the last buffered lines land in the log
        with job._proc_lock:
            job._proc = None
        if job.cancelled:
            job.log.append("cancelled by request")
        return rc, list(job.log)

    @staticmethod
    def _pump(job, proc):
        """Drain the child's merged stdout/stderr into the job's bounded ring buffer.

        Bounded by construction: `job.log` is a deque with maxlen, and each line is truncated, so a
        chatty step costs a fixed amount of memory however long it runs — the same reason the old
        capped `_tail` existed, applied continuously instead of once at the end.
        """
        try:
            for line in proc.stdout:
                line = line.rstrip("\r\n")
                if len(line) > MAX_LINE_CHARS:
                    line = line[:MAX_LINE_CHARS] + " …[truncated]"
                job.log.append(line)
                job.last_output = time.time()
        except (OSError, ValueError):
            pass                               # pipe closed under us by _kill — expected on cancel
        finally:
            try:
                proc.stdout.close()
            except Exception:                  # noqa: BLE001 — already closed; nothing to report
                pass


RUNNER = Runner()


# --- the ingest chain --------------------------------------------------------------------------

def ingest_steps(domain):
    """The three commands CLAUDE.md's INGEST operation prescribes for a PDF drop, as job steps.

    pdf_to_corpus  — extracts each PDF's text into corpora/<domain>/ (the .md bodies + index.jsonl)
    corpus_to_vault— folds those into vault/reference/<domain>/*.md, the immutable reference notes
    build          — tags → CROSSLINK → index → tkg → lint → verify. Crosslink is the step that
                     "links to other md files": it resolves each page's kb: tokens to the matching
                     reference note and writes the generated `## Sources` wikilinks, which is what
                     puts the new document into the graph rather than leaving it a loose file.

    TWO FLAGS THAT ARE NOT OPTIONAL:

      --append   WITHOUT IT, pdf_to_corpus TRUNCATES corpora/<domain>/index.jsonl and rewrites it
                 from just the PDFs in --src. On a corpus-backed domain (keycloak has 800 harvested
                 reference notes) the next corpus_to_vault --apply would then regenerate
                 reference/keycloak/ from that truncated index. One uploaded PDF would silently
                 destroy the entire ground-truth tier. --append merges instead, with the new harvest
                 winning on a url collision.
      --apply    both tools are dry-run by default.

    --src is passed ABSOLUTE. The steps run with cwd=_meta/, and --src is an ordinary filesystem
    path resolved against cwd (not against the vault root), so a relative path would silently
    resolve to _meta/_sources/... — a directory that does not exist, or worse, one that does.
    """
    src = str(paths.WIKI / "_sources" / domain / "_raw" / "pdfs")
    # A 100-page vendor guide as ONE note is a retrieval problem: grep hits it constantly and the
    # reader must then take an arbitrary window of it, which for a guide whose value is in spec
    # and compatibility TABLES is how a number goes missing. So the upload chain splits on the
    # document's own sections by default; `WIKIKB_PDF_SPLIT_SECTIONS=0` restores whole-PDF notes.
    # (The CLI flag stays opt-in — this changes the SERVICE's behaviour, not the tool contract.)
    p2c = ["pdf_to_corpus", "--src", src, "--domain", domain, "--append", "--apply"]
    if os.environ.get("WIKIKB_PDF_SPLIT_SECTIONS", "1").strip().lower() not in ("0", "false", "no"):
        p2c.append("--split-sections")
    return [
        ("pdf_to_corpus", p2c),
        ("corpus_to_vault", ["corpus_to_vault", "--domain", domain, "--apply"]),
        ("build", ["build"]),
    ]


def submit_ingest(domain, detail=None):
    """Queue the ingest chain for `domain`. Returns (job, coalesced)."""
    return RUNNER.submit(Job("ingest", ingest_steps(domain), domain=domain, detail=detail,
                             coalesce_key=("ingest", domain)))


def submit_build(detail=None):
    """Queue a bare `build` — the regen chain with no conversion in front of it.

    What a DELETION needs. Purging an origin removes reference notes directly, which leaves the
    generated artifacts (the routing index, the crosslinked `## Sources` blocks, the tkg store)
    describing files that are gone. Those are all `build`'s output, so regenerating them is the
    whole repair — there is nothing to re-convert, and running the full ingest chain would be
    minutes of extraction work to reach the same place.

    Coalesced on a single global key: `build` reads the WHOLE vault, so two queued builds do
    byte-identical work, and deleting five files in a row should cost one rebuild, not five.
    """
    return RUNNER.submit(Job("build", [("build", ["build"])], detail=detail,
                             coalesce_key=("build", None)))


# --- the scrape chain (ONLINE MODE) --------------------------------------------------------------

# How many not-yet-harvested crawls ONE queued run may walk. The full Common Crawl history is 126
# crawls and growing; walking all of them for a prefix source is hours, which would blow STEP_TIMEOUT
# and get the step killed — and a killed step fails the chain, so nothing would be folded into the
# vault even though the harvest itself had made progress. Bounding the run instead means every run
# finishes, folds in what it got, and the LEDGER makes the next one continue where it stopped. The
# CLI is deliberately unbounded by default: an operator watching a terminal can afford to wait.
MAX_INDEXES_PER_RUN = int(os.environ.get("WIKIKB_SCRAPE_MAX_INDEXES_PER_RUN") or 12)


def scrape_steps(domain, urls=None, match="exact", direct=False, max_indexes=None, archives=None):
    """The web-harvest chain: the SAME shape as `ingest_steps`, with the web pair swapped in for the
    PDF pair. `scrape` fetches into `_sources/<domain>/_raw/web/`, `web_to_corpus` turns that into
    corpus records, and the last two steps are literally the same tools the PDF path ends with.

    urls=None harvests every ENABLED watchlist source for the domain; a list harvests exactly those
    URLs, which is how "scrape this one site, it need not be on the list" is served.

    --append CARRIES THE SAME WARNING IT DOES FOR PDFs: without it `web_to_corpus` truncates
    `corpora/<domain>/index.jsonl` and the next `corpus_to_vault --apply` would regenerate the
    reference tier from the truncation. One scraped page would destroy an 800-note ground truth.

    A per-URL run passes `--direct` through when the caller asked for it; a watchlist run does not,
    because there the flag is a PER-SOURCE property read from the file (`"direct": true`), not a
    property of the run.
    """
    argv = ["scrape", "--domain", domain]
    if urls:
        for u in urls:
            argv += ["--url", u]
        argv += ["--match", match]
        if direct:
            argv.append("--direct")
    else:
        # A watchlist run walks the index history, bounded per run (see MAX_INDEXES_PER_RUN). The
        # budget is now shared across archives and spent round-robin (scrape.plan_indexes), so a
        # bounded tick makes progress on every web index rather than draining the first one.
        argv += ["--all", "--max-indexes", str(max_indexes or MAX_INDEXES_PER_RUN)]
    # Forwarded ONLY when the caller named archives: absent, each source falls back to its own
    # `archives` field and then the process default — a run must not freeze a per-source choice.
    for a in (archives or []):
        argv += ["--archive", a]
    src = str(paths.WIKI / "_sources" / domain / "_raw" / "web")
    return [
        ("scrape", argv),
        ("web_to_corpus", ["web_to_corpus", "--domain", domain, "--src", src, "--append", "--apply"]),
        ("corpus_to_vault", ["corpus_to_vault", "--domain", domain, "--apply"]),
        ("build", ["build"]),
    ]


def submit_scrape(domain, urls=None, match="exact", direct=False, detail=None, max_indexes=None,
                  archives=None):
    """Queue the scrape chain for `domain`. Returns (job, coalesced).

    Only a WATCHLIST run (urls=None) coalesces, and for the same reason the ingest chain does: it
    reads the whole list, so a second queued run would redo byte-identical work. An explicit
    per-URL run never coalesces — folding "scrape example.com/a" into a pending "scrape everything"
    job would look like it succeeded while quietly harvesting a different set of URLs.
    """
    return RUNNER.submit(Job("scrape",
                             scrape_steps(domain, urls, match, direct, max_indexes, archives),
                             domain=domain, detail=detail,
                             coalesce_key=("scrape", domain) if not urls else None))
