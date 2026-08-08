#!/usr/bin/env bash
# D2 — egress allowlist. Proves D-16: the archive hosts are reachable, everything else is not.
#
# The negative case is the whole test. An allowlist that permits its targets proves nothing;
# the question is whether anything ELSE gets out.
set -uo pipefail
NS="${NS:-wikikb}"
APP="${APP:-wikikb}"
pod() { kubectl -n "$NS" get pod -l "app=$APP" -o jsonpath='{.items[0].metadata.name}'; }
POD=$(pod)

ALLOWED="web.archive.org arquivo.pt vefsafn.is index.commoncrawl.org data.commoncrawl.org"
DENIED="example.com github.com api.openai.com 169.254.169.254"

fail=0
for h in $ALLOWED; do
  if kubectl -n "$NS" exec "$POD" -- curl -fsS -m 15 -o /dev/null "https://$h/" 2>/dev/null; then
    echo "ALLOW  $h  reachable (expected)"
  else
    echo "FAIL   $h  NOT reachable — the harvester cannot work"; fail=1
  fi
done
for h in $DENIED; do
  if kubectl -n "$NS" exec "$POD" -- curl -fsS -m 8 -o /dev/null "https://$h/" 2>/dev/null; then
    echo "FAIL   $h  REACHABLE — the allowlist has a hole"; fail=1
  else
    echo "DENY   $h  refused (expected)"
  fi
done
# 169.254.169.254 is in the denied set on purpose: the scraper's own guard refuses it at the
# socket, but this drill tests the NETWORK, and defence in depth means both must hold.
exit $fail
