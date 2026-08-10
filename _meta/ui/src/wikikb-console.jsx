import { useState, useEffect, useRef, useCallback } from "react";
import { call, tokenSource, Unauthorized } from "./client.js";
import { parse } from "./render.js";

// ————————————————————————————————————————————————————————————————
// wikikb console — ATC "flight progress strip" board over the serve API.
// Every ingest job is a paper strip moving through the pipeline bays:
//   RAW → CORPUS → VAULT → BUILD
//
// NOTHING HERE IS SIMULATED (SPEC-ui U-7). The prototype advanced strips on a
// setInterval and shipped mock hits, answers, pages and a watchlist; all of it
// is gone. Every value on screen now comes from an API response, and a strip
// reaches MERGED only when GET /jobs says the job is done. A UI that guesses
// ahead of the backend is indistinguishable from one that is lying, at exactly
// the moment somebody is trying to diagnose something.
// ————————————————————————————————————————————————————————————————

const STAGES = ["RAW", "CORPUS", "VAULT", "BUILD"];
const STAGE_CMD = {
  RAW: "upload / scrape",
  CORPUS: "web_to_corpus --append",
  VAULT: "corpus_to_vault --apply",
  BUILD: "wikikb build",
};

// The runner's step names -> the four bays the board draws. Mapping here, once, means an
// upstream step rename shows up as an unmapped stage rather than as a silently wrong board.
const STEP_BAY = {
  scrape: "RAW", upload: "RAW",
  pdf_to_corpus: "CORPUS", web_to_corpus: "CORPUS",
  corpus_to_vault: "VAULT",
  build: "BUILD",
};

const POLL_MS = 2500;
const POLL_MAX_MS = 30000;   // U-7: back off rather than hammer; a stuck job must not become load

/**
 * Real job (jobs.py to_dict) -> the shape the Strip component draws.
 * `stage` is DERIVED from completed steps — never incremented by a timer.
 */
export function toStrip(job) {
  const results = job.results || [];
  const steps = job.steps || [];
  const done = new Set(results.filter((r) => r.exit === 0).map((r) => r.step));
  const failedStep = (results.find((r) => r.exit !== 0) || {}).step;

  // The FAILING BAY comes from the failed STEP, not from wherever counting stopped. Deriving it
  // from progress blamed the wrong bay on real data: a PDF job's steps are
  // pdf_to_corpus/corpus_to_vault/build — none of which map to RAW, because the upload already
  // happened before the job existed — so a failure at pdf_to_corpus painted RAW as the culprit
  // and sent the reader looking at the upload instead of the extraction.
  const failedBay = failedStep ? STAGES.indexOf(STEP_BAY[failedStep]) : -1;

  let reached = 0;
  STAGES.forEach((bay, i) => {
    const stepsForBay = steps.filter((s) => STEP_BAY[s] === bay);
    if (stepsForBay.length === 0) {
      // No step maps to this bay for this job kind. RAW is the case that matters: the material
      // is on disk — that is what created the job — so the bay is complete by definition.
      if (i === reached) reached = i + 1;
      return;
    }
    if (stepsForBay.every((s) => done.has(s))) reached = i + 1;
  });

  const last = results[results.length - 1] || {};
  const logLines = last.log || [];
  const detail = job.detail || {};
  return {
    id: job.id,
    kind: job.kind === "scrape" ? "url" : "pdf",
    label: detail.uploaded || (detail.urls && detail.urls[0]) || job.kind || job.id,
    domain: job.domain || "—",
    team: (detail.trigger || "api").replace(/^POST\s+/, ""),
    stage: reached,
    status: job.state === "done" ? "done" : job.state === "failed" ? "failed" : "running",
    t: job.created ? new Date(job.created * 1000).toISOString().slice(11, 16) : "--:--",
    failedBay,
    // U-8: the runner's own tail, verbatim. "Something went wrong" is the sentence that costs an
    // operator twenty minutes; `--src not found: …` is the one that saves them.
    log: logLines.length ? logLines.slice(-3) : [job.error || job.state],
  };
}

export default function WikikbConsole() {
  const [token, setToken] = useState(tokenSource.get());
  const [tokenDraft, setTokenDraft] = useState("");
  const [bay, setBay] = useState("ingest");
  const [jobs, setJobs] = useState([]);
  const [domains, setDomains] = useState([]);
  const [domain, setDomain] = useState("");
  const [url, setUrl] = useState("");
  const [dropHot, setDropHot] = useState(false);
  const [q, setQ] = useState("");
  const [answer, setAnswer] = useState(null);
  const [hits, setHits] = useState([]);
  const [page, setPage] = useState(null);
  const [sources, setSources] = useState([]);
  const [domainMeta, setDomainMeta] = useState(null);      // full GET /domains payload
  const [newDomain, setNewDomain] = useState("");
  const [newAreas, setNewAreas] = useState([]);
  const [confirmRemove, setConfirmRemove] = useState(null); // {domain, pages} after a 409
  const [health, setHealth] = useState(null);
  const [cron, setCron] = useState(null);
  const [err, setErr] = useState("");
  const [busy, setBusy] = useState(false);
  const fileRef = useRef(null);
  const backoff = useRef(POLL_MS);

  const signIn = useCallback(() => {
    const v = tokenDraft.trim();
    if (!v) return;
    tokenSource.set(v);
    setToken(v);
    setErr("");
  }, [tokenDraft]);

  // U-4: a 401 is terminal for the session. Clear, show the token screen, do NOT retry —
  // retrying an unauthorised call in a loop turns one expired token into a self-inflicted outage.
  const onUnauthorized = useCallback(() => { setToken(""); setErr("session expired — sign in again"); }, []);
  const api = useCallback(
    (id, opts = {}) => call(id, { ...opts, onUnauthorized }).catch((e) => {
      if (!(e instanceof Unauthorized)) setErr(String(e.message || e));
      throw e;
    }),
    [onUnauthorized]
  );

  // --- bootstrap: domains + health + cron come from the API, not from a constant -----------
  useEffect(() => {
    if (!token) return;
    let alive = true;
    (async () => {
      try {
        const h = await api("health");
        if (!alive) return;
        setHealth(h);
        const names = (h.domains || []).map((d) => (typeof d === "string" ? d : d.domain || d.name));
        setDomains(names);
        setDomain((cur) => cur || names[0] || "");
      } catch { /* surfaced via err */ }
      try { if (alive) setCron(await api("scrapeCron")); } catch { /* online-mode only */ }
    })();
    return () => { alive = false; };
  }, [token, api]);

  // --- the strip board: poll GET /jobs. No simulation, and it backs off. ------------------
  useEffect(() => {
    if (!token) return;
    let alive = true, timer;
    const tick = async () => {
      try {
        const res = await api("jobs");
        if (!alive) return;
        setJobs((res.jobs || []).map(toStrip));
        backoff.current = POLL_MS;                       // healthy: return to the fast cadence
      } catch {
        // U-7: a failing or stuck poll backs off instead of hammering the API it is diagnosing.
        backoff.current = Math.min(backoff.current * 2, POLL_MAX_MS);
      }
      if (alive) timer = setTimeout(tick, backoff.current);
    };
    tick();
    return () => { alive = false; clearTimeout(timer); };
  }, [token, api]);

  // --- watchlist --------------------------------------------------------------------------
  useEffect(() => {
    if (!token || bay !== "watchlist") return;
    let alive = true;
    api("scrapeSources")
      .then((r) => alive && setSources(r.sources || []))
      .catch(() => {});
    return () => { alive = false; };
  }, [token, bay, api]);

  // --- domains ----------------------------------------------------------------------------
  const loadDomains = useCallback(async () => {
    try { setDomainMeta(await api("domains")); } catch { /* surfaced */ }
  }, [api]);

  useEffect(() => { if (token && bay === "domains") loadDomains(); }, [token, bay, loadDomains]);

  const addDomain = useCallback(async () => {
    const name = newDomain.trim();
    if (!name || !newAreas.length) return;
    setBusy(true); setErr("");
    try {
      // Every rule lives in the API — kebab-case identity, areas that must already exist in the
      // flat union, name-consistency across the four readers of taxonomy.md. The UI does not
      // pre-validate beyond "something is filled in": a second copy of those rules here would be
      // one that drifts.
      await api("domainAdd", { body: { domain: name, areas: newAreas } });
      setNewDomain(""); setNewAreas([]);
      await loadDomains();
    } catch { /* surfaced verbatim */ } finally { setBusy(false); }
  }, [newDomain, newAreas, api, loadDomains]);

  const removeDomain = useCallback(async (name, force = false) => {
    setBusy(true); setErr("");
    try {
      await api("domainRemove", { params: { domain: name }, query: force ? { force: "true" } : {} });
      setConfirmRemove(null);
      await loadDomains();
    } catch (e) {
      // U-5b: a 409 means pages still declare this domain. Surface the refusal and offer force as
      // a SEPARATE, labelled act — never route around it silently.
      if (String(e.message || "").includes("409") || String(e.message || "").includes("still in use")) {
        setConfirmRemove({ domain: name, message: String(e.message) });
      }
    } finally { setBusy(false); }
  }, [api, loadDomains]);

  // --- actions: real requests, real job ids -----------------------------------------------
  const uploadPdf = useCallback(async (file) => {
    setBusy(true); setErr("");
    try {
      // serve.py takes the RAW body on PUT /upload/<domain>/<file>.pdf — no multipart.
      await call("upload", { params: { domain, filename: file.name }, body: file, onUnauthorized });
      const res = await api("jobs");
      setJobs((res.jobs || []).map(toStrip));
    } catch { /* surfaced */ } finally { setBusy(false); }
  }, [domain, api, onUnauthorized]);

  const harvestUrl = useCallback(async (u) => {
    setBusy(true); setErr("");
    try {
      await api("scrapeRun", { body: { urls: [u], domain } });
      const res = await api("jobs");
      setJobs((res.jobs || []).map(toStrip));
    } catch { /* surfaced */ } finally { setBusy(false); }
  }, [domain, api]);

  const onFiles = (files) => {
    Array.from(files).filter((f) => f.name.toLowerCase().endsWith(".pdf")).forEach(uploadPdf);
  };

  const ask = useCallback(async () => {
    if (!q.trim()) return;
    setBusy(true); setErr(""); setAnswer(null); setHits([]);
    try {
      const a = await api("ask", { query: { q: q.trim(), domain: domain || undefined } });
      setAnswer(a);
      // /search returns a bare ARRAY of reference notes: {id, title, score, snippet}. They are
      // corpus notes, NOT synthesis pages, so they are deliberately not /page links — inventing
      // a slug for them would produce a dead click and imply a page that does not exist.
      const s = await api("search", { query: { q: q.trim(), domain: domain || undefined } });
      setHits(Array.isArray(s) ? s : (s.results || s.hits || []));
    } catch { /* surfaced */ } finally { setBusy(false); }
  }, [q, domain, api]);

  const openPage = useCallback(async (slug) => {
    setBusy(true); setErr("");
    try { setPage(await api("page", { params: { slug } })); }
    catch { /* surfaced */ } finally { setBusy(false); }
  }, [api]);

  const toggleSource = useCallback(async (s) => {
    setErr("");
    try {
      await api("scrapeUpdate", { body: { url: s.url, enabled: !s.enabled } });
      const r = await api("scrapeSources");
      setSources(r.sources || []);
    } catch { /* surfaced */ }
  }, [api]);

  // --- the token gate (U-3) ----------------------------------------------------------------
  if (!token) {
    return (
      <div style={S.app}>
        <style>{CSS}</style>
        <div style={S.tokenWrap}>
          <div style={S.tokenCard}>
            <div style={S.brand}>
              <span style={S.brandMark}>◧</span>
              <span style={S.brandName}>wikikb</span>
            </div>
            <label style={S.fieldLabel} htmlFor="tok">API token</label>
            <input id="tok" className="txt" type="password" autoFocus
                   placeholder="WIKIKB_API_TOKEN"
                   value={tokenDraft}
                   onChange={(e) => setTokenDraft(e.target.value)}
                   onKeyDown={(e) => { if (e.key === "Enter") signIn(); }} />
            <button className="go solid" onClick={signIn} disabled={!tokenDraft.trim()}>Sign in</button>
            <div style={S.urlHint}>
              Scaffold posture: a shared static token, held in sessionStorage for this tab only.
              Replaced by OIDC in phase 1 — this screen is the seam.
            </div>
            {err && <div style={S.errRow}>{err}</div>}
            <div style={{ ...S.urlHint, marginTop: 14, opacity: 0.7 }}>
              build {typeof __BUILD__ === "string" ? __BUILD__ : "dev"}
            </div>
          </div>
        </div>
      </div>
    );
  }

  const pages = health?.pages;
  const mode = (health?.mode || "—").toUpperCase();

  return (
    <div style={S.app}>
      <style>{CSS}</style>

      {/* ————— header: annunciator row ————— */}
      <header style={S.header}>
        <div style={S.brand}>
          <span style={S.brandMark}>◧</span>
          <span style={S.brandName}>wikikb</span>
          <span style={S.brandSub}>knowledge ops</span>
        </div>
        <div style={S.annunciators}>
          <Ann label="MODE" value={mode} tone={mode === "ONLINE" ? "amber" : "dim"} blink={mode === "ONLINE"} />
          <Ann label="GATE" value={health ? "ARMED" : "—"} tone={health ? "green" : "dim"} />
          <Ann label="VAULT" value={pages ? `${pages} pages` : "—"} tone="dim" />
          <Ann label="CRON" value={cron ? (cron.enabled ? (cron.schedule || "on") : "OFF") : "—"} tone="dim" />
        </div>
      </header>

      {err && <div style={S.errBar}>{err}<button className="tog" onClick={() => setErr("")}>dismiss</button></div>}

      <div style={S.frame}>
        {/* ————— left rail: bays ————— */}
        <nav style={S.rail} aria-label="Sections">
          {[
            ["ingest", "INGEST", "feed the raw tier"],
            ["wiki", "ASK / BROWSE", "gated, cited answers"],
            ["watchlist", "WATCHLIST", "scheduled harvests"],
            ["domains", "DOMAINS", "declare what the wiki knows"],
          ].map(([k, name, sub]) => (
            <button key={k} className="bay" data-on={bay === k} onClick={() => { setBay(k); setPage(null); }}>
              <span className="bayName">{name}</span>
              <span className="baySub">{sub}</span>
            </button>
          ))}
          <div style={S.railFoot}>
            <div style={S.railFootRow}>{health ? `uploads ${health.uploads ? "on" : "off"}` : "—"}</div>
            <div style={S.railFootRow}>{domains.length} domains</div>
            <button className="tog" onClick={() => { tokenSource.clear(); setToken(""); }}>sign out</button>
          </div>
        </nav>

        {/* ————— main ————— */}
        <main style={S.main}>
          {bay === "ingest" && (
            <>
              <SectionTitle k="01" t="Drop material" s="PDFs and URLs land in _sources/<domain>/_raw/ and queue the chain" />
              <div style={S.ingestRow}>
                <div
                  className="drop"
                  data-hot={dropHot}
                  onDragOver={(e) => { e.preventDefault(); setDropHot(true); }}
                  onDragLeave={() => setDropHot(false)}
                  onDrop={(e) => { e.preventDefault(); setDropHot(false); onFiles(e.dataTransfer.files); }}
                  onClick={() => fileRef.current?.click()}
                  role="button"
                  tabIndex={0}
                  onKeyDown={(e) => e.key === "Enter" && fileRef.current?.click()}
                >
                  <div className="dropGlyph">⇩</div>
                  <div className="dropHead">Drop PDFs here</div>
                  <div className="dropSub">or click to choose · lands as PUT /upload/{domain || "<domain>"}/…</div>
                  <input ref={fileRef} type="file" accept=".pdf" multiple hidden onChange={(e) => onFiles(e.target.files)} />
                </div>

                <div style={S.urlPanel}>
                  <label style={S.fieldLabel} htmlFor="urlIn">Harvest a URL</label>
                  <input
                    id="urlIn"
                    className="txt"
                    placeholder="docs.example.com/…"
                    value={url}
                    onChange={(e) => setUrl(e.target.value)}
                    onKeyDown={(e) => { if (e.key === "Enter" && url.trim()) { harvestUrl(url.trim()); setUrl(""); } }}
                  />
                  <div style={S.urlHint}>Common Crawl first · live fetch only if watchlisted with direct:true</div>

                  <label style={{ ...S.fieldLabel, marginTop: 18 }} htmlFor="domSel">Target domain</label>
                  <select id="domSel" className="txt" value={domain} onChange={(e) => setDomain(e.target.value)}>
                    {domains.map((d) => <option key={d} value={d}>{d}</option>)}
                  </select>

                  <button className="go" disabled={!url.trim() || busy || !domain}
                          onClick={() => { if (url.trim()) { harvestUrl(url.trim()); setUrl(""); } }}>
                    {busy ? "Queueing…" : "Queue harvest"}
                  </button>
                </div>
              </div>

              <SectionTitle k="02" t="Strip board" s="one strip per job · GET /jobs · serialized: one worker regenerates the whole vault" />
              <div style={S.board}>
                {jobs.length === 0 && <div style={S.emptyRow}>no jobs — the board reflects GET /jobs exactly, including when it is empty</div>}
                {jobs.map((j) => <Strip key={j.id} j={j} />)}
              </div>
            </>
          )}

          {bay === "wiki" && !page && (
            <>
              <SectionTitle k="01" t="Ask the vault" s="GET /ask — extractive, cited, bannered when the Confidence gate can't cover it" />
              <div style={S.askRow}>
                <input className="txt big" placeholder="How does LDAP federation map AD groups?"
                       value={q} onChange={(e) => setQ(e.target.value)}
                       onKeyDown={(e) => e.key === "Enter" && ask()} />
                <button className="go solid" onClick={ask} disabled={busy || !q.trim()}>{busy ? "…" : "Ask"}</button>
              </div>

              {answer && (
                <div style={S.answerWrap}>
                  <div style={S.answerCard}>
                    <div style={S.answerHead}>
                      <span style={S.answerDomain}>{answer.domain || domain || "—"}</span>
                      {/* U-7: the stamp reports the API's own gate verdict. A bannered answer is
                          shown AS bannered — never quietly upgraded to PASS. */}
                      <Stamp verdict={(answer.banner && answer.banner.length) ? "BANNER" : "PASS"}
                             note={(answer.banner && answer.banner[0]) || `${(answer.cited || []).length} cited`} />
                    </div>
                    <p style={S.answerText}>
                      {parse(answer.answer || "").map((tok, i) =>
                        tok.type === "link"
                          ? <a key={i} className="wikilink" onClick={() => openPage(tok.slug)}>{tok.label}</a>
                          : <span key={i}>{tok.value}</span>
                      )}
                    </p>
                    {(answer.cited || []).length > 0 && (
                      <div style={S.srcBlock}>
                        <div style={S.srcHead}>CITED</div>
                        {(answer.cited || []).map((s) => (
                          <div key={String(s)} style={S.srcRow}><cite className="kbcite">{String(s)}</cite></div>
                        ))}
                      </div>
                    )}
                  </div>

                  <div style={S.hitsHead}>REFERENCE NOTES · GET /search</div>
                  {hits.map((h) => (
                    <div key={h.id} className="hit" style={{ cursor: "default" }}>
                      <span className="hitTier">{h.score ? h.score.toFixed(1) : "note"}</span>
                      <span className="hitTitle">{h.title || h.id}</span>
                      <span className="hitSum">{h.snippet || ""}</span>
                    </div>
                  ))}
                </div>
              )}
            </>
          )}

          {bay === "wiki" && page && (
            <>
              <button className="crumb" onClick={() => setPage(null)}>← back to results</button>
              <article style={S.page}>
                <div style={S.pageHead}>
                  <h1 style={S.pageTitle}>{(page.frontmatter && page.frontmatter.title) || page.slug}</h1>
                  <div style={S.pageMeta}>
                    <span>domain: {(page.frontmatter && page.frontmatter.domain) || "—"}</span>
                    <span>updated {(page.frontmatter && page.frontmatter.updated) || "—"}</span>
                    <span>GET /page/{page.slug}</span>
                  </div>
                </div>
                {/* U-6: body text is parsed by OUR renderer into text nodes and validated
                    wikilinks. The vault ingests scraped pages, so this content is
                    attacker-influenced; it must render inert. Never innerHTML. */}
                <p style={S.pagePara}>
                  {parse(page.body || "").map((tok, i) =>
                    tok.type === "link"
                      ? <a key={i} className="wikilink" onClick={() => openPage(tok.slug)}>{tok.label}</a>
                      : <span key={i}>{tok.value}</span>
                  )}
                </p>
                <div style={S.srcBlock}>
                  <div style={S.srcHead}>SOURCES</div>
                  {(((page.frontmatter || {}).sources) || []).map((s) => <div key={String(s)} style={S.srcRow}>{String(s)}</div>)}
                  {page.truncated && <div style={S.srcRow}>… body truncated at {page.body_total_chars} chars (GET /page?offset={page.next_offset})</div>}
                </div>
              </article>
            </>
          )}

          {bay === "domains" && (
            <>
              <SectionTitle k="01" t="Declared domains" s="GET /domains — what every page's `domain:` is validated against, what the router routes to, what the gate reads tiers-covered from" />
              <div style={S.table}>
                <div className="tr th">
                  <span>domain</span><span>shape</span><span>tiers covered</span><span>areas</span><span></span>
                </div>
                {(domainMeta?.domains || []).map((d) => (
                  <div className="tr" key={d.domain}>
                    <span className="mono">{d.domain}</span>
                    <span className="mono dim">{d.shape}</span>
                    <span className="mono">{(d["tiers-covered"] || []).join(", ")}</span>
                    <span className="mono dim">{(d.areas || []).length}</span>
                    <button className="tog" onClick={() => removeDomain(d.domain)} disabled={busy}>REMOVE</button>
                  </div>
                ))}
              </div>

              {confirmRemove && (
                <div style={S.errBar}>
                  {confirmRemove.message}
                  <button className="tog" onClick={() => removeDomain(confirmRemove.domain, true)}>
                    force — drops the declaration, KEEPS every page and note
                  </button>
                  <button className="tog" onClick={() => setConfirmRemove(null)}>cancel</button>
                </div>
              )}

              <SectionTitle k="02" t="Declare a domain" s="POST /domains — writes the taxonomy block and _sources/<domain>/. It writes no pages and no index: seeding the synthesis is an authored act." />
              <div style={S.urlPanel}>
                <label style={S.fieldLabel} htmlFor="domName">Name</label>
                <input id="domName" className="txt" placeholder="kebab-case, e.g. vmware-vsphere"
                       value={newDomain} onChange={(e) => setNewDomain(e.target.value)} />
                <div style={S.urlHint}>
                  The name is identity: it becomes every page's `domain:`, the reference/&lt;domain&gt;/
                  directory and the index.&lt;domain&gt;.md stem. It is not patchable later — a rename is
                  DELETE + POST plus a deliberate pass over the pages.
                </div>

                <label style={{ ...S.fieldLabel, marginTop: 18 }}>
                  Areas — {newAreas.length} selected (the router's keyword profile)
                </label>
                <div style={S.areaGrid}>
                  {(domainMeta?.areas || []).map((a) => {
                    const on = newAreas.includes(a);
                    return (
                      <button key={a} className="tog" data-on={on}
                              onClick={() => setNewAreas(on ? newAreas.filter((x) => x !== a) : [...newAreas, a])}>
                        {a}
                      </button>
                    );
                  })}
                </div>
                <div style={S.urlHint}>
                  Only existing areas are offered. A genuinely new one needs a description and is an
                  edit to taxonomy.md's `## Areas` union — an undescribed area routes nothing and is
                  indistinguishable from a typo of a real one.
                </div>

                <button className="go" disabled={busy || !newDomain.trim() || !newAreas.length}
                        onClick={addDomain}>
                  {busy ? "Declaring…" : "Declare domain"}
                </button>
              </div>
              <div style={S.footNote}>
                After declaring: seed an overview topic, its first entity and the
                &lt;domain&gt;-implementation-review MOC, then run `wikikb build`. The API deliberately
                creates none of those — pages are authored under the citation contract.
              </div>
            </>
          )}

          {bay === "watchlist" && (
            <>
              <SectionTitle k="01" t="Harvest watchlist" s="GET/PATCH /scrape/sources · cron runs through the same job queue" />
              <div style={S.table}>
                <div className="tr th">
                  <span>URL prefix</span><span>domain</span><span>match</span><span>archives</span><span>state</span>
                </div>
                {sources.length === 0 && <div style={S.emptyRow}>watchlist empty, or this instance is airgapped — the scrape surface is online-only</div>}
                {sources.map((s) => (
                  <div className="tr" key={s.url} data-off={!s.enabled}>
                    <span className="mono">{s.url}</span>
                    <span>{s.domain}</span>
                    <span className="mono dim">{s.match || "exact"}</span>
                    <span className="mono">{(s.archives || []).join(",") || "default"}</span>
                    <button className="tog" data-on={s.enabled} onClick={() => toggleSource(s)}>
                      {s.enabled ? "ENABLED" : "PAUSED"}
                    </button>
                  </div>
                ))}
              </div>
              <div style={S.footNote}>Toggling issues PATCH /scrape/sources — partial by contract, so only `enabled` moves.</div>
            </>
          )}
        </main>
      </div>
    </div>
  );
}

// ————— pieces —————

function Ann({ label, value, tone, blink }) {
  return (
    <div className="ann" data-tone={tone} data-blink={blink ? "1" : undefined}>
      <span className="annLabel">{label}</span>
      <span className="annValue">{value}</span>
    </div>
  );
}

function SectionTitle({ k, t, s }) {
  return (
    <div style={S.secTitle}>
      <span style={S.secKey}>{k}</span>
      <div>
        <div style={S.secName}>{t}</div>
        <div style={S.secSub}>{s}</div>
      </div>
    </div>
  );
}

function Stamp({ verdict, note }) {
  const pass = verdict === "PASS";
  return (
    <span className="stamp" data-pass={pass}>
      GATE · {verdict}
      <em>{note}</em>
    </span>
  );
}

function Strip({ j }) {
  const failed = j.status === "failed";
  const done = j.status === "done";
  return (
    <div className="strip" data-state={j.status}>
      <div className="perf" aria-hidden />
      <div className="stripId">
        <span className="mono">{j.id}</span>
        <span className="stripT">{j.t}</span>
      </div>
      <div className="stripBody">
        <div className="stripTop">
          <span className="kindTag">{j.kind === "pdf" ? "PDF" : "URL"}</span>
          <span className="stripLabel">{j.label}</span>
          <span className="domTag">{j.domain}</span>
          <span className="teamTag">{j.team}</span>
        </div>
        <div className="stages">
          {STAGES.map((s, i) => {
            // Derived from the job's completed steps (see toStrip). A bay is only "done" when
            // the runner says its steps exited 0 — nothing here advances on a timer.
            const st = i === j.failedBay ? "fail"
              : i < j.stage ? "done"
              : i === j.stage && !done && !failed ? "run"
              : "wait";
            return (
              <span key={s} className="stage" data-st={st}>
                <b>{s}</b>
                <i>{i <= j.stage ? STAGE_CMD[s] : ""}</i>
              </span>
            );
          })}
          <span className="stripEnd" data-state={j.status}>
            {done ? "MERGED" : failed ? "HELD" : "RUNNING"}
          </span>
        </div>
        {/* U-8: the runner's own log tail, verbatim — never an invented message. */}
        <div className="stripLog mono">{j.log[j.log.length - 1]}</div>
      </div>
    </div>
  );
}

// ————— styles —————

const S = {
  areaGrid: { display: "flex", flexWrap: "wrap", gap: 6, marginTop: 8, maxHeight: 220,
              overflowY: "auto", padding: "8px 0" },
  tokenWrap: { display: "flex", alignItems: "center", justifyContent: "center", minHeight: "100vh" },
  tokenCard: { width: 380, border: "1px solid #26303F", borderRadius: 6, padding: "26px 24px",
               background: "#1B2432", display: "flex", flexDirection: "column", gap: 10 },
  errBar: { display: "flex", alignItems: "center", justifyContent: "space-between", gap: 12,
            padding: "8px 22px", background: "#3A2320", borderBottom: "1px solid #6B3B33",
            color: "#F0B9AE", fontSize: 12.5, fontFamily: "'IBM Plex Mono',monospace",
            whiteSpace: "pre-wrap" },
  errRow: { color: "#F0B9AE", fontSize: 12, fontFamily: "'IBM Plex Mono',monospace" },
  emptyRow: { color: "#66707F", fontSize: 12.5, padding: "14px 2px" },
  app: { minHeight: "100vh", background: "#151C27", color: "#DCE3EC", fontFamily: "'Barlow','Segoe UI',system-ui,sans-serif" },
  header: { display: "flex", alignItems: "center", justifyContent: "space-between", padding: "14px 22px", borderBottom: "1px solid #26303F", flexWrap: "wrap", gap: 12 },
  brand: { display: "flex", alignItems: "baseline", gap: 10 },
  brandMark: { color: "#E9A13B", fontSize: 20 },
  brandName: { fontFamily: "'Barlow Condensed','Arial Narrow',sans-serif", fontWeight: 700, fontSize: 24, letterSpacing: "0.04em" },
  brandSub: { fontSize: 12, color: "#7A8798", letterSpacing: "0.08em", textTransform: "uppercase" },
  annunciators: { display: "flex", gap: 8, flexWrap: "wrap" },
  frame: { display: "flex", minHeight: "calc(100vh - 61px)" },
  rail: { width: 210, borderRight: "1px solid #26303F", padding: "18px 0", display: "flex", flexDirection: "column", gap: 4, flexShrink: 0 },
  railFoot: { marginTop: "auto", padding: "14px 18px", borderTop: "1px solid #26303F" },
  railFootRow: { fontSize: 11, color: "#66707F", lineHeight: 1.7 },
  main: { flex: 1, padding: "26px 30px 60px", maxWidth: 1040, minWidth: 0 },
  secTitle: { display: "flex", gap: 14, alignItems: "baseline", margin: "26px 0 14px" },
  secKey: { fontFamily: "'IBM Plex Mono',monospace", color: "#E9A13B", fontSize: 13 },
  secName: { fontFamily: "'Barlow Condensed','Arial Narrow',sans-serif", fontWeight: 600, fontSize: 21, letterSpacing: "0.05em", textTransform: "uppercase" },
  secSub: { fontSize: 12.5, color: "#7A8798", marginTop: 2 },
  ingestRow: { display: "flex", gap: 16, flexWrap: "wrap" },
  urlPanel: { flex: "1 1 300px", background: "#1B2432", border: "1px solid #26303F", borderRadius: 6, padding: 18 },
  fieldLabel: { display: "block", fontSize: 11.5, letterSpacing: "0.1em", textTransform: "uppercase", color: "#8B99AC", marginBottom: 7 },
  urlHint: { fontSize: 11.5, color: "#66707F", marginTop: 7 },
  board: { display: "flex", flexDirection: "column", gap: 10 },
  askRow: { display: "flex", gap: 10 },
  answerWrap: { marginTop: 20 },
  answerCard: { background: "#E9EAE2", color: "#161A20", borderRadius: 4, padding: "18px 22px", boxShadow: "0 2px 0 #0B0F16" },
  answerHead: { display: "flex", justifyContent: "space-between", alignItems: "center", marginBottom: 10, flexWrap: "wrap", gap: 8 },
  answerDomain: { fontFamily: "'IBM Plex Mono',monospace", fontSize: 12, background: "#161A20", color: "#E9EAE2", padding: "3px 8px", borderRadius: 3 },
  answerText: { fontSize: 15.5, lineHeight: 1.75, margin: 0 },
  hitsHead: { fontSize: 11, letterSpacing: "0.12em", color: "#7A8798", margin: "22px 0 8px" },
  page: { background: "#E9EAE2", color: "#161A20", borderRadius: 4, padding: "26px 30px", marginTop: 14 },
  pageHead: { borderBottom: "1px solid #C9CABE", paddingBottom: 12, marginBottom: 16 },
  pageTitle: { fontFamily: "'Barlow Condensed','Arial Narrow',sans-serif", fontSize: 30, margin: 0, letterSpacing: "0.02em" },
  pageMeta: { display: "flex", gap: 18, fontFamily: "'IBM Plex Mono',monospace", fontSize: 11.5, color: "#5B6270", marginTop: 6, flexWrap: "wrap" },
  pagePara: { fontSize: 15, lineHeight: 1.8 },
  srcBlock: { marginTop: 22, borderTop: "1px dashed #C9CABE", paddingTop: 12 },
  srcHead: { fontSize: 10.5, letterSpacing: "0.14em", color: "#8A8F7E", marginBottom: 6 },
  srcRow: { fontFamily: "'IBM Plex Mono',monospace", fontSize: 12.5, lineHeight: 1.9, color: "#3C424E" },
  table: { border: "1px solid #26303F", borderRadius: 6, overflow: "hidden" },
  footNote: { fontSize: 12, color: "#66707F", marginTop: 12, fontFamily: "'IBM Plex Mono',monospace" },
};

const CSS = `
/* U-2: no @import. This bundle must render inside the sealed network, where an
   external font request is not a slow load — it is a blocked one. The stacks below
   name local fallbacks; vendor the woff2 files here if exact typography matters. */
*{box-sizing:border-box}
button{font:inherit;cursor:pointer}
:focus-visible{outline:2px solid #E9A13B;outline-offset:2px}
.mono{font-family:'IBM Plex Mono',ui-monospace,monospace}
.dim{color:#66707F}

.ann{display:flex;flex-direction:column;gap:2px;border:1px solid #26303F;border-radius:4px;padding:5px 12px;min-width:86px;background:#1B2432}
.annLabel{font-size:9.5px;letter-spacing:.14em;color:#66707F}
.annValue{font-family:'IBM Plex Mono',monospace;font-size:12px}
.ann[data-tone=amber] .annValue{color:#E9A13B}
.ann[data-tone=green] .annValue{color:#57B888}
.ann[data-tone=dim] .annValue{color:#8B99AC}
@media (prefers-reduced-motion:no-preference){
  .ann[data-blink] .annValue{animation:pulse 2.4s ease-in-out infinite}
  @keyframes pulse{50%{opacity:.45}}
}

.bay{display:flex;flex-direction:column;align-items:flex-start;gap:2px;background:none;border:none;border-left:3px solid transparent;color:#8B99AC;padding:11px 18px;text-align:left;width:100%}
.bay[data-on=true]{border-left-color:#E9A13B;color:#EDF1F6;background:#1B2432}
.bayName{font-family:'Barlow Condensed','Arial Narrow',sans-serif;font-weight:600;font-size:16px;letter-spacing:.07em}
.baySub{font-size:11px;color:#66707F}

.drop{flex:1 1 320px;border:1.5px dashed #3A4658;border-radius:6px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:6px;padding:38px 20px;color:#8B99AC;background:#18202D;transition:border-color .15s,background .15s}
.drop[data-hot=true],.drop:hover{border-color:#E9A13B;background:#1D2735;color:#DCE3EC}
.dropGlyph{font-size:26px;color:#E9A13B}
.dropHead{font-family:'Barlow Condensed','Arial Narrow',sans-serif;font-size:19px;font-weight:600;letter-spacing:.05em}
.dropSub{font-size:12px;color:#66707F}

.txt{width:100%;background:#141B26;border:1px solid #2C3A4E;border-radius:4px;color:#EDF1F6;padding:10px 12px;font-size:14px}
.txt.big{font-size:16px;padding:13px 15px}
.txt:focus{border-color:#E9A13B;outline:none}
select.txt{appearance:none}
.go{margin-top:16px;background:none;border:1px solid #E9A13B;color:#E9A13B;border-radius:4px;padding:10px 18px;font-family:'Barlow Condensed','Arial Narrow',sans-serif;font-size:16px;font-weight:600;letter-spacing:.08em;text-transform:uppercase}
.go:hover:not(:disabled){background:#E9A13B;color:#151C27}
.go:disabled{opacity:.35;cursor:default}
.go.solid{margin-top:0;background:#E9A13B;color:#151C27;flex-shrink:0}
.go.solid:hover{background:#F2B458}

/* ————— the strip ————— */
.strip{display:flex;background:#E9EAE2;color:#161A20;border-radius:3px;overflow:hidden;box-shadow:0 2px 0 #0B0F16}
.strip[data-state=failed]{background:#EADCD6}
.perf{width:14px;background:
  radial-gradient(circle at 50% 8px, #151C27 3px, transparent 3.5px) 0 0/14px 16px repeat-y,
  linear-gradient(#D6D7CC,#D6D7CC)}
.strip[data-state=failed] .perf{background:
  radial-gradient(circle at 50% 8px, #151C27 3px, transparent 3.5px) 0 0/14px 16px repeat-y,
  linear-gradient(#D9C2B8,#D9C2B8)}
.stripId{display:flex;flex-direction:column;justify-content:center;gap:3px;padding:10px 12px;border-right:1px solid #C9CABE;min-width:86px}
.stripId .mono{font-size:12px;font-weight:500}
.stripT{font-family:'IBM Plex Mono',monospace;font-size:11px;color:#7A7F72}
.stripBody{flex:1;padding:8px 14px 9px;min-width:0}
.stripTop{display:flex;align-items:center;gap:8px;flex-wrap:wrap}
.kindTag{font-family:'IBM Plex Mono',monospace;font-size:10px;background:#161A20;color:#E9EAE2;padding:2px 6px;border-radius:2px;letter-spacing:.08em}
.stripLabel{font-family:'IBM Plex Mono',monospace;font-size:12.5px;font-weight:500;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;max-width:46ch}
.domTag{font-size:11px;border:1px solid #9AA08F;border-radius:2px;padding:1px 6px;color:#565C4E;letter-spacing:.04em}
.teamTag{font-size:11px;color:#8A8F7E;margin-left:auto}
.stages{display:flex;align-items:stretch;gap:6px;margin-top:7px;flex-wrap:wrap}
.stage{display:flex;flex-direction:column;gap:1px;border:1px solid #C9CABE;border-radius:2px;padding:3px 9px;min-width:96px}
.stage b{font-family:'Barlow Condensed','Arial Narrow',sans-serif;font-size:12px;letter-spacing:.1em;font-weight:600;color:#9A9F90}
.stage i{font-family:'IBM Plex Mono',monospace;font-style:normal;font-size:9.5px;color:#8A8F7E;min-height:12px}
.stage[data-st=done]{border-color:#57A87F;background:#DCE8DC}
.stage[data-st=done] b{color:#2E6B4E}
.stage[data-st=run]{border-color:#C8862A;background:#F2E4C8}
.stage[data-st=run] b{color:#8A5C14}
@media (prefers-reduced-motion:no-preference){.stage[data-st=run]{animation:runpulse 1.6s ease-in-out infinite}@keyframes runpulse{50%{background:#EAD3A4}}}
.stage[data-st=fail]{border-color:#C05A48;background:#EFD2CA}
.stage[data-st=fail] b{color:#93392A}
.stripEnd{margin-left:auto;align-self:center;font-family:'Barlow Condensed','Arial Narrow',sans-serif;font-weight:700;font-size:14px;letter-spacing:.12em;padding:3px 10px;border-radius:2px}
.stripEnd[data-state=done]{color:#2E6B4E;border:1px solid #57A87F}
.stripEnd[data-state=running]{color:#8A5C14;border:1px solid #C8862A}
.stripEnd[data-state=failed]{color:#93392A;border:1px solid #C05A48}
.stripLog{font-size:11px;color:#6E7365;margin-top:6px;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}

.stamp{font-family:'Barlow Condensed','Arial Narrow',sans-serif;font-weight:700;font-size:14px;letter-spacing:.1em;border:2px solid #2E6B4E;color:#2E6B4E;border-radius:3px;padding:4px 10px;transform:rotate(-1.2deg);display:inline-flex;flex-direction:column;line-height:1.15}
.stamp[data-pass=false]{border-color:#93392A;color:#93392A}
.stamp em{font-family:'IBM Plex Mono',monospace;font-style:normal;font-weight:400;font-size:9.5px;letter-spacing:0}

.kbcite{font-family:'IBM Plex Mono',monospace;font-style:normal;font-size:12px;background:#DCE0D2;border-radius:2px;padding:1px 5px;color:#42513E;white-space:nowrap}
.wikilink{color:#8A5C14;text-decoration:none;border-bottom:1px solid #C8862A;cursor:pointer;font-weight:500}
.wikilink:hover{background:#F2E4C8}

.hit{display:grid;grid-template-columns:64px 1fr;gap:2px 14px;width:100%;text-align:left;background:#1B2432;border:1px solid #26303F;border-radius:5px;padding:12px 16px;margin-bottom:8px;color:#DCE3EC}
.hit:hover{border-color:#E9A13B}
.hitTier{grid-row:span 2;align-self:center;font-family:'IBM Plex Mono',monospace;font-size:10.5px;color:#E9A13B;letter-spacing:.1em;text-transform:uppercase}
.hitTitle{font-weight:600;font-size:14.5px}
.hitSum{font-size:12.5px;color:#8B99AC}
.crumb{background:none;border:none;color:#E9A13B;font-size:13px;padding:0}

.tr{display:grid;grid-template-columns:minmax(200px,2.2fr) .8fr 1fr .5fr .8fr;gap:10px;align-items:center;padding:11px 16px;border-bottom:1px solid #232D3C;font-size:13px}
.tr:last-child{border-bottom:none}
.tr.th{background:#1B2432;font-size:10.5px;letter-spacing:.12em;text-transform:uppercase;color:#7A8798}
.tr[data-off=true] .mono{color:#5A6472}
.tog{font-family:'IBM Plex Mono',monospace;font-size:10.5px;letter-spacing:.08em;border-radius:3px;padding:4px 8px;background:none}
.tog[data-on=true]{border:1px solid #57B888;color:#57B888}
.tog[data-on=false]{border:1px solid #4A5566;color:#7A8798}

@media (max-width:760px){
  .stripLabel{max-width:24ch}
  .tr{grid-template-columns:1fr .7fr .8fr}
  .tr :nth-child(4){display:none}
}
`;
