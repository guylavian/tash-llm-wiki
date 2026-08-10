#!/usr/bin/env bash
# The cross-network round trip, told on three local repositories.
#
# factory  — the cloud side that harvests and synthesises
# transfer — a directory standing in for the USB stick or the staging bucket
# sealed   — the network that cannot see the internet
#
# Nothing here touches AWS, a cluster, or a model. That is the point: the protocol is files and
# git, so it can be rehearsed anywhere, including by an operator who wants to see it work before
# trusting it with real material.
set -euo pipefail

here="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
META="$(cd "$here/../.." && pwd)"
export PYTHONPATH="$META"
SYNC="python3 -m wikikb.sync"

WORK="$(mktemp -d -t sync-roundtrip-XXXX)"
trap 'rm -rf "$WORK"' EXIT
FACTORY="$WORK/factory"; SEALED="$WORK/sealed"; XFER="$WORK/transfer"
mkdir -p "$FACTORY" "$XFER"

hr() { printf '\n\033[1m== %s\033[0m\n' "$*"; }
in_repo() { git -C "$1" "${@:2}"; }

hr "1. the factory has some synthesised knowledge"
in_repo "$FACTORY" init -q -b main
in_repo "$FACTORY" config user.email factory@example.com
in_repo "$FACTORY" config user.name factory
mkdir -p "$FACTORY/vault/topics"
echo '# LDAP federation' > "$FACTORY/vault/topics/ldap-federation.md"
in_repo "$FACTORY" add -A
in_repo "$FACTORY" commit -qm "content(topics): ldap federation"
in_repo "$FACTORY" log --oneline | sed 's/^/   /'

hr "2. bootstrap the sealed side — a full bundle, carried by hand"
$SYNC export --repo "$FACTORY" --out "$XFER" --peer sealed --branch main --full
$SYNC import --repo "$SEALED" --bundle "$XFER/factory-to-sealed-full.bundle" \
      --peer factory --branch main --allow-full
in_repo "$SEALED" config user.email sealed@example.com
in_repo "$SEALED" config user.name sealed
echo "   sealed now holds:"; ls "$SEALED/vault/topics" | sed 's/^/     /'

hr "3. the factory learns something new; a DELTA goes across"
echo '# Kerberos delegation' > "$FACTORY/vault/topics/kerberos.md"
in_repo "$FACTORY" add -A
in_repo "$FACTORY" commit -qm "content(topics): kerberos delegation"
$SYNC export --repo "$FACTORY" --out "$XFER" --peer sealed --branch main
$SYNC import --repo "$SEALED" --bundle "$XFER/factory-to-sealed.bundle" --peer factory --branch main
$SYNC status --repo "$SEALED" --peer factory --branch main

hr "4. THE CARRIER IS UNTRUSTED — one flipped byte is caught before git runs"
cp "$XFER/factory-to-sealed.bundle" "$XFER/tampered.bundle"
cp "$XFER/factory-to-sealed.bundle.manifest.json" "$XFER/tampered.bundle.manifest.json"
python3 - "$XFER/tampered.bundle" <<'PY'
import sys
p = sys.argv[1]
with open(p, "r+b") as fh:
    mid = fh.seek(0, 2) // 2
    fh.seek(mid); b = fh.read(1)
    fh.seek(mid); fh.write(bytes([b[0] ^ 0xFF]))
print("   flipped one byte in the middle of the bundle")
PY
BEFORE="$(in_repo "$SEALED" rev-parse HEAD)"
$SYNC import --repo "$SEALED" --bundle "$XFER/tampered.bundle" --peer factory --branch main || true
AFTER="$(in_repo "$SEALED" rev-parse HEAD)"
[ "$BEFORE" = "$AFTER" ] && echo "   repo unchanged: $BEFORE" || { echo "   REPO MOVED — BUG"; exit 1; }

hr "5. the sealed side writes an internal note — its own tier, its own material"
mkdir -p "$SEALED/vault/_sources/acme-internal"
cat > "$SEALED/vault/_sources/acme-internal/incident-4711.md" <<'EOF'
# Incident 4711 — internal
Observed on the sealed network. Never leaves without sign-off.
EOF
in_repo "$SEALED" add -A
in_repo "$SEALED" commit -qm "content(sources): incident 4711 note"

hr "6. exporting it OUT requires a named human — no flag, no export"
$SYNC export --repo "$SEALED" --out "$XFER" --peer factory --branch main --side sealed || true

hr "7. with the sign-off recorded, it travels"
$SYNC export --repo "$SEALED" --out "$XFER" --peer factory --branch main --side sealed \
      --classification-signed-off-by "A. Operator"
echo "   manifest:"
python3 -c "import json,sys;d=json.load(open(sys.argv[1]));print('\n'.join('     %s: %s'%(k,v) for k,v in sorted(d.items())))" \
      "$XFER/sealed-to-factory.bundle.manifest.json"

hr "8. the factory imports it; the note lands in the tier the pipeline reads"
$SYNC import --repo "$FACTORY" --bundle "$XFER/sealed-to-factory.bundle" --peer sealed --branch main
find "$FACTORY/vault/_sources" -name '*.md' | sed "s#$FACTORY/#     #"

hr "9. re-importing the same bundle is a no-op, not an error"
$SYNC import --repo "$FACTORY" --bundle "$XFER/sealed-to-factory.bundle" --peer sealed --branch main

hr "ROUND TRIP COMPLETE"
echo "   factory: $(in_repo "$FACTORY" rev-parse --short HEAD)  $(in_repo "$FACTORY" log --oneline | wc -l | tr -d ' ') commits"
echo "   sealed:  $(in_repo "$SEALED" rev-parse --short HEAD)  $(in_repo "$SEALED" log --oneline | wc -l | tr -d ' ') commits"
echo "   the internal note reached the factory; nothing left the sealed side unsigned."
