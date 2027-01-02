#!/usr/bin/env bash
# LuHm pipeline alignment — apply on the node (real iron / the VM of
# record). Idempotent; fail-closed: any failed check aborts before the
# next step. Run as root on the node, from this directory.
#
# Required render values come from the environment (never from files
# in git):  LANE_DOMAIN, HOME_RANGE, IFACE, DNS_LOCAL, DNS_PUBLIC,
# RADIO_UPSTREAM_PORT, EGGIE_ADMIN_SSH_PUBKEY
set -euo pipefail

: "${LANE_DOMAIN:?}" "${HOME_RANGE:?}" "${IFACE:?}" "${DNS_LOCAL:?}" \
  "${DNS_PUBLIC:?}" "${RADIO_UPSTREAM_PORT:?}" "${EGGIE_ADMIN_SSH_PUBKEY:?}"

cd "$(dirname "$0")"

# 1. Reverse proxy (NGINX). Cert issuance happens BEFORE this script,
#    per ../nginx-lane.conf.template (certbot, Let's Encrypt only).
sed -e "s/__LANE_DOMAIN__/${LANE_DOMAIN}/g" \
    -e "s/__RADIO_UPSTREAM_PORT__/${RADIO_UPSTREAM_PORT}/g" \
    nginx-reverse-proxy.conf > /etc/nginx/conf.d/luhm-pipeline.conf
nginx -t
systemctl reload nginx

# 2. Forward proxy (Squid) + agent egress environment.
sed -e "s#__HOME_RANGE__#${HOME_RANGE}#g" \
    squid-forward-proxy.conf > /etc/squid/conf.d/luhm-forward.conf
squid -k parse
systemctl restart squid
install -m 0644 proxy-env.sh /etc/profile.d/luhm-proxy.sh

# 3. Netplan: generate-check first, then `try` (auto-rollback window),
#    never a blind apply on a remote node.
sed -e "s/__IFACE__/${IFACE}/g" \
    -e "s/__DNS_LOCAL__/${DNS_LOCAL}/g" \
    -e "s/__DNS_PUBLIC__/${DNS_PUBLIC}/g" \
    -e "s/__SEARCH_DOMAIN__/${LANE_DOMAIN}/g" \
    netplan-50-luhm.yaml > /etc/netplan/50-luhm.yaml
chmod 600 /etc/netplan/50-luhm.yaml
netplan generate
netplan try

echo "pipeline alignment applied: reverse + forward + netplan"
