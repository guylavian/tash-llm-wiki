# llm-wiki — the SERVICE image: code only, content comes from the volume.
#
# Build:  docker build -t wikikb:local .
# Run:    docker run --rm -p 8642:8642 -v /srv/llm-wiki/vault:/data/vault \
#           -e WIKIKB_VAULT_ROOT=/data/vault -e WIKIKB_GIT_BRANCH=<branch> wikikb:local
#
# ── BEHAVIOUR CHANGE, 2026-08-09 (Phase 2, SPEC-deploy D-2) ────────────────────────────────
# This image no longer bakes a vault snapshot. It used to `COPY . /wiki`, which made the image
# a SECOND source of truth: the moment the running service wrote a page, the baked copy and
# git disagreed and nothing could say which was right. It also meant every content change
# rebuilt the image — the exact coupling the "vault is the portable unit" design exists to
# avoid.
#
# Consequence for docker-compose / local use: you MUST mount a vault. An empty mount is
# bootstrapped into a valid but contentless vault (CLAUDE.md, "Startup bootstrap"), so seed it
# first if you want the shipped content:  cp -a ./vault/. /srv/llm-wiki/vault/
# ───────────────────────────────────────────────────────────────────────────────────────────
# --- the console bundle -------------------------------------------------------------------------
# Built INSIDE the image rather than copied from the host. _meta/ui/dist is gitignored (it is a
# build output), so relying on a local `npm run build` means a fresh clone produces an image with
# no assets — and the UI initContainer then crashloops on a missing directory, which reads as a
# broken deployment rather than a skipped step. Building here makes the image self-contained.
FROM node:20-slim AS ui
WORKDIR /ui
COPY _meta/ui/package.json _meta/ui/package-lock.json* ./
RUN npm install --no-audit --no-fund
COPY _meta/ui/ ./
RUN npm run build            # includes the no-external-URL assertion (SPEC-ui U-2)

# --- the service --------------------------------------------------------------------------------
FROM python:3.12-slim

# git is a RUNTIME dependency here, not a build one: the volume holds a real clone and the ops
# layer pulls, commits and pushes from it (SPEC-deploy D-6).
#
# LAYER ORDER IS DELIBERATE. This ~25 MB step depends on nothing below it, so it goes FIRST. It
# used to sit *after* the ~1.5 GB pip layers, and on 2026-08-09 a full Docker disk made it fail —
# after seven minutes of torch download, with nothing cached to resume from. Cheap and
# independent goes first, so a failure there costs seconds instead of the expensive layer.
RUN apt-get update && apt-get install -y --no-install-recommends git openssh-client \
 && rm -rf /var/lib/apt/lists/*

# The pins live in the requirements files, not inline — see their headers for WHY each version.
# Copied before the code so a code change doesn't invalidate the pip layers.
COPY requirements.txt requirements-torch-cpu.txt /app/

# CPU-only torch from its own index: the default PyPI linux torch bundles CUDA (~2.5 GB of dead
# weight here). The --index-url lives inside requirements-torch-cpu.txt, hence the separate file
# — it must NOT apply to the pins below (litellm/langgraph aren't on download.pytorch.org).
RUN pip install --no-cache-dir -r /app/requirements-torch-cpu.txt \
 && pip install --no-cache-dir -r /app/requirements.txt

# D-2: the code, and ONLY the code. There is no `COPY . ` here; .dockerignore is a second line
# of defence, not the mechanism.
COPY _meta /app/_meta
# The built console, from the stage above. The initContainer hands this to nginx.
COPY --from=ui /ui/dist /app/_meta/ui/dist

# Non-root. The vault is a mounted volume whose ownership the chart sets via fsGroup —
# deliberately not chowned here, because baking a uid into the image would fight the
# PodSecurityContext instead of cooperating with it.
RUN useradd --uid 10001 --create-home --shell /usr/sbin/nologin wikikb \
 && mkdir -p /data/vault && chown -R 10001:10001 /data
USER 10001

ENV PYTHONPATH=/app/_meta \
    PYTHONIOENCODING=utf-8 \
    PYTHONUNBUFFERED=1 \
    WIKIKB_VAULT_ROOT=/data/vault \
    WIKIKB_BIND=0.0.0.0 \
    WIKIKB_PORT=8642 \
    WIKIKB_MCP_PATH=/mcp \
    WIKIKB_MODE=online \
    WIKIKB_RECONCILE_MAX=25
WORKDIR /app/_meta
EXPOSE 8642

# WIKIKB_MODE=online is the SERVICE posture (D-18): the harvester is the reason this deployment
# exists. It differs from the toolchain's own default (airgapped) for that reason and no other;
# an unknown value still refuses to start rather than guessing.
#
# WIKIKB_GIT_BRANCH is deliberately NOT defaulted (D-10) — boot exits 2 without it. A default
# would be a guess about where the service's content commits land, and the wrong guess writes
# to a branch nobody is watching.

# The entrypoint is the boot SEQUENCE, not `serve` directly: pull -> instance-marker ->
# dirty-check -> serve -> readiness -> reconcile (D-11). Exec form, no shell expansion — the
# ops layer reads the environment itself.
ENTRYPOINT ["python3", "-m", "wikikb.ops.boot"]
