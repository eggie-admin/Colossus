#!/usr/bin/env bash
# 90-readback — READ BACK the box's real state and print it.
# Read-only: this rung changes nothing. A staged-but-not-live
# system reads as staged-but-not-live here — registration state,
# placeholder state and all. That honesty is the point of the rung.
set -uo pipefail
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# shellcheck source=lib/common.sh
. "$HERE/lib/common.sh"
resolve_src

fail=0
say() { printf '%s\n' "$*"; }
check() { # check <label> <command...>
  local label="$1"; shift
  if "$@" >/dev/null 2>&1; then say "  OK    $label"; else say "  DOWN  $label"; fail=1; fi
}

say "== services =="
check "mariadb active"  systemctl is-active --quiet mariadb
check "mariadb enabled" systemctl is-enabled --quiet mariadb
check "asterisk active"  systemctl is-active --quiet asterisk
check "asterisk enabled" systemctl is-enabled --quiet asterisk

say "== database (pds_phone) =="
if mariadb -u root -N -e "USE pds_phone" >/dev/null 2>&1; then
  mariadb -u root -N -e "
    SELECT CONCAT('  tables: ', COUNT(*)) FROM information_schema.tables WHERE table_schema='pds_phone';
    SELECT CONCAT('  users: ', COUNT(*)) FROM pds_phone.users;
    SELECT CONCAT('  extensions: ', COUNT(*)) FROM pds_phone.extensions;" 2>/dev/null \
    || say "  (table read failed)"
else
  say "  DOWN  pds_phone not reachable as root via socket"; fail=1
fi

say "== asterisk =="
if command -v asterisk >/dev/null 2>&1 && systemctl is-active --quiet asterisk; then
  asterisk -rx "core show version" 2>/dev/null | sed 's/^/  /'
  say "-- pjsip endpoints --"
  asterisk -rx "pjsip show endpoints" 2>/dev/null | sed 's/^/  /' | head -30
  say "-- linphone registration (the live-or-not line) --"
  asterisk -rx "pjsip show registrations" 2>/dev/null | sed 's/^/  /'
else
  say "  (asterisk not running — registration state unavailable)"; fail=1
fi

say "== listeners =="
ss -lntup 2>/dev/null | grep -E ':(5060|5061|3306)\b' | sed 's/^/  /' \
  || say "  (none of 5060/5061/3306 listening)"

say "== netplan =="
if command -v netplan >/dev/null 2>&1; then
  ls /etc/netplan/*.yaml 2>/dev/null | sed 's/^/  staged: /'
  # Placeholder check on VALUES only: strip comments first — the
  # canon files legitimately keep CANON-FILL guidance in comments
  # after the values are filled, and flagging those would report a
  # filled deploy as placeholder forever. Active RFC 5737
  # documentation-range addresses count as placeholders too.
  for npf in /etc/netplan/*.yaml; do
    [ -f "$npf" ] || continue
    if sed 's/#.*//' "$npf" | grep -Eq 'CANON-FILL|(192\.0\.2\.|198\.51\.100\.|203\.0\.113\.)'; then
      say "  STILL PLACEHOLDER: $npf"
    fi
  done
fi

say "== sounds =="
ls /var/lib/asterisk/sounds/custom/ 2>/dev/null | sed 's/^/  /' || say "  (no custom sounds)"

say "== verdict =="
if grep -q 'CANON-FILL-USERNAME' /etc/asterisk/pjsip.conf 2>/dev/null; then
  say "  pjsip.conf still carries the CANON-FILL-USERNAME placeholder — the trunk"
  say "  cannot register until the Linphone username (env) and password"
  say "  (secure-card gate) land at deploy."
fi
if [ "$fail" -eq 0 ]; then
  say "  Services up. Whether the LINE is live is decided by the registration"
  say "  block above — nothing here claims a call can be answered until it shows."
else
  say "  One or more checks DOWN — see above. Exit 1."
fi
exit "$fail"
