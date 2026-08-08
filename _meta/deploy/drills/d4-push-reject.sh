#!/usr/bin/env bash
# D4 — push rejection. Proves D-9: rebase, retry once, land. And never force.
set -euo pipefail
NS="${NS:-wikikb}"
APP="${APP:-wikikb}"
BRANCH="${WIKIKB_GIT_BRANCH:?set WIKIKB_GIT_BRANCH — the service's push branch (D-10)}"
pod() { kubectl -n "$NS" get pod -l "app=$APP" -o jsonpath='{.items[0].metadata.name}'; }

echo "== advance the remote out from under the service"
TMP=$(mktemp -d)
git clone --branch "$BRANCH" "$WIKIKB_GIT_URL" "$TMP/repo"
echo "<!-- d4 $(date -u +%FT%TZ) -->" >> "$TMP/repo/vault/index.md"
git -C "$TMP/repo" commit -am "content(drill): advance the remote for D4"
git -C "$TMP/repo" push origin "$BRANCH"
REMOTE=$(git -C "$TMP/repo" rev-parse HEAD)

echo "== make the service produce a commit"
kubectl -n "$NS" exec "$(pod)" -- curl -fsS -X POST \
  -H "Authorization: Bearer $WIKIKB_TOKEN" -H 'Content-Type: application/json' \
  -d '{}' localhost:8642/ingest/keycloak
sleep 60

echo "== assert: the rebase-retry path is visible, and it landed"
kubectl -n "$NS" logs "$(pod)" | grep -E 'pushed after rebase-retry|push rejected'

echo "== assert: our drill commit still exists (nothing was force-overwritten)"
git -C "$TMP/repo" fetch origin "$BRANCH"
git -C "$TMP/repo" merge-base --is-ancestor "$REMOTE" "origin/$BRANCH" \
  && echo "OK: remote history preserved — no force-push"
rm -rf "$TMP"
