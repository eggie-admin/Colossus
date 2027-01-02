#!/bin/bash
# Oracle clone bootstrap — Pirate Daddy Studios workhorse
# Spec (Geoffrey, Dec 23 2026): Debian 13, headless-first, Wayland primary + Xorg
# alongside, kiosk remote desktop, mainline kernel, strict free tier.
set -euo pipefail
apt-get update
apt-get install -y git nodejs npm python3 python3-venv ffmpeg curl openssh-server ufw fail2ban unattended-upgrades
# Display stack: Wayland primary, Xorg available (kiosk remote desktop seat)
apt-get install -y xorg xwayland seatd || true
# Hardening plate
ufw default deny incoming; ufw default allow outgoing; ufw allow 22/tcp; ufw --force enable
sed -i 's/^#*PermitRootLogin.*/PermitRootLogin no/' /etc/ssh/sshd_config
sed -i 's/^#*PasswordAuthentication.*/PasswordAuthentication no/' /etc/ssh/sshd_config
systemctl restart ssh || systemctl restart sshd
echo "clone bootstrap done — eggie-admin user + key auth configured separately"
