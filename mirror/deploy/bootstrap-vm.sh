#!/usr/bin/env bash
# LuHm Mirror — VM bootstrap: stand up a mirror node from scratch.
#
# Pattern (service-mirror architecture, 2026-12-30): the node is a VM
# CLONED from the GitHub workspace, SUPPLIED by Google Drive as the file
# server (pull-only sync, never hand-upload), and serves our own custom
# stream. The node is disposable: everything on it arrives from Git or
# the Drive supply, so rollback = stop the unit and throw the node away.
#
# Idempotent: safe to re-run. Clone becomes fast-forward pull, the unit
# is re-rendered and restarted, the supply is re-synced.
#
#   ./bootstrap-vm.sh
#
# Environment overrides (all optional):
#   MIRROR_BASE   base dir for the node        (default /srv/luhm)
#   MIRROR_UNIT   systemd flavor: auto|system|user   (default auto)
#
# Config comes from the node's mirror.env (created from
# config/mirror.env.example on first run; paths and ports only,
# no secrets ever — the rclone token is created on the node by the
# Professor's own sign-in, never stored in this repo).
set -euo pipefail

HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
BASE="${MIRROR_BASE:-/srv/luhm}"
UNIT_MODE="${MIRROR_UNIT:-auto}"
SRC="$BASE/src"
MIRROR_DIR="$SRC/Colossus/mirror"
ENV_FILE="$MIRROR_DIR/config/mirror.env"

echo "== LuHm Mirror bootstrap (base: $BASE) =="

# --- 1. Prerequisites: git + python3 -------------------------------------
if ! command -v git >/dev/null 2>&1 || ! command -v python3 >/dev/null 2>&1; then
  if command -v apt-get >/dev/null 2>&1; then
    SUDO=""
    [ "$(id -u)" -ne 0 ] && SUDO="sudo"
    $SUDO apt-get update -qq
    $SUDO apt-get install -y -qq git python3
  else
    echo "git and python3 are required and apt-get is unavailable." >&2
    exit 1
  fi
fi
PYTHON="$(command -v python3)"
echo "python3: $PYTHON ($("$PYTHON" --version 2>&1))"

# --- 2. Clone-or-update the GitHub workspace ------------------------------
"$HERE/clone-workspace.sh" "$BASE"

# --- 3. Node config (mirror.env) ------------------------------------------
if [ ! -f "$ENV_FILE" ]; then
  cp "$MIRROR_DIR/config/mirror.env.example" "$ENV_FILE"
  echo "Created $ENV_FILE from the example — edit ports/paths there."
fi
# Load node config (paths/ports only; the file carries no secrets).
set -a
# shellcheck disable=SC1090
. "$ENV_FILE"
set +a
PORT="${MIRROR_PORT:-8787}"
CONTENT_ROOT="${MIRROR_CONTENT_ROOT:-$SRC/Colossus/widgets}"
export MIRROR_SUPPLY_RSYNC="${MIRROR_SUPPLY_RSYNC:-}"

# --- 4. Drive supply (pull-only) -------------------------------------------
# A missing supply lane is a warning, not a failure: the node's one-time
# rclone sign-in is the Professor's step on the node, and the stream
# serves fine from the Git workspace alone until it is done.
if "$MIRROR_DIR/deploy/sync-drive.sh" "$BASE/supply"; then
  echo "Drive supply: synced."
else
  echo "WARNING: Drive supply not synced (no lane configured on this node" >&2
  echo "yet — see deploy/rclone.conf.template). Continuing without it." >&2
fi

# --- 5. systemd unit --------------------------------------------------------
case "$UNIT_MODE" in
  system|user) ;;
  auto)
    if [ "$(id -u)" -eq 0 ] || sudo -n true 2>/dev/null; then
      UNIT_MODE="system"
    else
      UNIT_MODE="user"
    fi
    ;;
  *) echo "MIRROR_UNIT must be auto, system or user." >&2; exit 1 ;;
esac

if [ "$UNIT_MODE" = "system" ]; then
  UNIT_DIR="/etc/systemd/system"
  WANTEDBY="multi-user.target"
  SYSTEMCTL="systemctl"
  [ "$(id -u)" -ne 0 ] && SYSTEMCTL="sudo systemctl"
else
  UNIT_DIR="$HOME/.config/systemd/user"
  WANTEDBY="default.target"
  SYSTEMCTL="systemctl --user"
fi
mkdir -p "$UNIT_DIR"

sed -e "s|__PYTHON__|$PYTHON|g" \
    -e "s|__BASE__|$BASE|g" \
    -e "s|__PORT__|$PORT|g" \
    -e "s|__CONTENT_ROOT__|$CONTENT_ROOT|g" \
    -e "s|__WANTEDBY__|$WANTEDBY|g" \
    "$HERE/mirror-stream.service.template" > "$UNIT_DIR/mirror-stream.service"
echo "Unit rendered: $UNIT_DIR/mirror-stream.service ($UNIT_MODE)"

# shellcheck disable=SC2086
$SYSTEMCTL daemon-reload
# shellcheck disable=SC2086
$SYSTEMCTL enable --now mirror-stream.service

if [ "$UNIT_MODE" = "user" ]; then
  echo "Note: a user unit stops at logout unless lingering is enabled:"
  echo "  sudo loginctl enable-linger $USER"
fi

# --- 6. Status summary -------------------------------------------------------
echo
echo "== Mirror node status =="
echo "Base:        $BASE"
echo "Workspace:   $SRC (Colossus @ $(git -C "$SRC/Colossus" rev-parse --short HEAD 2>/dev/null || echo '?'), LuHm-OS @ $(git -C "$SRC/LuHm-OS" rev-parse --short HEAD 2>/dev/null || echo '?'))"
echo "Supply:      $BASE/supply"
echo "Unit:        mirror-stream.service ($UNIT_MODE)"
# shellcheck disable=SC2086
$SYSTEMCTL --no-pager --lines=0 status mirror-stream.service 2>/dev/null | head -3 || true
if curl -fsS -o /dev/null "http://127.0.0.1:$PORT/"; then
  echo "Stream:      LIVE at http://127.0.0.1:$PORT/ (hub page answers)"
else
  echo "Stream:      unit started but the hub page did not answer on :$PORT" >&2
  echo "             — check: $SYSTEMCTL status mirror-stream.service" >&2
  exit 1
fi
echo "Rollback:    $SYSTEMCTL disable --now mirror-stream.service"
echo "             (the node is a clone — nothing else to undo)"
