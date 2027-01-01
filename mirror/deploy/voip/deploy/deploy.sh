#!/usr/bin/env bash
# deploy.sh — the ladder, top level. Takes a fresh canon host
# (Ubuntu 26 VM, or the Debian ARM64 Pi via --pi) from zero to a
# staged, read-back phone system.
#
#   sudo ./deploy.sh --lane studios
#   sudo ./deploy.sh --lane film
#   sudo ./deploy.sh --lane third
#   sudo ./deploy.sh --pi            (Pi pack: studios seat, no netplan)
#
# Options:
#   --from NN   start at rung NN (00 05 10 20 30 40 50 90)
#   --only NN   run just rung NN
#   --with-netplan   (with --pi) also run rung 20
#
# Secrets come from the environment ONLY (see lanes/<lane>/
# lane.env.example for the names). Source them from the Secure
# Vault before running; the ladder never prompts for, prints, or
# stores a secret value in this repo.
#
# The ladder stops at the first failed rung. Every rung is
# idempotent — re-running the whole thing is the convergence path.
set -euo pipefail
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# shellcheck source=lib/common.sh
. "$HERE/lib/common.sh"
resolve_src
need_root

LANE="" FROM="00" ONLY="" PI=0 WITH_NETPLAN=0
while [ $# -gt 0 ]; do
  case "$1" in
    --lane)         LANE="${2:?--lane needs a value}"; shift 2 ;;
    --from)         FROM="${2:?--from needs a rung}"; shift 2 ;;
    --only)         ONLY="${2:?--only needs a rung}"; shift 2 ;;
    --pi)           PI=1; shift ;;
    --with-netplan) WITH_NETPLAN=1; shift ;;
    *) die "unknown argument: $1" ;;
  esac
done

if [ "$PI" = "1" ]; then
  LANE="${LANE:-studios}"            # the Pi's first seat is the house seat: Studios
  export PDS_TARGET=pi
  [ "$WITH_NETPLAN" = "1" ] || export PDS_SKIP_NETPLAN=1
fi
[ -n "$LANE" ] || die "no lane: pass --lane <studios|film|third> (or --pi)"

# Validate rung selectors up front: a typo'd --from/--only must
# fail loudly, never silently run zero rungs and report success.
case "$FROM" in 00|05|10|20|30|40|50|90) ;; *) die "unknown --from rung: $FROM (valid: 00 05 10 20 30 40 50 90)" ;; esac
if [ -n "$ONLY" ]; then
  case "$ONLY" in 00|05|10|20|30|40|50|90) ;; *) die "unknown --only rung: $ONLY (valid: 00 05 10 20 30 40 50 90)" ;; esac
fi

LANE_CONF="$PDS_SRC/deploy/lanes/$LANE/lane.conf"
[ -f "$LANE_CONF" ] || die "lane pack not found: deploy/lanes/$LANE/"
# shellcheck disable=SC1090
. "$LANE_CONF"
export LANE_SLUG LANE_FQDN LANE_NETPLAN_60 LANE_GREETING_SRC LANE_GREETING_DST LANE_DOOR

log "deploy: lane=$LANE_SLUG fqdn=$LANE_FQDN target=${PDS_TARGET:-vm} home=$PDS_HOME"

RUNGS=(00-preflight 05-sync 10-packages 20-netplan 30-database 40-asterisk 50-services 90-readback)
started=0
for rung in "${RUNGS[@]}"; do
  num="${rung%%-*}"
  if [ -n "$ONLY" ]; then
    [ "$num" = "$ONLY" ] || continue
  else
    if [ "$started" = "0" ]; then
      [ "$num" = "$FROM" ] || continue
      started=1
    fi
  fi
  log "=== rung $rung ==="
  bash "$HERE/$rung.sh"
done

log "deploy: ladder complete for lane '$LANE_SLUG'. Rung 90's readback above is the state of record."
log "deploy: reminder — staged is not live. The gates are listed in BUILD-STATUS.md, 'Deployment staging'."
