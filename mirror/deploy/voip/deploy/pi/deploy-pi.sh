#!/usr/bin/env bash
# deploy-pi.sh — the Pi-first variant. The Pi (Canton, always on,
# Debian ARM64) is the answering system's FIRST live home
# (ANSWERING-LUM.md); the whole package later rsyncs Pi -> VM.
#
# Differences from a VM run, and only these:
#   * Lane defaults to studios — the Pi is the house seat.
#   * Rung 20 (netplan) is SKIPPED: the Pi's network is the home
#     LAN's business (DHCP from the router). Pass --with-netplan
#     only if this Pi actually runs netplan.
#   * Everything else — packages, store, PBX, services, readback —
#     is the same ladder. ARM end to end is the alignment doctrine;
#     the package names are identical on Debian.
#
# Usage (ON the Pi, or on any host that can reach it — see
# deploy/pi/README.md for exactly what reachability means):
#   sudo ./deploy-pi.sh [--with-netplan] [--from NN | --only NN]
set -euo pipefail
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
exec bash "$HERE/../deploy.sh" --pi "$@"
