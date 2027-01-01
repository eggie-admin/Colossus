#!/usr/bin/env bash
# 30-database — create the login-system store from schema.sql.
#
#   * Root work rides MariaDB's local unix-socket auth (the stock
#     Ubuntu/Debian root@localhost) — no root password is invented.
#   * The app user 'pds_admin' gets its password from the
#     environment (PDS_DB_PASSWORD, Secure Vault at deploy). The
#     password is written ONLY into a mktemp SQL file (mode 600,
#     shredded on exit) and into the deploy-only admin.env below.
#   * The DSN admin.py needs is written to /etc/pds-voip/admin.env
#     (mode 600, root-only, NOT in this workspace, NOT in git) —
#     the same deploy-only pattern as pjsip.local.conf.
#   * Idempotent: schema.sql is IF NOT EXISTS + ON DUPLICATE KEY;
#     the user is CREATE IF NOT EXISTS + ALTER to converge.
set -euo pipefail
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# shellcheck source=lib/common.sh
. "$HERE/lib/common.sh"
resolve_src
need_root
need_env PDS_DB_PASSWORD

log "database: ensure mariadb is running"
systemctl enable --now mariadb >/dev/null 2>&1 || service mariadb start
for i in $(seq 1 30); do
  mariadb-admin --socket=/run/mysqld/mysqld.sock ping >/dev/null 2>&1 && break
  [ "$i" = "30" ] && die "mariadb did not come up"
  sleep 1
done

TMPD="$(mktemp -d)"
trap 'shred -u "$TMPD"/*.sql 2>/dev/null; rm -rf "$TMPD"' EXIT
chmod 700 "$TMPD"

# App user + grants. Password enters via this temp file only.
cat > "$TMPD/user.sql" <<SQL
CREATE USER IF NOT EXISTS 'pds_admin'@'127.0.0.1' IDENTIFIED BY '${PDS_DB_PASSWORD}';
CREATE USER IF NOT EXISTS 'pds_admin'@'localhost' IDENTIFIED BY '${PDS_DB_PASSWORD}';
ALTER USER 'pds_admin'@'127.0.0.1' IDENTIFIED BY '${PDS_DB_PASSWORD}';
ALTER USER 'pds_admin'@'localhost' IDENTIFIED BY '${PDS_DB_PASSWORD}';
GRANT ALL PRIVILEGES ON pds_phone.* TO 'pds_admin'@'127.0.0.1';
GRANT ALL PRIVILEGES ON pds_phone.* TO 'pds_admin'@'localhost';
FLUSH PRIVILEGES;
SQL
chmod 600 "$TMPD/user.sql"
mariadb -u root < "$TMPD/user.sql" || die "app-user creation failed"

log "database: apply schema.sql (idempotent)"
mariadb -u root < "$PDS_SRC/login-system/schema.sql" || die "schema apply failed"

install -d -m 700 "$PDS_ETC"
umask 077
# Percent-encode the password for the DSN URL (admin.py urlparses
# and unquotes it): a vault password containing @ : / # % would
# otherwise silently corrupt the DSN. The value is read from the
# environment inside python — never via argv, never printed.
PDS_DB_PASSWORD_URLENC="$(python3 -c 'import os, urllib.parse; print(urllib.parse.quote(os.environ["PDS_DB_PASSWORD"], safe=""))')"
printf 'PDS_PHONE_DSN="mysql://pds_admin:%s@127.0.0.1/pds_phone"\n' "$PDS_DB_PASSWORD_URLENC" \
  > "$PDS_ETC/admin.env"
chmod 600 "$PDS_ETC/admin.env"
log "database: DSN written to $PDS_ETC/admin.env (mode 600, deploy-only)"

log "database: verify"
tables="$(mariadb -u root -N -e "SELECT COUNT(*) FROM information_schema.tables WHERE table_schema='pds_phone';")"
[ "${tables:-0}" -ge 6 ] || die "expected >=6 tables in pds_phone, found ${tables:-0}"
mariadb -u root -N -e "SELECT CONCAT('seed users: ', COUNT(*)) FROM pds_phone.users;"
mariadb -u root -N -e "SELECT CONCAT('seed extensions: ', COUNT(*)) FROM pds_phone.extensions;"
log "database: OK — administer from here ONLY via login-system/admin.py (PDS_PHONE_DSN from $PDS_ETC/admin.env). No phpMyAdmin. Ever."
