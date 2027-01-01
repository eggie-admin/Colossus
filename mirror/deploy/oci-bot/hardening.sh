#!/bin/bash
# eggie-hardening — system hardening service payload (Geoffrey, Dec 24 2026:
# "after you log in and you put the token in, then you do the system
# hardening service that every bot has"). Runs once at first boot via the
# eggie-hardening systemd service installed by cloud-init; also runnable
# by hand over SSH. Idempotent.
set -euo pipefail
export DEBIAN_FRONTEND=noninteractive

# Firewall: deny in, allow out. SSH direct (Geoffrey's terminal route).
# Web ports accept ONLY Cloudflare edge ranges — canon: nothing public
# without Cloudflare in front (fleet audit fix, 2026-12-25).
ufw default deny incoming
ufw default allow outgoing
ufw allow 22/tcp
for cidr in 173.245.48.0/20 103.21.244.0/22 103.22.200.0/22 103.31.4.0/22 141.101.64.0/18 108.162.192.0/18 190.93.240.0/20 188.114.96.0/20 197.234.240.0/22 198.41.128.0/17 162.158.0.0/15 104.16.0.0/13 104.24.0.0/14 172.64.0.0/13 131.0.72.0/22 2400:cb00::/32 2606:4700::/32 2803:f800::/32 2405:b500::/32 2405:8100::/32 2a06:98c0::/29 2c0f:f248::/32; do
  ufw allow from "$cidr" to any port 80,443 proto tcp
done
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
net.ipv6.conf.all.disable_ipv6 = 0
net.ipv6.conf.all.accept_ra = 1
net.ipv4.tcp_syncookies = 1
SYS_EOF
sysctl --system >/dev/null || true

# Identity key set (DESIGN.md "The package"): a GPG signing key
# is born on the iron — the private half never leaves this VM;
# the public half gets published from the VM when the cockpit
# pipeline step is ordered. Unattended (batch, no passphrase: it
# signs manifests, not secrets — secrets stay in the vault by
# canon). TLS / Let's Encrypt certs land post-launch with the
# Cloudflare step, not here. Idempotent; non-fatal.
if ! sudo -u eggie-admin HOME=/home/eggie-admin gpg --list-secret-keys eggie-admin@eggie-oracle >/dev/null 2>&1; then
  sudo -u eggie-admin HOME=/home/eggie-admin gpg --batch --pinentry-mode loopback --passphrase '' --quick-generate-key "Eggie Oracle VM <eggie-admin@eggie-oracle>" ed25519 sign 0 || true
fi

touch /var/lib/eggie-hardening.done
echo "eggie-hardening: done $(date -u +%FT%TZ)"
