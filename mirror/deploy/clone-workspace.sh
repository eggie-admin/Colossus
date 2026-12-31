#!/usr/bin/env bash
# LuHm Mirror — clone/update the workspace onto a mirror node.
#
# The node is a CLONE of the GitHub workspace: Git is the source of truth,
# the Git terminal is the control plane. This script is idempotent:
# first run clones, later runs fast-forward.
#
#   ./clone-workspace.sh [base-dir]        (default /srv/luhm)
set -euo pipefail

BASE="${1:-/srv/luhm}"
SRC="$BASE/src"
mkdir -p "$SRC"

clone_or_update() {
  local repo="$1" dest="$2"
  if [ -d "$dest/.git" ]; then
    git -C "$dest" pull --ff-only
  else
    git clone "https://github.com/eggie-admin/$repo.git" "$dest"
  fi
}

# The workspace: Colossus carries the shell source, the toys, the proofs,
# and this mirror package itself. LuHm-OS is the wider OS tree.
clone_or_update Colossus "$SRC/Colossus"
clone_or_update LuHm-OS  "$SRC/LuHm-OS"

echo "Workspace cloned at $SRC — stream content: $SRC/Colossus/widgets"
