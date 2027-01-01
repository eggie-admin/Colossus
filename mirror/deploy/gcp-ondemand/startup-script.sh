#!/bin/bash
# Eggie GCP on-demand twin — startup script (GCP metadata key: startup-script).
#
# This is the Google-side twin of the Oracle package in
# ../oci-bot/cloud-init-ubuntu26.yaml — same shelf, same doctrine, translated
# to GCP's shape. GCP has no cloud-init by default on its images; the
# equivalent is a metadata startup script, which runs as root on EVERY boot
# (not just first boot), so everything here is idempotent and guarded by
# done-markers in /var/lib, exactly like the Oracle services.
#
# DESIGN ASSUMPTION (Professor, Dec 31 2026): the service is NOT always
# running. This box starts on demand, does the work, and stops. First boot
# dresses it; later boots just re-assert state and exit fast.
#
# Auth chain mirrors Oracle: HTTPS live login (owner, once) -> the box is
# reached by SSH key only. eggie-admin with PASSWORDLESS sudo.
set -euo pipefail
export DEBIAN_FRONTEND=noninteractive

DONE_DIR=/var/lib
SSH_KEY_PLACEHOLDER="ssh-ed25519 <PASTE_EGGIE_ADMIN_PUBLIC_KEY_HERE> eggie-admin"

# ---------------------------------------------------------------------------
# Fabric doctrine, translated from the Oracle netplan file to GCP terms.
#
# Oracle side: 99-eggie-fabric.yaml keeps the NIC dual-stack DHCP and leaves
# 10.77.0.0/24 to the WARP overlay. GCP side: there is no netplan to write —
# the guest gets its address from the VPC via the metadata server and the
# google-guest-agent owns interface config. The doctrine survives intact:
#
#   * The VPC address is underlay only. NEVER bind 10.77.0.0/24 to the NIC,
#     never create a VPC subnet or alias range for it. 10.77.0.0/24 is the
#     WARP / Zero Trust overlay, assigned when the box enrolls in WARP at
#     first boot (see eggie-clone below) — same as Oracle.
#   * IPv6: the Oracle spec says mandatory. On GCP, IPv6 on an instance
#     requires a dual-stack subnet, which is a console/project-side choice
#     made once at activation (see README gates) — a startup script cannot
#     grant it. If the subnet is dual-stack, the guest agent picks v6 up on
#     its own; this script does not fight it either way.
#   * GCP firewall (VPC rules) replaces the Oracle VCN security lists.
#     Canon unchanged: nothing public without Cloudflare in front; SSH is
#     the only direct door, and web ports are fenced to Cloudflare ranges
#     at the host firewall too (defense in depth, same as Oracle hardening).
# ---------------------------------------------------------------------------

# --- Admin user (idempotent) -------------------------------------------------
if ! id eggie-admin >/dev/null 2>&1; then
  useradd -m -s /bin/bash -G sudo eggie-admin
fi
echo "eggie-admin ALL=(ALL) NOPASSWD:ALL" > /etc/sudoers.d/eggie-admin
chmod 0440 /etc/sudoers.d/eggie-admin
if [ "$SSH_KEY_PLACEHOLDER" != "ssh-ed25519 <PASTE_EGGIE_ADMIN_PUBLIC_KEY_HERE> eggie-admin" ]; then
  sudo -u eggie-admin mkdir -p /home/eggie-admin/.ssh
  echo "$SSH_KEY_PLACEHOLDER" | sudo -u eggie-admin tee /home/eggie-admin/.ssh/authorized_keys >/dev/null
  sudo -u eggie-admin chmod 600 /home/eggie-admin/.ssh/authorized_keys
fi

# --- Package shelf (identical to the Oracle cloud-init shelf) ---------------
# Canon shelf (Professor package riff, Dec 31 2026): name server, database
# heart, web face, media bench. gimp excluded by the small-footprint rule —
# one apt install away when a seat wants it. rclone added for the storage
# doctrine (see STORAGE section below): on this small-disk twin, Drive is
# the bulk store.
if [ ! -f "$DONE_DIR/eggie-gcp-packages.done" ]; then
  apt-get update
  apt-get install -y \
    git rsync rclone curl jq openssh-server ufw fail2ban \
    unattended-upgrades python3 python3-venv gnupg \
    nginx mariadb-server bind9 pdns-server pdns-backend-sqlite3 \
    ffmpeg blender
  touch "$DONE_DIR/eggie-gcp-packages.done"
fi

# --- Storage doctrine: Drive is the bulk store -------------------------------
# STORAGE (Professor doctrine): this twin's local disk is small (free-tier
# 30 GB). The VMs mount Google Drive via rclone — Drive holds the bulk
# (supply, assets, renders); the local disk holds the OS and the working
# set only. All movement is rclone sync / rsync — NEVER hand-upload
# (2026-12-15 doctrine).
#
# The mount unit + config live beside this script in the package:
#   rclone.conf.template          -> /home/eggie-admin/.config/rclone/rclone.conf
#   rclone-gdrive-mount.service   -> /etc/systemd/system/
# Mount point: /srv/luhm/supply  (the LuHm-Supply Drive folder, the single
# access point the workspace syncs through — canon, 2026-12-15).
#
# GATE: the rclone config carries NO token until the owner does the one-time
# Drive OAuth ON this node (`rclone config reconnect gdrive:`, signed in as
# the Professor). Until then the mount unit is installed but disabled, and
# first boot logs the named wall instead of failing.
install -d -o eggie-admin -g eggie-admin /srv/luhm/supply /home/eggie-admin/.config/rclone
if [ ! -f /home/eggie-admin/.config/rclone/rclone.conf ]; then
  sed 's/^# token =.*/## token = <FILLED ON THIS NODE BY THE OWNER — see README gate 5>/' \
    "$(dirname "$0")/rclone.conf.template" \
    > /home/eggie-admin/.config/rclone/rclone.conf 2>/dev/null || \
  cat > /home/eggie-admin/.config/rclone/rclone.conf <<'RCLONE_EOF'
[gdrive]
type = drive
scope = drive
## token = <FILLED ON THIS NODE BY THE OWNER — see README gate 5>
RCLONE_EOF
  chown eggie-admin:eggie-admin /home/eggie-admin/.config/rclone/rclone.conf
  chmod 600 /home/eggie-admin/.config/rclone/rclone.conf
fi
if [ -f "$(dirname "$0")/rclone-gdrive-mount.service" ]; then
  install -m 0644 "$(dirname "$0")/rclone-gdrive-mount.service" /etc/systemd/system/rclone-gdrive-mount.service
  systemctl daemon-reload || true
  if sudo -u eggie-admin rclone listremotes 2>/dev/null | grep -q '^gdrive:' \
     && sudo -u eggie-admin rclone lsd gdrive: >/dev/null 2>&1; then
    systemctl enable --now rclone-gdrive-mount.service || true
  else
    echo "eggie-gcp: Drive mount parked — rclone gdrive remote not yet authorized on this node (owner OAuth gate, README gate 5)." >&2
  fi
fi

# --- Hardening (same payload shape as Oracle eggie-hardening) ----------------
if [ ! -f "$DONE_DIR/eggie-hardening.done" ]; then
  ufw default deny incoming || true
  ufw default allow outgoing || true
  ufw allow 22/tcp || true
  for cidr in 173.245.48.0/20 103.21.244.0/22 103.22.200.0/22 103.31.4.0/22 141.101.64.0/18 108.162.192.0/18 190.93.240.0/20 188.114.96.0/20 197.234.240.0/22 198.41.128.0/17 162.158.0.0/15 104.16.0.0/13 104.24.0.0/14 172.64.0.0/13 131.0.72.0/22 2400:cb00::/32 2606:4700::/32 2803:f800::/32 2405:b500::/32 2405:8100::/32 2a06:98c0::/29 2c0f:f248::/32; do
    ufw allow from "$cidr" to any port 80,443 proto tcp || true
  done
  ufw --force enable || true

  mkdir -p /etc/ssh/sshd_config.d
  cat > /etc/ssh/sshd_config.d/99-eggie-hardening.conf <<'SSHD_EOF'
PermitRootLogin no
PasswordAuthentication no
PubkeyAuthentication yes
KbdInteractiveAuthentication no
X11Forwarding no
SSHD_EOF
  systemctl restart ssh || systemctl restart sshd || true

  systemctl enable --now fail2ban || true
  cat > /etc/apt/apt.conf.d/20auto-upgrades <<'APT_EOF'
APT::Periodic::Update-Package-Lists "1";
APT::Periodic::Unattended-Upgrade "1";
APT_EOF
  systemctl enable --now unattended-upgrades || true

  cat > /etc/sysctl.d/99-eggie-hardening.conf <<'SYS_EOF'
net.ipv4.conf.all.rp_filter = 1
net.ipv4.conf.all.accept_redirects = 0
net.ipv6.conf.all.accept_redirects = 0
net.ipv6.conf.all.disable_ipv6 = 0
net.ipv4.tcp_syncookies = 1
SYS_EOF
  sysctl --system >/dev/null || true

  # Identity key set (same as Oracle): a GPG signing key is born on the
  # iron — private half never leaves this VM; it signs manifests, not
  # secrets. Unattended, idempotent, non-fatal.
  if ! sudo -u eggie-admin HOME=/home/eggie-admin gpg --list-secret-keys eggie-admin@eggie-gcp >/dev/null 2>&1; then
    sudo -u eggie-admin HOME=/home/eggie-admin gpg --batch --pinentry-mode loopback --passphrase '' --quick-generate-key "Eggie GCP Twin <eggie-admin@eggie-gcp>" ed25519 sign 0 || true
  fi

  touch "$DONE_DIR/eggie-hardening.done"
  echo "eggie-gcp hardening: done $(date -u +%FT%TZ)"
fi

# --- Clone-and-align (same as Oracle eggie-clone; WARP first) ----------------
if [ ! -f "$DONE_DIR/eggie-clone.done" ]; then
  if ! command -v warp-cli >/dev/null 2>&1; then
    curl -fsSL https://pkg.cloudflareclient.com/pubkey.gpg | gpg --yes --dearmor --output /usr/share/keyrings/cloudflare-warp-archive-keyring.gpg || true
    WARP_SUITE="$(. /etc/os-release; echo "${VERSION_CODENAME:-noble}")"
    echo "deb [signed-by=/usr/share/keyrings/cloudflare-warp-archive-keyring.gpg] https://pkg.cloudflareclient.com/ ${WARP_SUITE} main" > /etc/apt/sources.list.d/cloudflare-client.list || true
    apt-get update || true
    if ! apt-cache show cloudflare-warp >/dev/null 2>&1 && [ "$WARP_SUITE" != "noble" ]; then
      echo "deb [signed-by=/usr/share/keyrings/cloudflare-warp-archive-keyring.gpg] https://pkg.cloudflareclient.com/ noble main" > /etc/apt/sources.list.d/cloudflare-client.list || true
      apt-get update || true
    fi
    apt-get install -y cloudflare-warp || true
  fi
  if command -v warp-cli >/dev/null 2>&1; then
    systemctl enable --now warp-svc || true
    sleep 3
    warp-cli --accept-tos registration new || true
    warp-cli mode warp || true
    warp-cli --accept-tos connect || true
    sleep 5
    echo "eggie-gcp clone: WARP status: $(warp-cli status 2>&1 | head -2)"
  else
    echo "eggie-gcp clone: WARP client not installed at first boot — named wall, verify over SSH" >&2
  fi

  REPO_URL="https://github.com/eggie-admin/LuHm-OS.git"
  DEST="/home/eggie-admin/LuHm-OS"
  if [ -d "$DEST/.git" ]; then
    sudo -u eggie-admin git -C "$DEST" pull --ff-only || true
  else
    sudo -u eggie-admin git clone "$REPO_URL" "$DEST" || true
  fi
  if [ -d "$DEST/host/mcp" ]; then
    sudo -u eggie-admin python3 -m venv "$DEST/host/mcp/.venv" || true
    sudo -u eggie-admin "$DEST/host/mcp/.venv/bin/pip" install -r "$DEST/host/mcp/requirements.txt" || true
    cat > /etc/systemd/system/luhm-mcp.service <<'MCP_EOF'
[Unit]
Description=LuHm MCP service (host/mcp from the LuHm-OS clone)
After=network-online.target
[Service]
Type=simple
User=eggie-admin
WorkingDirectory=/home/eggie-admin/LuHm-OS/host/mcp
ExecStart=/home/eggie-admin/LuHm-OS/host/mcp/.venv/bin/python luhmMcpServer.py
Restart=on-failure
[Install]
WantedBy=multi-user.target
MCP_EOF
    systemctl daemon-reload || true
    systemctl enable --now luhm-mcp.service || true
  fi
  touch "$DONE_DIR/eggie-clone.done"
  echo "eggie-gcp clone: done $(date -u +%FT%TZ)"
fi

# Port 53 belongs to bind9 (same call as Oracle). PowerDNS is installed
# but parked — two authoritative servers cannot hold one port, and the
# nameserver pick is the Professor's eye-call.
systemctl disable --now pdns || true

echo "eggie-gcp startup: state asserted $(date -u +%FT%TZ)"
