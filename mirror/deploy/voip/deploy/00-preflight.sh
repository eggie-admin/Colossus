#!/usr/bin/env bash
# 00-preflight — read-only assertions before anything changes.
# Checks the host shape, the package contents, and reports which
# deploy secrets are present (names only). Changes NOTHING.
set -euo pipefail
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# shellcheck source=lib/common.sh
. "$HERE/lib/common.sh"
resolve_src

log "preflight: host shape"
[ -r /etc/os-release ] || die "no /etc/os-release — not a Debian-family host."
# shellcheck disable=SC1091
. /etc/os-release
case "${ID:-}" in
  ubuntu|debian) log "os: $PRETTY_NAME" ;;
  *) die "expected Ubuntu or Debian, found ID=${ID:-unknown}. The ladder is written for the canon hosts (Ubuntu 26 VMs, Debian ARM64 Pi)." ;;
esac
log "arch: $(uname -m)"

log "preflight: package contents under $PDS_SRC"
for f in \
  login-system/schema.sql \
  login-system/admin.py \
  asterisk/pjsip.conf \
  asterisk/extensions.conf \
  netplan/00-base.yaml \
  netplan/50-voice-lane.yaml \
  deploy/assets/transcribe-message.sh ; do
  [ -f "$PDS_SRC/$f" ] || die "package file missing: $f"
done
log "package: all required files present"

if [ -n "${LANE_NETPLAN_60:-}" ]; then
  [ -f "$PDS_SRC/$LANE_NETPLAN_60" ] || die "lane netplan file missing: $LANE_NETPLAN_60"
  log "lane: ${LANE_SLUG:-?} (netplan identity: $LANE_NETPLAN_60, fqdn: ${LANE_FQDN:-CANON-FILL})"
else
  warn "no lane loaded (LANE_NETPLAN_60 unset) — deploy.sh normally loads deploy/lanes/<lane>/lane.conf"
fi

log "preflight: deploy environment (names only, values never shown)"
note_env PDS_DB_PASSWORD        # required at rung 30
note_env PDS_LINPHONE_USERNAME  # required for a live trunk at rung 40
note_env PDS_LINPHONE_PASSWORD  # the secure-card gate; absence = no registration, honestly
note_env PDS_EXT100_PASSWORD
note_env PDS_EXT101_PASSWORD
note_env PDS_EXT102_PASSWORD

command -v ffmpeg >/dev/null 2>&1 \
  && log "ffmpeg: present (greeting conversion ready)" \
  || warn "ffmpeg: not installed yet — rung 10 installs it"

log "preflight: OK (nothing was changed)"
