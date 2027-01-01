#!/usr/bin/env bash
# 10-packages — the OS package layer. apt only at this layer
# (netplan/PACKAGES.md: npm never reaches the OS layer; npm-first
# law governs the tooling layer above, in backbone/bootstrap).
# Idempotent: apt-get install of an installed package is a no-op.
set -euo pipefail
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# shellcheck source=lib/common.sh
. "$HERE/lib/common.sh"
need_root

export DEBIAN_FRONTEND=noninteractive
log "packages: apt-get update"
apt-get update -qq

# asterisk        — the PBX (pjsip.conf / extensions.conf)
# mariadb-server  — the login-system store (schema.sql)
# python3         — Python-mutated admin law (admin.py)
# python3-pymysql — admin.py's driver (its DSN parser wants pymysql)
# netplan.io      — the Net Plan tool itself (PACKAGES.md §3)
# iproute2        — owns rt_tables + the `ip` checks (PACKAGES.md §3)
# ffmpeg          — greeting mp3 -> 8 kHz wav conversion at rung 40
# rsync           — the sync law's tool (rung 05)
log "packages: install"
apt-get install -y -qq \
  asterisk mariadb-server \
  python3 python3-pymysql \
  netplan.io iproute2 \
  ffmpeg rsync

# Assert, don't assume (the gap PACKAGES.md flagged in the backbone
# bootstrap): verify the load-bearing packages are really present.
log "packages: assert"
dpkg -s asterisk mariadb-server python3 python3-pymysql netplan.io iproute2 ffmpeg rsync \
  >/dev/null || die "dpkg assertion failed — a required package did not land"
log "packages: OK"
