#!/usr/bin/env bash
# 05-sync — rsync this package to its on-box home ($PDS_HOME).
# Standing law: repositories move by rsync sync, never hand-upload.
# Excludes node_modules and .git — the PBX needs configs, schema,
# admin and audio, not the web experiments or repo internals.
set -euo pipefail
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# shellcheck source=lib/common.sh
. "$HERE/lib/common.sh"
resolve_src
need_root

if [ "$PDS_SRC" = "$PDS_HOME" ]; then
  log "sync: already running from $PDS_HOME — nothing to sync"
  install -d -m 755 "$PDS_HOME/messages" "$PDS_HOME/bin"
  exit 0
fi

log "sync: $PDS_SRC/ -> $PDS_HOME/"
install -d -m 755 "$PDS_HOME" "$PDS_HOME/messages" "$PDS_HOME/bin"
rsync -a --delete \
  --exclude 'node_modules/' \
  --exclude '.git/' \
  --exclude 'backbone/.git/' \
  "$PDS_SRC/" "$PDS_HOME/"
log "sync: done. Message recordings will land in $PDS_HOME/messages/"
