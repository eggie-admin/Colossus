#!/usr/bin/env bash
# LuHm lane — enterprise bootstrap, driven through NPM.
#
# Staged Wed Dec 30, 2026 (stack-completion pass). NOT RUN — no node
# exists yet (the one RED: Oracle VM provisioning). This is the
# install path the Professor ordered: the enterprise approach runs
# through the npm tooling — from the mirror package:
#     npm run deploy:bootstrap
# (package.json is the npm home; this script is what it calls.)
#
# Both stacks are Ubuntu 26 LTS, aligned and cloned as a pair: this
# node is the GitHub-workspace stack, cloned (bootstrap-vm.sh does
# the clone) — same OS, same layout, same templates.
#
# Order of the bring-up:
#   1. NGINX + certbot packages (apt).
#   2. Certbot signs off at NGINX: certonly --nginx for every lane
#      name (skipped per-name when a cert already exists). DNS must
#      already point at the VM — the Professor's hand; Cloudflare
#      config is never touched by this program.
#   3. Render nginx-lane.conf.template (NGINX is the primary and the
#      encapsulated web server), nginx -t, reload, certbot.timer on.
#   4. MariaDB: install-mariadb.sh runs as its own sealed step
#      (install + strict config + community hardening role).
#   5. bootstrap-vm.sh: workspace clone + mirror stream unit.
#   6. Status summary.
#
# Environment:
#   LANE_DOMAIN        (default piratedaddystudios.games)
#   LANE_HOME_CIDR     REQUIRED — his home range for the source gates.
#                      Unset = STOP: an unknown range leaves the gate
#                      closed, never open (fail-closed canon).
#   LANE_TAILNET_RANGE (default 100.64.0.0/10)
set -euo pipefail

HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
DOMAIN="${LANE_DOMAIN:-piratedaddystudios.games}"
TAILNET="${LANE_TAILNET_RANGE:-100.64.0.0/10}"
HOME_CIDR="${LANE_HOME_CIDR:-}"

SUDO=""
[ "$(id -u)" -ne 0 ] && SUDO="sudo"

if [ -z "$HOME_CIDR" ]; then
  echo "STOP: LANE_HOME_CIDR is unset. The private vhosts gate on the" >&2
  echo "home range; without it the gate stays CLOSED. Set it and re-run." >&2
  exit 1
fi

echo "== LuHm lane bootstrap (domain: $DOMAIN, Ubuntu 26 LTS pair) =="

# --- 1. NGINX + certbot ---------------------------------------------------
$SUDO apt-get update -qq
$SUDO apt-get install -y -qq nginx certbot python3-certbot-nginx

# --- 2. Certbot signs off at NGINX -----------------------------------------
NAMES=("$DOMAIN" "www.$DOMAIN" "stream.$DOMAIN" "gen.$DOMAIN" \
       "genapi.$DOMAIN" "term.$DOMAIN" "api.$DOMAIN")
MISSING=()
for n in "${NAMES[@]}"; do
  [ -d "/etc/letsencrypt/live/$n" ] || MISSING+=("-d" "$n")
done
if [ "${#MISSING[@]}" -gt 0 ]; then
  $SUDO certbot certonly --nginx "${MISSING[@]}" \
    --non-interactive --agree-tos -m "bigdaddy@$DOMAIN"
else
  echo "certbot: all lane certs already present — skipping issuance."
fi
$SUDO systemctl enable --now certbot.timer

# --- 3. NGINX primary -------------------------------------------------------
$SUDO mkdir -p /var/www/certbot /srv/luhm/showcase
sed -e "s/__LANE_DOMAIN__/$DOMAIN/g" \
    -e "s|__TAILNET_RANGE__|$TAILNET|g" \
    -e "s|__HOME_RANGE__|$HOME_CIDR|g" \
    "$HERE/nginx-lane.conf.template" | $SUDO tee /etc/nginx/conf.d/luhm-lane.conf >/dev/null
# The htpasswd is node-local (created by hand on the node, never in
# git); warn, don't fail — the private vhosts 500 until it exists,
# which is the closed direction.
if [ ! -f /etc/nginx/luhm.htpasswd ]; then
  echo "WARNING: /etc/nginx/luhm.htpasswd missing — create it on the node:" >&2
  echo "  openssl passwd -apr1  (user: lum) — pointer only in the SoT." >&2
fi
$SUDO nginx -t
$SUDO systemctl enable --now nginx
$SUDO systemctl reload nginx

# --- 4. MariaDB (its own sealed step) --------------------------------------
"$HERE/install-mariadb.sh"

# --- 5. Workspace clone + mirror stream -------------------------------------
"$HERE/bootstrap-vm.sh"

# --- 6. Status ----------------------------------------------------------------
echo
echo "== Lane status =="
echo "NGINX:    $($SUDO nginx -v 2>&1) — primary, certbot-signed"
echo "MariaDB:  $(mariadb --version 2>/dev/null || echo 'see sealed step above')"
echo "Certs:    /etc/letsencrypt/live/ (renewal: certbot.timer)"
echo "Showcase: /srv/luhm/showcase (deploy/showcase/ in the repo)"
