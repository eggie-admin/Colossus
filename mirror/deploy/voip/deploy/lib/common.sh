# Pirate Daddy Studios phone system — deploy library
# Sourced by every rung of the deploy ladder; never run directly.
#
# LAW (ANSWERING-LUM.md + schema.sql header):
#   * Secrets arrive ONLY from the environment (Secure Vault at
#     deploy). They are never echoed, never logged, and never
#     written anywhere except deploy-only mode-600 files on the
#     target host (pjsip.local.conf, /etc/pds-voip/admin.env) —
#     files that never enter this workspace or git.
#   * CANON-FILL values are placeholders that read as placeholders.
#     The ladder refuses to apply them unless the operator sets
#     PDS_ALLOW_PLACEHOLDERS=1 on purpose.

PDS_HOME="${PDS_HOME:-/opt/pds-voip}"     # rsync home of this package on the box
PDS_ETC="${PDS_ETC:-/etc/pds-voip}"       # deploy-only local config (mode 600 files)

log()  { printf '[pds-deploy] %s\n' "$*"; }
warn() { printf '[pds-deploy] WARN: %s\n' "$*" >&2; }
die()  { printf '[pds-deploy] FAIL: %s\n' "$*" >&2; exit 1; }

need_root() {
  [ "$(id -u)" -eq 0 ] \
    || die "run as root (sudo) — deploy touches /etc, systemd and MariaDB."
}

# resolve_src: set PDS_SRC to the package root (parent of deploy/).
resolve_src() {
  local here
  here="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"   # .../deploy/lib
  PDS_SRC="${PDS_SRC:-$(cd "$here/../.." && pwd)}"
  export PDS_SRC
}

has_canon_fill() { grep -q 'CANON-FILL' "$1" 2>/dev/null; }

# guard_canon_fill <file> <what-it-is> — strict: ANY CANON-FILL
# marker (comment or value) stops the rung. Use for files whose
# markers are all deploy values.
guard_canon_fill() {
  if has_canon_fill "$1"; then
    if [ "${PDS_ALLOW_PLACEHOLDERS:-0}" = "1" ]; then
      warn "$2 still carries CANON-FILL placeholders — proceeding only because PDS_ALLOW_PLACEHOLDERS=1. Nothing depending on those values will register or route for real."
    else
      die "$2 still carries CANON-FILL placeholders. Fill the deploy values first, or re-run with PDS_ALLOW_PLACEHOLDERS=1 to stage with placeholders."
    fi
  fi
}

# warn_canon_fill <file> <what-it-is> — the canon files carry
# CANON-FILL guidance in COMMENTS that legitimately stays after the
# values are filled. Warn on any marker; never die on a comment.
warn_canon_fill() {
  if has_canon_fill "$1"; then
    warn "$2 carries CANON-FILL markers — comments may stay, but check no active value is still a placeholder."
  fi
  return 0
}

# guard_patterns <file> <what-it-is> <regex> — die if an ACTIVE
# placeholder VALUE matches the regex (e.g. an RFC 5737 address on
# a value line), unless PDS_ALLOW_PLACEHOLDERS=1.
guard_patterns() {
  local file="$1" what="$2" re="$3"
  if grep -Eq "$re" "$file" 2>/dev/null; then
    if [ "${PDS_ALLOW_PLACEHOLDERS:-0}" = "1" ]; then
      warn "$what still carries placeholder values — proceeding only because PDS_ALLOW_PLACEHOLDERS=1. Nothing depending on those values will route for real."
    else
      die "$what still carries placeholder values matching /$re/. Fill the deploy values first, or re-run with PDS_ALLOW_PLACEHOLDERS=1 to stage with placeholders."
    fi
  fi
}

# need_env VAR [VAR...] — fail closed, naming only the missing
# variable NAMES. Values are never printed anywhere in this ladder.
need_env() {
  local missing=() v
  for v in "$@"; do
    [ -n "${!v:-}" ] || missing+=("$v")
  done
  if [ "${#missing[@]}" -gt 0 ]; then
    die "missing required environment: ${missing[*]} — source from the Secure Vault at deploy; never write values into this repo."
  fi
}

# note_env VAR — report presence/absence of a secret by name only.
note_env() {
  if [ -n "${!1:-}" ]; then log "env $1: present"; else warn "env $1: NOT set"; fi
}

# install_file <src> <dst> <mode> [owner]
install_file() {
  local src="$1" dst="$2" mode="$3" owner="${4:-}"
  install -D -m "$mode" "$src" "$dst"
  if [ -n "$owner" ]; then chown "$owner" "$dst" || true; fi
}
