# Headless Spells — the services, mimicked from GitHub

*Wed Dec 30, 2026 ~23:00 EST. Blue Mage hunt, Geoffrey's order: "find
GitHub spells to mimic the services from a headless approach from the
Oracle VM and our GitHub workspace." Companion to
[`ONE-LANE-INVENTORY.md`](ONE-LANE-INVENTORY.md) (the services) and
[`ONE-LANE-RUNBOOK.md`](ONE-LANE-RUNBOOK.md) (how the lane runs).
Proof: [`proof-2026-12-30-headless-spells.md`](../../proofs/proof-2026-12-30-headless-spells.md).*

## The rule

Every service the lane needs is a **spell learned from the community**:
an open-source, self-hostable, headless project, **forked to
`eggie-admin`** (vendor rule — `gh repo fork`, verified `isFork=true`),
licence read before adoption, run on the VM as a **systemd daemon**
(summon = daemons), and driven from the GitHub workspace: config
lives in this repo, the fork pins the version, the lane's bootstrap
deploys it. Hosted SaaS is disqualified by the self-host doctrine —
own iron only. Forks are versioning/pinning shelves; deployment is
from distro packages or upstream releases, mutated to canon as the
Blue Mage model requires.

## The map

| # | Service (lane surface) | Spell (upstream) | Our fork | Licence | Daemon on the VM | Headless run model |
|---|---|---|---|---|---|---|
| 1 | **Streaming** (`stream.` → media plumbing under the mirror hub) | `bluenviron/mediamtx` — 21,048★, MIT, pushed 2026-12-30 | [eggie-admin/mediamtx](https://github.com/eggie-admin/mediamtx) | MIT | `mediamtx.service` | Single static binary, no UI, no accounts: RTSP/RTMP/HLS/WebRTC/SRT ingest + fan-out, YAML config. Takes over the media plumbing beneath the mirror stream hub (`mirror/service/stream_server.py` stays the control face); the hub's toy assets keep their TTL law. |
| 2 | **Generation dispatch** (`gen.` / `genapi.`) | `mcmonkeyprojects/SwarmUI` — 4,939★, MIT + `Comfy-Org/ComfyUI` — 154,016★, GPL-3.0 | [eggie-admin/SwarmUI](https://github.com/eggie-admin/SwarmUI) · [eggie-admin/ComfyUI](https://github.com/eggie-admin/ComfyUI) | MIT / **GPL-3.0** ⚠️ | `swarmui.service` (:7801) · `comfyui.service` (:8188) | Already chosen in the own-lane prep (`mirror/generation/`); this hunt only verified repos and closed the fork gap — both were unforked until tonight. SwarmUI is the human front door; ComfyUI runs headless (`--listen 127.0.0.1`), dispatcher-only per the runbook. |
| 3 | **Watch terminal** (`term.`) | `tsl0922/ttyd` — 12,769★, MIT | [eggie-admin/ttyd](https://github.com/eggie-admin/ttyd) | MIT | `ttyd-watch.service` (+ `ttyd-watch-ttl.timer`) | Already the staged choice (templates in this folder); fork gap closed tonight. Loopback-only, `--readonly`, `tmux attach-session -r -t lum` — the Professor watches, never types. |
| 4 | **Voice / TTS serving** (the voice the VoIP lane and read-back speak with) | `QwenAudio/CosyVoice` — 25,084★, Apache-2.0 · `QwenLM/Qwen3-TTS` — 15,624★, Apache-2.0 · `RVC-Boss/GPT-SoVITS` — MIT | [eggie-admin/CosyVoice](https://github.com/eggie-admin/CosyVoice) ✓ pre-existing · [eggie-admin/Qwen3-TTS](https://github.com/eggie-admin/Qwen3-TTS) (forked tonight) · [eggie-admin/GPT-SoVITS](https://github.com/eggie-admin/GPT-SoVITS) ✓ pre-existing | Apache-2.0 / Apache-2.0 / MIT | `cosyvoice.service` · `gpt-sovits.service` | The engines ship their own API-server modes — no wrapper hunt needed: CosyVoice serves headless via its bundled FastAPI runtime (`runtime/python/fastapi/server.py`), GPT-SoVITS via `api_v2.py`. Qwen3-TTS (voice design + fastest claimed streaming) completes the trio. Streaming glue is `KoljaB/RealtimeTTS` (Apache-2.0), forked Dec 24 ✓ — a library inside the serving process, not a daemon of its own. Voice stack of record: `~/workspace/research_notes/github-anime-voice-spells-20261225-0255/report.md`. |
| 5 | **VoIP / PBX** (the phone system, `~/workspace/voip/`) | `asterisk/asterisk` — 3,798★, GPL-2.0 family | [eggie-admin/asterisk](https://github.com/eggie-admin/asterisk) | **GPL-2.0** ⚠️ | `asterisk.service` | The staged package's SIP/PBX layer (pjsip + dialplan in `~/workspace/voip/asterisk/`). Deploys from the distro package per the deploy ladder; the fork is the vendor-rule pin. Linphone is the client on his devices — not a VM daemon, nothing to fork for the node. **Per the VPN fabric ruling (Dec 30, 2026 ~23:34), Asterisk and the phones ride the VPN — SIP/RTP stay inside the fabric, and no SIP ports are opened on the home router, ever. See [`VPN-FABRIC.md`](VPN-FABRIC.md).** |
| 6 | **Reverse proxy** | NGINX (distro) | — | BSD-2 (distro) | `nginx.service` | Distro-native; no hunt. Config is ours: `nginx-lane.conf.template` in this folder. |
| 7 | **Strict SQL** | MariaDB (distro) | — | GPL-2.0 (distro) | `mariadb.service` | Distro-native; no hunt. Hardened by the DevSec role from our fork (`eggie-admin/ansible-collection-hardening`), sealed step `install-mariadb.sh`. |
| 8 | **Certificates** | certbot (distro) | — | Apache-2.0 (distro) | `certbot.timer` | Distro-native; no hunt. Signs off at NGINX per the template header; Let's Encrypt only. |
| 9 | **VM backend manager** (`admin.` → the website that runs the node's back end) | Webmin (vendor apt repo — `download.webmin.com/download/repository`) | — (apt-shaped vendor case, no GitHub fork) | GPL-3.0 family | `webmin.service` (miniserv) | **Adopted Dec 30, 2026 ~23:08 (PROPOSED).** Miniserv binds **127.0.0.1:10000 only**, its own TLS off; **NGINX fronts it** on the gated `admin.` vhost (source range + basic auth + no-store, certbot TLS at NGINX) — his experience: replacing miniserv outright worked worse than miniserv and the front server working together. Manages MariaDB / Python / uv / Gradle once the VM stands. Bring-up: runbook, "Webmin bring-up". |
| 10 | **VPN tunnels** (the fabric's open-protocol links) | OpenVPN (distro) — named by the Professor for the comms stack, Dec 31, 2026 ~00:00 | — | GPL-2.0 (distro) | `openvpn.service` | **Added Dec 31, 2026** (comms-stack consolidation, `VPN-FABRIC.md`). Distro-native; no hunt. WireGuard stands beside it in the fabric ruling — OpenVPN is the member he named when the whole pipeline was spoken. Tunnels under our own keys; binds inside the fabric addressing (`10.77.0.0/24`). |
| 11 | **TLS / crypto plumbing** | OpenSSL (distro) | — | Apache-2.0 (distro) | — (library + toolkit, no daemon) | **Added Dec 31, 2026** for completeness: the plumbing under certbot + NGINX, and the `openssl` CLI the bootstrap already uses (basic-auth hash, `bootstrap-lane.sh`). Not a spell to summon — the ground the TLS spells stand on. |
| 12 | **File movement (service accounts)** | SFTP — the SSH service's file subsystem (distro OpenSSH) | — | BSD-style (distro) | — (subsystem of the node's SSH service, no separate unit) | **Added Dec 31, 2026.** Named for the service accounts that need a shell-shaped door. The sync doctrine governs first and is unchanged: repositories and bulk movement move by **rsync/rclone, never hand-upload** — SFTP is a named surface, not a replacement road. |

## Runner-ups and honest notes

- **Streaming runner-up:** `owncast/owncast` (11,796★, MIT) — a
  complete live-stream *platform* (player page, chat, federation).
  Saner as a public class-C surface than as private-lane plumbing;
  not forked, because mediamtx is the headless-pure infrastructure
  spell and one streaming spell is the canon shape. `ossrs/srs`
  (29,547★, MIT) is the heavier origin/edge cluster — more daemon
  than this lane needs.
- **Licence flags (read, not discovered later):**
  - **ComfyUI is GPL-3.0.** Self-hosting it as a private network
    service is ordinary GPL use (GPL has no network clause — that is
    AGPL); the obligation bites only if a *modified* ComfyUI is ever
    distributed, which the lane never does. Model weights carry
    their own licences — already governed by
    `mirror/generation/models/manifest.yaml`.
  - **Asterisk is GPL-2.0** (the GitHub API reports its composite
    licence as NOASSERTION; the project's licence of record is
    GPLv2 with exceptions for bundled components). Same posture:
    run it, don't redistribute a modified PBX. The configs we ship
    are ours.
  - Everything else taken tonight is MIT or Apache-2.0 — no
    commercial-use traps.
- **Qwen3-TTS activity note:** the repo's default branch shows no
  push since 2026-03-17 on tonight's API read — quiet, not archived.
  It is the third voice spell, not the primary; CosyVoice (pushed
  2026-12-11) carries the production recommendation in the voice
  report, so the quiet branch is a watch item, not a blocker.
- **No honest gaps.** Every hunted service has a sane headless
  spell, forked and verified. The one thing deliberately *not*
  forked is Owncast, for the reason above — a choice, not a gap.

## How the workspace drives them

1. **Config in repo:** lane configs live here (`mirror/deploy/`) and
   in `mirror/generation/`; daemon units render from the templates
   in this folder at bootstrap.
2. **Fork pins the spell:** the `eggie-admin` fork is the version
   shelf. Updates enter by syncing the fork, never by a node pulling
   upstream directly — the workspace is the control plane (Git is
   truth, Drive is the supply server).
3. **Bootstrap deploys:** `npm run deploy:bootstrap` (runbook order)
   installs distro packages / upstream releases at the fork-pinned
   versions, renders units, enables daemons. Generation follows its
   own package behind `gen.` / `genapi.`.
4. **Summon check:** a service counts as *in place* when its daemon
   answers on loopback behind the proxy — the daemon inventory is
   the altar inventory.

*Count annotation, Dec 30, 2026 ~23:08: the altar-prep inventory
(proof-2026-12-30-altar-prep.md) counted **12 units** (10 services +
2 timers). Webmin's adoption adds `webmin.service` (miniserv) as an
eleventh service — the summon list now stands at **13 units**
(11 services + 2 timers). The altar-prep proof's count stands as
written for its moment; this note is the delta, not a rewrite.*

*Comms-stack annotation, Dec 31, 2026 ~00:00: rows 10–12 added by
the Professor's whole-pipeline consolidation (see `VPN-FABRIC.md`,
"Comms stack — the whole pipeline"). OpenVPN adds `openvpn.service`
to the summon list — **14 units** (12 services + 2 timers) when the
fabric builds. OpenSSL is plumbing (no unit) and SFTP is a subsystem
of the node's SSH service (no separate unit), so neither moves the
count. As with the note above: a dated delta, not a rewrite of any
earlier count.*
