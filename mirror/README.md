# LuHm Mirror — the service mirror, first brick

*Staged package, Wed Dec 30, 2026 (witching hour). Built by the Oni lane under Lum's orchestration.*

## What this is

The service-mirror architecture (shell doctrine, AGENTS.md 2026-12-30):
the proprietary app provides its services from Meta's side; **we provide
the same services from our side** —

- a **VM cloned from the GitHub workspace** (Git is the source of truth),
- **supplied by Google Drive as the file server** feeding that workspace
  (one supply folder, sync only — never hand-upload),
- worked by Lum through **Git terminal commands (or the bot)**,
- and the app experience switched over to **our own custom streams**,
  unified with what's already in the app. The default harness is hidden
  underneath, switched on only when needed — nothing is deleted.

## What's in the package

| Piece | Path | State |
|---|---|---|
| Custom stream server (Python, stdlib only) | `service/stream_server.py` | **Verified locally Dec 30**: hub page, shim injection, toy serving, 404s all pass |
| Workspace clone/update script | `deploy/clone-workspace.sh` | Written, idempotent clone-or-pull |
| Drive supply sync (rclone/rsync, pull-only) | `deploy/sync-drive.sh` | Written; needs the node's one-time rclone sign-in |
| rclone remote template (no secrets) | `deploy/rclone.conf.template` | Template only — token is created on the node |
| Node layout + bring-up | `deploy/node-layout.md` | Written |
| Config example | `config/mirror.env.example` | Paths/ports only |
| VM bootstrap (one-command bring-up) | `deploy/bootstrap-vm.sh` | Written Dec 30; idempotent, `bash -n` clean; renders + enables the stream unit, prints status |
| systemd unit template | `deploy/mirror-stream.service.template` | Written Dec 30; rendered by the bootstrap (system or user unit) |
| Pi bootstrap | `deploy/pi-bootstrap.sh` | Written Dec 30; same flow, `~/luhm` base + user unit deltas |
| One-lane service inventory + lane map | `deploy/ONE-LANE-INVENTORY.md` | Written Dec 30 (one-lane alignment): every connector/wallet classed A/B/C/D, wallet boundary, FQDN map |
| One-lane runbook | `deploy/ONE-LANE-RUNBOOK.md` | Written Dec 30: onboarding, secret-store custody (pointers only), egress rules, private/public split |
| Reverse proxy — NGINX (primary, encapsulated web server; certbot signs off at NGINX) | `deploy/nginx-lane.conf.template` | Written Dec 30; promoted to primary in the stack-completion pass; static-checked (no nginx binary in sandbox — validate on node at deploy) |
| Reverse proxy — Caddy (alternative, retained) | `deploy/Caddyfile.template` | Written Dec 30; demoted to documented alternative in the stack-completion pass |
| Lane bootstrap — enterprise, through NPM (`npm run deploy:bootstrap`) | `deploy/bootstrap-lane.sh` + `package.json` deploy:* scripts | Written Dec 30 (stack completion): packages → certbot → NGINX render → MariaDB sealed step → workspace clone + stream |
| MariaDB — strict SQL (drop-in + sealed install/hardening step) | `deploy/mariadb-lane.cnf.template`, `deploy/install-mariadb.sh`, `deploy/mysql-hardening-playbook.yml` | Written Dec 30 (stack completion): loopback-only strict MariaDB; hardening = DevSec mysql_hardening role from our fork (eggie-admin/ansible-collection-hardening) |
| FQDN showcase (static embed page + notes) | `deploy/showcase/index.html` + `deploy/showcase/README.md` | Written Dec 30 (stack completion): latest Spotify / Instagram / art embeds, percent layout, house style |
| JS tooling manifest (npm) | `package.json` + `package-lock.json` | Written Dec 30 (netplan/npm/TTL close-out): structure + scripts only, zero dependencies; lockfile generated offline, nothing pulled |
| TTL law | `deploy/ONE-LANE-RUNBOOK.md` § "Time-to-live law" + header directives in both proxy templates | Written Dec 30: cache/session/token/signed-link/DNS TTL defaults, aligned to the ECDSA tier doc's TTL discipline |

The stream serves the sealed widget toys from this repo's `widgets/`
(dice, task list, task list mini) behind a small hub page, and injects the
`hatchWidget` bridge contract as a localStorage shim — the same socket the
LuHm Shell APK uses — so **no sealed toy file is modified**.

## Honest status

- **STAGED, NOT DEPLOYED.** This package has not been installed on the Pi
  or any VM. The stream server is verified only on this workstation.
- **Pi path: blocked on reachability, not on the package.** This VM has
  no route to the home LAN (Tailscale dormant, not joined) and the Pi's
  SSH user/hostname are deliberately unrecorded deploy-time facts — so
  the Pi cannot be staged from here until one route exists (join a node
  to the tailnet, run from a machine on the Canton LAN, or on-site
  hands). `deploy/pi-bootstrap.sh` is ready for that day.
- **Oracle leg: RED-gated.** No Oracle VMs exist until the Professor pastes
  the Oracle console API key (his hand only). Not attempted here.
- **Drive lane:** no rclone remote exists in this workstation's config;
  the remote is created on the node, signed in by the Professor there.
- **Generation lane:** see `../proofs/proof-2026-12-30-witching-hour-supreme-witch.md`
  for the AI Horde reachability check, and [`generation/`](generation/)
  for the staged own-lane generation package (own-worker Horde runbook,
  self-host ComfyUI + SwarmUI skeleton, model manifest, dry-run-only PoC
  client — nothing run, nothing generated).
