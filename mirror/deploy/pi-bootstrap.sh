#!/usr/bin/env bash
# LuHm Mirror — Raspberry Pi bootstrap.
#
# The Pi runs the SAME flow as a VM (bootstrap-vm.sh); only the deltas
# below differ on Raspberry Pi OS, so this wrapper sets them and hands
# off. Run it ON the Pi:
#
#   ./pi-bootstrap.sh
#
# Deltas vs. a cloud VM:
#   1. Base dir defaults to ~/luhm instead of /srv/luhm — no sudo-owned
#      tree on the Pi's SD card; everything lives in the pi user's home.
#   2. The stream runs as a systemd USER unit (no root service on the
#      home box). bootstrap-vm.sh prints the one `loginctl
#      enable-linger` line needed for it to survive logout — that one
#      command is a one-time on-the-box act.
#   3. Supply sync stays pull-only and infrequent by design: rclone sync
#      writes to the SD card, so the Drive shelf is pulled on bootstrap
#      and on demand, never on a tight loop.
#
# Preconditions (one-time, on the box): SSH enabled (Raspberry Pi Imager
# setting or raspi-config) if Lum is driving remotely; git + python3
# come from apt via bootstrap-vm.sh if missing.
set -euo pipefail

HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

export MIRROR_BASE="${MIRROR_BASE:-$HOME/luhm}"
export MIRROR_UNIT="user"

echo "== LuHm Mirror — Pi bootstrap (base: $MIRROR_BASE, user unit) =="
exec "$HERE/bootstrap-vm.sh"
