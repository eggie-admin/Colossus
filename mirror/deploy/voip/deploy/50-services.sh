#!/usr/bin/env bash
# 50-services — enable + start the two services, in dependency
# order (the store before the PBX that reads it). Enabling is
# declarative: systemd owns them from here; no cron babysitting
# (standing method step 4).
set -euo pipefail
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# shellcheck source=lib/common.sh
. "$HERE/lib/common.sh"
need_root

log "services: mariadb"
systemctl enable --now mariadb

log "services: asterisk"
systemctl enable asterisk
# restart (not just start) so a re-run of the ladder converges the
# running PBX onto the staged configs — idempotent by intent.
systemctl restart asterisk

sleep 2
systemctl is-active --quiet mariadb  || die "mariadb is not active after rung 50"
systemctl is-active --quiet asterisk || die "asterisk is not active after rung 50"
log "services: both active. Run rung 90 for the full readback."
