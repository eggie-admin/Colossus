#!/bin/bash
# eggie-hardening — system hardening service payload (Geoffrey, Dec 24 2026:
# "after you log in and you put the token in, then you do the system
# hardening service that every bot has"). Runs once at first boot via the
# eggie-hardening systemd service installed by cloud-init; also runnable
# by hand over SSH. Idempotent.
set -euo pipefail
export DEBIAN_FRONTEND=noninteractive

# Firewall: deny in, allow out, SSH + web only
ufw default deny incoming
ufw default allow outgoing
ufw allow 22/tcp
ufw allow 80/tcp
ufw allow 443/tcp
ufw --force enable

# SSH: key-only, no root, no passwords
mkdir -p /etc/ssh/sshd_config.d
cat > /etc/ssh/sshd_config.d/99-eggie-hardening.conf <<'SSHD_EOF'
PermitRootLogin no
PasswordAuthentication no
PubkeyAuthentication yes
KbdInteractiveAuthentication no
X11Forwarding no
SSHD_EOF
systemctl restart ssh || systemctl restart sshd || true

# Intrusion + patch hygiene
systemctl enable --now fail2ban || true
cat > /etc/apt/apt.conf.d/20auto-upgrades <<'APT_EOF'
APT::Periodic::Update-Package-Lists "1";
APT::Periodic::Unattended-Upgrade "1";
APT_EOF
systemctl enable --now unattended-upgrades || true

# Kernel network basics
cat > /etc/sysctl.d/99-eggie-hardening.conf <<'SYS_EOF'
net.ipv4.conf.all.rp_filter = 1
net.ipv4.conf.all.accept_redirects = 0
net.ipv6.conf.all.accept_redirects = 0
net.ipv4.tcp_syncookies = 1
SYS_EOF
sysctl --system >/dev/null || true

touch /var/lib/eggie-hardening.done
echo "eggie-hardening: done $(date -u +%FT%TZ)"
