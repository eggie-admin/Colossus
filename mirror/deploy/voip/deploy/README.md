# Deploy — the phone system, staged to the last terminal inch

Pirate Daddy Studios phone system · deploy ladder · Dec 27, 2026
Design of record: `../ANSWERING-LUM.md`. Status of record:
`../BUILD-STATUS.md`, section "Deployment staging".

## What this is

An idempotent, numbered ladder that takes a fresh canon host —
an Ubuntu 26 VM (Studios / Film / third) or the Debian ARM64
Raspberry Pi — from zero to a running, read-back phone system.
Geoffrey's standing method, applied: vendor/canon files first,
filled to canon; numbered ladder (later numbers win — the
numbering is the config's time to live); declarative convergence,
**no cron jobs babysitting anything**; secrets from the
environment only, never in this repo.

## The ladder

| Rung | File | Job |
|---|---|---|
| 00 | `00-preflight.sh` | Read-only: host shape, package contents, env presence (names only) |
| 05 | `05-sync.sh` | rsync the package to `/opt/pds-voip` (sync law — never hand-upload) |
| 10 | `10-packages.sh` | apt: asterisk, mariadb-server, python3 + pymysql, netplan.io, iproute2, ffmpeg, rsync — installed, then asserted via `dpkg -s` |
| 20 | `20-netplan.sh` | The Net Plan ladder for this lane (00 + 50 + the lane's one 60- file); **validate-only by default**, apply is a separate deliberate act |
| 30 | `30-database.sh` | MariaDB store from `login-system/schema.sql`; app user + DSN from environment (deploy-only `admin.env`, mode 600) |
| 40 | `40-asterisk.sh` | PBX configs; deploy-only `pjsip.local.conf` (mode 600) from environment; greeting mp3 → 8 kHz wav; Rung 1 worker stub |
| 50 | `50-services.sh` | `systemctl enable` + start: mariadb, then asterisk |
| 90 | `90-readback.sh` | **Read back** the real state — services, tables, endpoints, registration — and print it. Read-only |

## Run it

```sh
# on the target host, package synced to /opt/pds-voip:
set -a; . /root/.pds-vault-env; set +a     # secret NAMES per deploy/lanes/<lane>/lane.env.example
sudo ./deploy/deploy.sh --lane studios    # or: film | third
sudo ./deploy/pi/deploy-pi.sh             # the Pi: studios seat, netplan rung skipped
```

Re-running the ladder is the convergence path — every rung is
idempotent, and rung 90's output is the state of record after any
run. `--from NN` / `--only NN` run part of the ladder.

## Honesty rules built into the ladder

- A file still carrying **CANON-FILL** placeholders stops its rung
  (override: `PDS_ALLOW_PLACEHOLDERS=1`, with loud warnings) —
  placeholders never silently become production values.
- Missing secrets never stop the *staging*: the affected piece
  stages incomplete (comment-only `pjsip.local.conf`, unrouted
  Film door) and the readback **shows** it. Staged is never
  reported as live.
- The Film door stays unrouted and the third lane stays unnamed
  until Geoffrey lands those calls. The ladder does not make them
  for him.
