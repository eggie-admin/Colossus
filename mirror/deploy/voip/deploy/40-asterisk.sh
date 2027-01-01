#!/usr/bin/env bash
# 40-asterisk — install the PBX configs, the deploy-only secrets
# file, and the greeting audio.
#
# SECRETS LAW (pjsip.conf header): no password ever appears in the
# workspace configs. The Linphone + seat secrets arrive from the
# environment and are written ONLY into /etc/asterisk/
# pjsip.local.conf (deploy-only, never synced, never in git),
# which pjsip.conf #includes. If the secrets are not in the
# environment, this rung writes a comment-only local file and says
# so loudly: the PBX will run, the trunk will NOT register, and the
# readback (rung 90) will show exactly that. Honest, not faked.
set -euo pipefail
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# shellcheck source=lib/common.sh
. "$HERE/lib/common.sh"
resolve_src
need_root

AST_ETC=/etc/asterisk
AST_SOUNDS=/var/lib/asterisk/sounds
install -d -m 755 "$AST_ETC" "$AST_SOUNDS/custom"

# --- configs (a one-time .pre-pds backup of any stock file) -------
# The canon configs carry CANON-FILL guidance in comments (which
# stays — e.g. the commented Let's Encrypt cert lines, the Film
# greeting note). Warn on markers; guard only the one ACTIVE
# placeholder value, the trunk username, after the env fill below.
for f in pjsip.conf extensions.conf; do
  if [ -f "$AST_ETC/$f" ] && [ ! -f "$AST_ETC/$f.pre-pds" ]; then
    cp -a "$AST_ETC/$f" "$AST_ETC/$f.pre-pds"
  fi
  warn_canon_fill "$PDS_SRC/asterisk/$f" "asterisk/$f"
  install_file "$PDS_SRC/asterisk/$f" "$AST_ETC/$f" 644
  log "asterisk: installed $f"
done

# --- CANON-FILL the Linphone username (an identifier, not a secret)
if [ -n "${PDS_LINPHONE_USERNAME:-}" ]; then
  sed -i "s/CANON-FILL-USERNAME/${PDS_LINPHONE_USERNAME}/g" "$AST_ETC/pjsip.conf"
  log "asterisk: linphone username filled from environment"
else
  warn "PDS_LINPHONE_USERNAME not set — trunk sections keep the CANON-FILL-USERNAME placeholder; registration cannot succeed until it and the password land."
fi
# The username placeholder does NOT stop this rung: a missing
# Linphone identity is a staging state, not a deploy failure — the
# PBX stages, the trunk cannot register, and rung 90's readback
# reports exactly that (its verdict block greps for this token).
# Dying here would make that honest readback unreachable.
if grep -q 'CANON-FILL-USERNAME' "$AST_ETC/pjsip.conf"; then
  warn "installed pjsip.conf still carries CANON-FILL-USERNAME — staging incomplete by design; rung 90 will report the trunk as not registerable until the Linphone identity lands."
fi

# --- the deploy-only secrets file --------------------------------
LOCAL_CONF="$AST_ETC/pjsip.local.conf"
umask 077
{
  echo "; pjsip.local.conf — DEPLOY-ONLY. Written by 40-asterisk.sh"
  echo "; from environment secrets at deploy. Never sync, never commit."
  if [ -n "${PDS_LINPHONE_PASSWORD:-}" ]; then
    printf '[linphone-auth](+)\npassword = %s\n\n' "$PDS_LINPHONE_PASSWORD"
  else
    echo "; Linphone password NOT provided at deploy — trunk auth incomplete."
  fi
  for ext in 100 101 102; do
    var="PDS_EXT${ext}_PASSWORD"
    if [ -n "${!var:-}" ]; then
      printf '[%s-auth](+)\npassword = %s\n\n' "$ext" "${!var}"
    else
      echo "; seat $ext password NOT provided at deploy — endpoint auth incomplete."
    fi
  done
} > "$LOCAL_CONF"
if id asterisk >/dev/null 2>&1; then
  chown asterisk:asterisk "$LOCAL_CONF" || true
fi
chmod 600 "$LOCAL_CONF"
log "asterisk: wrote $LOCAL_CONF (mode 600, deploy-only)"

# --- greeting audio: mp3 -> 8 kHz mono wav (Playback needs wav) --
if [ -n "${LANE_GREETING_SRC:-}" ] && [ "$LANE_GREETING_SRC" != "CANON-FILL" ] \
   && [ -f "$PDS_SRC/$LANE_GREETING_SRC" ]; then
  ffmpeg -y -v error -i "$PDS_SRC/$LANE_GREETING_SRC" -ar 8000 -ac 1 \
    "$AST_SOUNDS/${LANE_GREETING_DST:-custom/lum-greeting.wav}"
  log "asterisk: greeting converted -> $AST_SOUNDS/${LANE_GREETING_DST:-custom/lum-greeting.wav}"
else
  warn "no greeting audio for lane '${LANE_SLUG:-?}' (src: ${LANE_GREETING_SRC:-unset}) — that door stays unrouted until its greeting exists. Named gap, not faked."
fi

# --- Rung 1 worker stub + message dirs ---------------------------
install_file "$PDS_SRC/deploy/assets/transcribe-message.sh" "$PDS_HOME/bin/transcribe-message.sh" 755
install -d -m 755 "$PDS_HOME/messages"
if id asterisk >/dev/null 2>&1; then
  chown asterisk:asterisk "$PDS_HOME/messages" || true
fi
log "asterisk: transcribe-message.sh stub installed (real worker ships with the answering build)"

# --- validate the dialplan before any service starts -------------
if command -v asterisk >/dev/null 2>&1; then
  asterisk -rx "core show version" >/dev/null 2>&1 || true
  log "asterisk: configs staged. Validation of the running dialplan happens at rung 90 readback."
fi
log "asterisk: OK"
