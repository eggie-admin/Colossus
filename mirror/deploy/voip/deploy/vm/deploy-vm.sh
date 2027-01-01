#!/usr/bin/env bash
# deploy-vm.sh — VM VARIANT of the phone-system ladder (rung 1 only).
#
# Stood up Jan 1, 2027 on the Professor's Cast: the PBX goes LIVE on
# the workspace VM, overruling the Pi-first staging for this rung.
# This script is the whole VM stand-up, idempotent — re-running it
# converges. A replacement VM re-runs this and gets the same box.
#
# SCOPE (deliberately narrower than deploy.sh):
#   - apt: asterisk only (headless, --no-install-recommends).
#   - NO netplan rung (the VM's network is the workspace's business).
#   - NO MariaDB rung: rung 1's dialplan never touches the store
#     (call_messages pointers are written by the real Rung 1 worker,
#     which has not shipped; the stub that ships leaves a marker
#     file instead). The login store stays staged — see
#     BUILD-STATUS.md.
#   - NO trunk: the Linphone password is Geoffrey's secure-card
#     gate. pjsip.local.conf is written with the seat secrets ONLY;
#     the [linphone-auth] password section is left as a comment,
#     so the trunk cannot register and the readback says so.
#
# SECRETS LAW: seat secrets are GENERATED ON THIS BOX (openssl)
# the first time this script runs and written ONLY into
# /etc/asterisk/pjsip.local.conf (mode 600, owned by asterisk).
# They are never printed, never synced back, never committed.
# If pjsip.local.conf already carries seat passwords, they are
# preserved — regeneration would orphan registered phones.
set -euo pipefail

# Package root resolves from THIS script's location
# (<pkg>/deploy/vm/deploy-vm.sh) so sudo's $HOME can't mislead it;
# PDS_SRC in the environment overrides.
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SRC_DEFAULT="$(cd "$SCRIPT_DIR/../.." && pwd)"
PDS_SRC="${PDS_SRC:-$SRC_DEFAULT}"
PDS_HOME=/opt/pds-voip
AST_ETC=/etc/asterisk
# Sound lookup root is astdatadir/sounds — on Debian/Ubuntu that is
# /usr/share/asterisk/sounds, NOT /var/lib/asterisk/sounds (the
# upstream layout rung 40 assumed; first VM run proved the Debian
# one: Playback could not find the greeting). Resolve it live.
AST_DATA="$(sed -n 's/^astdatadir[[:space:]]*=>[[:space:]]*//p' "$AST_ETC/asterisk.conf" 2>/dev/null | head -1)"
AST_SOUNDS="${AST_DATA:-/usr/share/asterisk}/sounds"

log()  { printf '[deploy-vm] %s\n' "$*"; }
warn() { printf '[deploy-vm] WARN: %s\n' "$*" >&2; }
die()  { printf '[deploy-vm] FATAL: %s\n' "$*" >&2; exit 1; }

[ "$(id -u)" -eq 0 ] || die "run as root (sudo)."
[ -d "$PDS_SRC/asterisk" ] || die "package not found at $PDS_SRC"

# --- 1. packages ---------------------------------------------------
if ! dpkg -s asterisk >/dev/null 2>&1; then
  log "installing asterisk (headless, no recommends)"
  apt-get update -qq
  DEBIAN_FRONTEND=noninteractive apt-get install -y \
    --no-install-recommends asterisk
else
  log "asterisk already installed: $(asterisk -rx 'core show version' 2>/dev/null | head -1 || true)"
fi
command -v ffmpeg >/dev/null || die "ffmpeg missing (greeting conversion needs it)"

# --- 2. sync the package to its on-box home ------------------------
if [ "$(cd "$PDS_SRC" && pwd -P)" != "$(cd "$PDS_HOME" 2>/dev/null && pwd -P || echo /nonexistent)" ]; then
  install -d -m 755 "$PDS_HOME"
  rsync -a --delete "$PDS_SRC/" "$PDS_HOME/"
  log "package synced -> $PDS_HOME"
else
  log "already running from $PDS_HOME — sync skipped"
fi

# --- 3. configs (one-time .pre-pds backups, mirroring rung 40) -----
install -d -m 755 "$AST_ETC" "$AST_SOUNDS/custom"
for f in pjsip.conf extensions.conf; do
  if [ -f "$AST_ETC/$f" ] && [ ! -f "$AST_ETC/$f.pre-pds" ]; then
    cp -a "$AST_ETC/$f" "$AST_ETC/$f.pre-pds"
  fi
  install -m 644 "$PDS_HOME/asterisk/$f" "$AST_ETC/$f"
  log "installed $AST_ETC/$f"
done
# chan_sip (if the distro shipped it) would fight PJSIP for UDP
# 5060. PJSIP is the only SIP stack in this design — park chan_sip.
# The noload must land inside the [modules] section (the file ends
# with a [global] section; appending puts it in the wrong one —
# first VM run proved that too).
if [ -f /usr/lib/asterisk/modules/chan_sip.so ] \
   && ! sed -n '/^\[modules\]/,/^\[/p' "$AST_ETC/modules.conf" | grep -q 'noload => chan_sip.so'; then
  sed -i '/^\[modules\]/a ; PDS: PJSIP only (deploy-vm.sh)\nnoload => chan_sip.so' \
    "$AST_ETC/modules.conf"
  log "modules.conf: chan_sip noload'ed (in [modules])"
fi

# --- 4. deploy-only secrets: seat passwords, generated on-box ------
LOCAL_CONF="$AST_ETC/pjsip.local.conf"
umask 077
TMP_LOCAL="$(mktemp)"
if [ -f "$LOCAL_CONF" ] && grep -q '^\[100-auth\](+)' "$LOCAL_CONF" \
   && grep -q '^password = .' "$LOCAL_CONF"; then
  # Preserve existing seat secrets verbatim (idempotent re-runs).
  cp -a "$LOCAL_CONF" "$TMP_LOCAL"
  log "pjsip.local.conf: existing seat secrets preserved"
else
  {
    echo "; pjsip.local.conf — DEPLOY-ONLY. Written by deploy-vm.sh."
    echo "; Seat secrets generated ON THIS BOX at deploy. Never sync,"
    echo "; never commit, never print."
    echo ";"
    echo "; Linphone trunk password NOT present — that is Geoffrey's"
    echo "; secure-card gate (HARD-BLOCK). Trunk cannot register"
    echo "; until [linphone-auth](+) password lands here."
    for ext in 100 101 102; do
      printf '[%s-auth](+)\npassword = %s\n\n' "$ext" "$(openssl rand -base64 24)"
    done
  } > "$TMP_LOCAL"
  log "pjsip.local.conf: seat secrets generated on-box"
fi
install -m 600 -o asterisk -g asterisk "$TMP_LOCAL" "$LOCAL_CONF"
rm -f "$TMP_LOCAL"

# --- 5. greeting: mp3 -> 8 kHz mono wav ----------------------------
ffmpeg -y -v error -i "$PDS_HOME/lum-answering-greeting-v1.mp3" \
  -ar 8000 -ac 1 "$AST_SOUNDS/custom/lum-greeting.wav"
chown asterisk:asterisk "$AST_SOUNDS/custom/lum-greeting.wav"
log "greeting converted -> $AST_SOUNDS/custom/lum-greeting.wav"

# --- 6. Rung 1 worker stub + message dirs --------------------------
install -d -m 755 "$PDS_HOME/bin" "$PDS_HOME/messages"
install -m 755 "$PDS_HOME/deploy/assets/transcribe-message.sh" \
  "$PDS_HOME/bin/transcribe-message.sh"
chown asterisk:asterisk "$PDS_HOME/messages"
# The asterisk daemon must TRAVERSE $PDS_HOME to reach messages/
# and bin/ — the rsync'd tree lands root:root 2770, which locks
# the daemon out of its own message box (first VM run: Record()
# failed with "Could not create directory"). Group-traverse fixes
# it without opening the tree to the world.
chgrp asterisk "$PDS_HOME"
chmod 2750 "$PDS_HOME"
log "transcribe-message.sh stub installed; messages dir ready"

# --- 7. service -----------------------------------------------------
systemctl enable asterisk >/dev/null 2>&1 || true
systemctl restart asterisk
log "asterisk service: $(systemctl is-active asterisk) / enabled: $(systemctl is-enabled asterisk)"

# --- 8. readback (honest: staged trunk reports as staged) ----------
sleep 2
asterisk -rx 'pjsip show endpoints' || true
asterisk -rx 'pjsip show registrations' || true
asterisk -rx 'dialplan show studios-frontdoor' >/dev/null \
  && log "dialplan: studios-frontdoor loaded" \
  || warn "dialplan: studios-frontdoor NOT loaded — check logs"
log "deploy-vm: OK (rung 1, internal only — no trunk, no PSTN)"
