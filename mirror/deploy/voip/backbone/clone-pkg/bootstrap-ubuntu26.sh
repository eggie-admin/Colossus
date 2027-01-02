#!/bin/bash
# Oracle clone bootstrap — Pirate Daddy Studios workhorse (Ubuntu variant)
# Spec (Geoffrey, Dec 24 2026): Ubuntu 26 LTS, SERVER environment, headless.
# Supersedes bootstrap-debian13.sh (Dec 23 Debian 13 spec). Strict free tier.
# Package channel law: NPM first for tooling/bots; apt is the sanctioned
# degrade for base system packages only.
set -euo pipefail
apt-get update
apt-get install -y git python3 python3-venv ffmpeg curl rsync jq openssh-server ufw fail2ban unattended-upgrades
# Node via the npm channel (NodeSource setup, then npm-managed tooling)
curl -fsSL https://deb.nodesource.com/setup_24.x | bash -
apt-get install -y nodejs
npm install -g npm@latest
# Hardening is delivered by the eggie-hardening service (cloud-init first
# boot; hidden_files/bot/hardening.sh). This bootstrap is the toolchain layer.
echo "clone bootstrap (ubuntu26) done — eggie-admin + key auth via cloud-init"
