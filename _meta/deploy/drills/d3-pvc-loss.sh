#!/usr/bin/env bash
# D3 — lose the PVC. Proves D-3: the volume is a cache, and recovery is clone + build.
#
# This is the drill that decides whether the persistence story is real. If page count comes
# back different, something lived only on the volume and the design claim is false.
set -euo pipefail
NS="${NS:-wikikb}"
APP="${APP:-wikikb}"
pod() { kubectl -n "$NS" get pod -l "app=$APP" -o jsonpath='{.items[0].metadata.name}'; }

echo "== before: page count"
BEFORE=$(kubectl -n "$NS" exec "$(pod)" -- sh -c 'ls /data/vault/topics /data/vault/entities /data/vault/questions | grep -c "\.md$"')
echo "pages: $BEFORE"

echo "== destroy the volume and the pod"
kubectl -n "$NS" scale deploy "$APP" --replicas=0
kubectl -n "$NS" delete pvc "$APP-vault"
kubectl -n "$NS" scale deploy "$APP" --replicas=1

echo "== wait for recovery (clone + build)"
kubectl -n "$NS" wait --for=condition=ready pod -l "app=$APP" --timeout=900s

echo "== assert: healthy"
kubectl -n "$NS" exec "$(pod)" -- curl -fsS localhost:8642/health

echo "== assert: page count matches"
AFTER=$(kubectl -n "$NS" exec "$(pod)" -- sh -c 'ls /data/vault/topics /data/vault/entities /data/vault/questions | grep -c "\.md$"')
echo "pages: $AFTER (was $BEFORE)"
test "$AFTER" = "$BEFORE"
