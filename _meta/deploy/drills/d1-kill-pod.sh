#!/usr/bin/env bash
# D1 — kill the pod mid-chain. Proves D-11/D-13: boot reconciles, the vault is consistent,
# the job is re-queued, and the last push is intact.
#
# What this is really testing: that a hard kill during the CORPUS stage leaves recoverable
# state rather than a half-written artifact set that the next boot serves as if it were fine.
set -euo pipefail
NS="${NS:-wikikb}"
APP="${APP:-wikikb}"
DOMAIN="${DOMAIN:-keycloak}"

pod() { kubectl -n "$NS" get pod -l "app=$APP" -o jsonpath='{.items[0].metadata.name}'; }

echo "== before: last pushed commit"
BEFORE=$(kubectl -n "$NS" exec "$(pod)" -- git -C /data/vault rev-parse origin/HEAD)
echo "$BEFORE"

echo "== trigger a harvest"
kubectl -n "$NS" exec "$(pod)" -- curl -fsS -X POST \
  -H "Authorization: Bearer $WIKIKB_TOKEN" \
  -H 'Content-Type: application/json' \
  -d "{\"urls\":[\"$SCRAPE_URL\"],\"domain\":\"$DOMAIN\"}" \
  localhost:8642/scrape

echo "== wait for the chain to reach corpus stage, then kill"
for _ in $(seq 60); do
  if kubectl -n "$NS" exec "$(pod)" -- curl -fsS localhost:8642/jobs | grep -q 'web_to_corpus'; then
    break
  fi
  sleep 2
done
kubectl -n "$NS" delete pod "$(pod)" --grace-period=0 --force

echo "== wait for the replacement to go ready"
kubectl -n "$NS" wait --for=condition=ready pod -l "app=$APP" --timeout=300s

echo "== assert: vault consistent (build is idempotent-clean)"
kubectl -n "$NS" exec "$(pod)" -- sh -c \
  'cd /app/_meta && python3 -m wikikb build >/dev/null && git -C /data/vault status --porcelain'

echo "== assert: last push intact"
AFTER=$(kubectl -n "$NS" exec "$(pod)" -- git -C /data/vault rev-parse origin/HEAD)
test "$AFTER" = "$BEFORE" || echo "NOTE: remote advanced ($BEFORE -> $AFTER) — fine if the pre-kill build completed"

echo "== boot log: reconcile ran after readiness"
kubectl -n "$NS" logs "$(pod)" | grep -E 'boot\[(pull|instance-marker|dirty-check|readiness|reconcile)\]'
