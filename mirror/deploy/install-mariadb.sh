#!/usr/bin/env bash
# LuHm lane — MariaDB install + hardening, as ONE SEALED STEP.
#
# Staged Wed Dec 30, 2026 (stack-completion pass). NOT RUN — no node
# exists yet (the one RED: Oracle VM provisioning). Invoked by
# bootstrap-lane.sh, or directly via `npm run deploy:mariadb` from the
# mirror package. Idempotent: safe to re-run; the hardening role is
# declarative and converges.
#
# The step, in order:
#   1. Fail closed unless the root password already exists in the
#      node's secret store (/srv/luhm/secrets/mariadb.root, 0600).
#      This script never invents, prints, or stores a password — the
#      Professor's hand (or the secure-card flow) puts it there, and
#      the SoT holds the pointer only.
#   2. Install MariaDB + ansible-core (apt).
#   3. Render the strict drop-in (mariadb-lane.cnf.template) and
#      restart MariaDB. MariaDB binds 127.0.0.1 only — lane-only.
#   4. Install the DevSec hardening collection FROM OUR FORK
#      (vendor rule: eggie-admin/ansible-collection-hardening) and
#      run mysql-hardening-playbook.yml: root password set, anonymous
#      users removed, test database removed, remote root deleted,
#      hardened server options written.
#   5. Seal check: print the post-hardening facts (anonymous-user
#      count, non-local root count, test-db presence, bind address).
#      Any nonzero count fails the step loudly.
set -euo pipefail

HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SECRET_FILE="/srv/luhm/secrets/mariadb.root"
FORK_URL="git+https://github.com/eggie-admin/ansible-collection-hardening.git"

SUDO=""
[ "$(id -u)" -ne 0 ] && SUDO="sudo"

echo "== SEALED STEP: MariaDB install + community hardening =="

# --- 1. Fail closed on the secret ---------------------------------------
if [ ! -f "$SECRET_FILE" ]; then
  echo "STOP: $SECRET_FILE does not exist." >&2
  echo "The MariaDB root password is the Professor's hand: create it in" >&2
  echo "the secret store (mode 0600, one line, no trailing spaces) and" >&2
  echo "register the POINTER (never the value) in the SoT. Then re-run." >&2
  exit 1
fi
if [ "$(stat -c '%a' "$SECRET_FILE")" != "600" ]; then
  echo "STOP: $SECRET_FILE must be mode 600." >&2
  exit 1
fi

# --- 2. Packages ----------------------------------------------------------
$SUDO apt-get update -qq
$SUDO apt-get install -y -qq mariadb-server ansible-core

# --- 3. Strict config + restart -------------------------------------------
$SUDO cp "$HERE/mariadb-lane.cnf.template" /etc/mysql/mariadb.conf.d/60-luhm.cnf
$SUDO systemctl enable --now mariadb
$SUDO systemctl restart mariadb

# --- 4. Hardening role, from our fork --------------------------------------
ansible-galaxy collection install "$FORK_URL" --force
ansible-playbook -i localhost, "$HERE/mysql-hardening-playbook.yml"

# --- 5. Seal check -----------------------------------------------------------
echo "-- post-hardening facts --"
mariadb -N -e "
SELECT CONCAT('anonymous_users=', COUNT(*)) FROM mysql.user WHERE User='';
SELECT CONCAT('nonlocal_root=', COUNT(*)) FROM mysql.user
  WHERE User='root' AND Host NOT IN ('localhost','127.0.0.1','::1');
SELECT CONCAT('test_db=', COUNT(*)) FROM information_schema.SCHEMATA
  WHERE SCHEMA_NAME='test';
SELECT CONCAT('bind=', @@bind_address);
"
BAD="$(mariadb -N -e "
SELECT (SELECT COUNT(*) FROM mysql.user WHERE User='')
     + (SELECT COUNT(*) FROM mysql.user WHERE User='root'
          AND Host NOT IN ('localhost','127.0.0.1','::1'))
     + (SELECT COUNT(*) FROM information_schema.SCHEMATA WHERE SCHEMA_NAME='test');")"
if [ "$BAD" != "0" ]; then
  echo "SEAL CHECK FAILED: hardening did not converge (count=$BAD)." >&2
  exit 1
fi
echo "== MariaDB sealed: strict, loopback-only, hardened ==="
