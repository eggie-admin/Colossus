#!/usr/bin/env bash
# 20-netplan — install the Net Plan ladder for THIS box's lane:
#   00-base.yaml + 50-voice-lane.yaml + exactly ONE 60- identity file.
# Declarative by design (standing method step 4): the config
# converges on its own; no cron babysits the network.
#
# Default behaviour is VALIDATE ONLY (`netplan generate`). Applying
# is a separate, deliberate act: re-run with PDS_NETPLAN_APPLY=1 and
# the script uses `netplan apply` — do that from the console or with
# a rollback plan, never blind over SSH.
set -euo pipefail
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# shellcheck source=lib/common.sh
. "$HERE/lib/common.sh"
resolve_src
need_root

if [ "${PDS_SKIP_NETPLAN:-0}" = "1" ]; then
  log "netplan: skipped (PDS_SKIP_NETPLAN=1 — e.g. the Pi pack, whose network is the LAN's business)"
  exit 0
fi

[ -n "${LANE_NETPLAN_60:-}" ] || die "LANE_NETPLAN_60 unset — load a lane first (deploy.sh --lane <studios|film|third>)"

NP_SRC="$PDS_SRC/netplan"
NP_DST=/etc/netplan
install -d -m 755 "$NP_DST"

# The canon netplan files carry CANON-FILL guidance in comments
# (which stays) AND placeholder values from the RFC 5737
# documentation ranges (which must not go live). Guard the VALUES:
# any active line still pointing at a documentation range stops
# the rung. Comments are warned on, never died on.
RFC5737='(^|[[:space:]*/])(192\.0\.2\.|198\.51\.100\.|203\.0\.113\.)'
for f in 00-base.yaml 50-voice-lane.yaml; do
  warn_canon_fill "$NP_SRC/$f" "netplan/$f"
  guard_patterns "$NP_SRC/$f" "netplan/$f" "$RFC5737"
  install_file "$NP_SRC/$f" "$NP_DST/$f" 600
  log "netplan: installed $f"
done

base60="$(basename "$LANE_NETPLAN_60")"
warn_canon_fill "$PDS_SRC/$LANE_NETPLAN_60" "$LANE_NETPLAN_60"
guard_patterns "$PDS_SRC/$LANE_NETPLAN_60" "$LANE_NETPLAN_60" "$RFC5737"
install_file "$PDS_SRC/$LANE_NETPLAN_60" "$NP_DST/$base60" 600
log "netplan: installed $base60 (this box's one identity file)"

log "netplan: validate (generate only, nothing applied)"
netplan generate || die "netplan generate failed — config does not render; nothing was applied"

if [ "${PDS_NETPLAN_APPLY:-0}" = "1" ]; then
  warn "PDS_NETPLAN_APPLY=1 — applying now. If you are on SSH, confirm you have console/rollback access."
  netplan apply
  log "netplan: applied"
else
  log "netplan: staged + valid. Apply later with: PDS_NETPLAN_APPLY=1 $0   (or 'netplan try' interactively — SSH-safe rollback)"
fi
