#!/bin/bash
# LuHm TLS ops — run by systemd timers on the workhorse (see cloud-init).
# Three jobs, one script, mode-switched. Secrets (Cloudflare API token)
# live ONLY in /etc/luhm/cf-token (root:root 0600, created on the box by
# the Professor) — never in this file, the repo, or chat.
set -uo pipefail
ZONE="eggiebagelface.art"
DDNS_HOST="vm.eggiebagelface.art"
RECEIPTS="/srv/luhm/files/receipts"
mkdir -p "$RECEIPTS"

case "${1:-}" in
  ddns)
    # Dynamic DNS: publish this box's current public IP to Cloudflare.
    [ -f /etc/luhm/cf-token ] || { logger "luhm-ddns: no token file, skipping"; exit 0; }
    TOKEN=$(cat /etc/luhm/cf-token)
    IP=$(curl -fs4 https://api.ipify.org) || exit 0
    ZID=$(curl -fs -H "Authorization: Bearer $TOKEN" \
      "https://api.cloudflare.com/client/v4/zones?name=$ZONE" | jq -r '.result[0].id')
    RID=$(curl -fs -H "Authorization: Bearer $TOKEN" \
      "https://api.cloudflare.com/client/v4/zones/$ZID/dns_records?name=$DDNS_HOST&type=A" | jq -r '.result[0].id // empty')
    if [ -n "$RID" ]; then
      curl -fs -X PUT -H "Authorization: Bearer $TOKEN" -H 'Content-Type: application/json' \
        "https://api.cloudflare.com/client/v4/zones/$ZID/dns_records/$RID" \
        --data "{\"type\":\"A\",\"name\":\"$DDNS_HOST\",\"content\":\"$IP\",\"proxied\":false}" >/dev/null
    else
      curl -fs -X POST -H "Authorization: Bearer $TOKEN" -H 'Content-Type: application/json' \
        "https://api.cloudflare.com/client/v4/zones/$ZID/dns_records" \
        --data "{\"type\":\"A\",\"name\":\"$DDNS_HOST\",\"content\":\"$IP\",\"proxied\":false}" >/dev/null
    fi
    logger "luhm-ddns: $DDNS_HOST -> $IP"
    ;;
  renew)
    # Certbot (Let's Encrypt = the canonical CA) via DNS-01 on Cloudflare,
    # so renewal works headless behind the tunnel with no port 80 needed.
    certbot renew --quiet --deploy-hook "systemctl reload nginx"
    ;;
  check)
    # TLS watch, local edition: record issuer/expiry for the public hosts.
    for H in eggiebagelface.art www.eggiebagelface.art mcp.eggiebagelface.art; do
      echo "== $H $(date -Is)" >> "$RECEIPTS/tls-watch.log"
      echo | openssl s_client -connect "$H:443" -servername "$H" 2>/dev/null \
        | openssl x509 -noout -issuer -enddate >> "$RECEIPTS/tls-watch.log" 2>&1 || true
    done
    ;;
  *) echo "usage: $0 {ddns|renew|check}"; exit 2 ;;
esac
