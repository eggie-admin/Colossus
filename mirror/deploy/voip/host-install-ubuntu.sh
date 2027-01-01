#!/usr/bin/env bash
# =====================================================================
# Pirate Daddy Studios phone system — HOST install (Ubuntu)
# Target: Geoffrey's Pi desktop — Ubuntu with Cinnamon or MATE desktop
#         (his correction, Dec 29 2026: NOT Debian, NOT Pi OS).
#
# Installs: Asterisk (+PJSIP), Mosquitto MQTT, WireGuard tools,
#           and (optionally) the OpenCelliD US database for offline
#           tower lookups on the Pi.
#
# IDEMPOTENT: safe to re-run. apt installs, mkdir -p, and guarded
# config writes only. No accounts, no tokens, no signups are created
# or required. The one optional step (OpenCelliD download) needs a
# free OpenCelliD token and SKIPS ITSELF cleanly when none is set.
#
# PACKAGE-CHANNEL ORDER (Geoffrey's law, Dec 23): npm first for
# tooling/bots; apt/dpkg only where npm can't carry it. The host core
# (Asterisk, Mosquitto, WireGuard) does not live on npm — those are
# system services and come from apt. Any future node-side tooling for
# this stack gets added in the npm section, BEFORE the apt section.
#
# SECRETS LAW: this script contains no secrets and writes none.
# SIP passwords / API keys are provisioned separately from the
# Secure Vault at deploy (see config/*.yaml placeholders).
#
# Usage on the Pi:   sudo ./host-install-ubuntu.sh
# =====================================================================
set -euo pipefail

log() { printf '\n== %s ==\n' "$*"; }

if [ "$(id -u)" -ne 0 ]; then
  echo "Run with sudo: sudo $0" >&2
  exit 1
fi

# --- 0. Sanity: this script is for Ubuntu -------------------------
if ! grep -qi ubuntu /etc/os-release; then
  echo "WARNING: /etc/os-release does not say Ubuntu. This script was" >&2
  echo "written for Geoffrey's Ubuntu (Cinnamon/MATE) Pi desktop." >&2
  echo "Continuing anyway in 5 seconds — Ctrl-C to stop." >&2
  sleep 5
fi

export DEBIAN_FRONTEND=noninteractive

# --- 1. npm lane (tooling first, per package-channel order) -------
# Nothing in the host core genuinely lives on npm today. If node
# tooling is added to this stack later, it installs HERE, first.
if command -v npm >/dev/null 2>&1; then
  log "npm present ($(npm --version)) — no npm packages required by the host core"
else
  log "npm not present — not needed by the host core; skipping"
fi

# --- 2. apt lane: the system services ------------------------------
log "apt update"
apt-get update -y

log "Installing Asterisk, Mosquitto, WireGuard, and support tools"
apt-get install -y \
  asterisk \
  mosquitto mosquitto-clients \
  wireguard wireguard-tools \
  curl jq unzip ca-certificates

# --- 3. Directories -------------------------------------------------
log "Creating stack directories"
install -d -m 0755 /opt/piratedaddy/voip
install -d -m 0755 /opt/piratedaddy/voip/opencellid
install -d -m 0755 /var/log/piratedaddy

# --- 4. WireGuard: enable forwarding for the car->Pi tunnel --------
log "WireGuard kernel forwarding (idempotent sysctl drop-in)"
cat > /etc/sysctl.d/99-piratedaddy-wireguard.conf <<'EOF'
# Pirate Daddy Studios — WireGuard hub forwarding (car office tunnel)
net.ipv4.ip_forward = 1
net.ipv6.conf.all.forwarding = 1
EOF
sysctl --system >/dev/null || true
# NOTE: /etc/wireguard/wg0.conf is written at deploy from
# config/wireguard-peers.yaml AFTER keys are generated on-device.
# This script deliberately does not invent keys.

# --- 5. Mosquitto: MQTT listener for Network Survey -----------------
log "Mosquitto config (tunnel-only listener, idempotent)"
cat > /etc/mosquitto/conf.d/piratedaddy.conf <<'EOF'
# Pirate Daddy Studios — Network Survey ingest
# Binds ONLY to the WireGuard hub address: reachable from the car
# phone inside the tunnel, never from the open internet.
listener 8883 10.66.0.1
protocol mqtt
# TLS + per-device password are set at deploy from the Secure Vault:
#   certfile /etc/mosquitto/certs/pi.crt   (Let's Encrypt pair)
#   keyfile  /etc/mosquitto/certs/pi.key
#   password_file /etc/mosquitto/passwd   (mosquitto_passwd, mode 600)
allow_anonymous false
EOF
systemctl enable mosquitto >/dev/null 2>&1 || true
systemctl restart mosquitto || true

# --- 6. Asterisk: enable, leave config to the deploy ladder ---------
log "Asterisk service"
systemctl enable asterisk >/dev/null 2>&1 || true
# pjsip.conf / extensions.conf render from config/asterisk-pjsip.yaml
# during the deploy ladder (deploy/40-asterisk.sh). This script does
# not overwrite a live PBX config.

# --- 7. OpenCelliD US database (OPTIONAL — skips without a token) ---
# The per-country CSV needs a free OpenCelliD account token. No token
# is created or required by this script: set OPENCELLID_TOKEN in the
# environment (from the Secure Vault) and re-run to fetch it.
log "OpenCelliD US database"
if [ -n "${OPENCELLID_TOKEN:-}" ]; then
  tmp="$(mktemp -d)"
  curl -fsSL -o "$tmp/cell_towers.csv.gz" \
    "https://opencellid.org/ocid/downloads?token=${OPENCELLID_TOKEN}&type=country&file=United_States.csv.gz" \
    || curl -fsSL -o "$tmp/cell_towers.csv.gz" \
    "https://opencellid.org/ocid/downloads?token=${OPENCELLID_TOKEN}&type=full&file=cell_towers.csv.gz"
  gunzip -f "$tmp/cell_towers.csv.gz"
  install -m 0644 "$tmp/cell_towers.csv" /opt/piratedaddy/voip/opencellid/cell_towers_us.csv
  rm -rf "$tmp"
  echo "OpenCelliD US database installed to /opt/piratedaddy/voip/opencellid/"
else
  echo "OPENCELLID_TOKEN not set — skipping (offline tower DB is optional;"
  echo "Network Survey + live lookups work without it). Re-run with the"
  echo "token in the environment when Geoffrey has made the free account."
fi

log "Done"
echo "Host packages staged. Remaining deploy steps live in deploy/"
echo "(the Pi two-touches flow) and config/*.yaml — no accounts were"
echo "created and no secrets were written by this script."
