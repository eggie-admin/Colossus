#!/usr/bin/env bash
# LuHm Mirror — pull the Drive supply into the node's local supply shelf.
#
# Doctrine: repos and supply move by rsync/rclone SYNC, never hand-upload
# (2026-12-15). This script only ever pulls DOWN from the Drive supply
# folder into the node; nothing on the node is pushed back by hand.
#
# Two lanes, same shape:
#   A) rclone  — Drive as a remote (config from rclone.conf.template,
#                authenticated ON the node by the Professor's own Google
#                sign-in; no token is stored in this repo, ever).
#   B) rsync   — if the supply folder is mounted or reachable over SSH.
#
#   ./sync-drive.sh [supply-dir]           (default /srv/luhm/supply)
set -euo pipefail

SUPPLY="${1:-/srv/luhm/supply}"
mkdir -p "$SUPPLY"

if command -v rclone >/dev/null 2>&1 && rclone listremotes 2>/dev/null | grep -q '^gdrive:'; then
  # Drive folder of record is the single access point (canon, 2026-12-15).
  rclone sync gdrive:LuHm-Supply "$SUPPLY" --transfers 4 --checkers 8
  echo "Supply synced via rclone -> $SUPPLY"
elif [ -n "${MIRROR_SUPPLY_RSYNC:-}" ]; then
  rsync -az --delete "$MIRROR_SUPPLY_RSYNC" "$SUPPLY/"
  echo "Supply synced via rsync -> $SUPPLY"
else
  echo "No supply lane configured: set up the rclone gdrive remote on this" >&2
  echo "node (see rclone.conf.template) or set MIRROR_SUPPLY_RSYNC." >&2
  exit 1
fi
