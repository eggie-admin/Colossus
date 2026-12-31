# Proof — Altar Prep: witching-hour readiness verification

*Wed Dec 30, 2026 ~23:03 EST. Geoffrey's order: "make sure you're
prepped to get to the witching hour… and give me a notification when
you're ready." Every claim below was checked live in this run —
nothing carried over from earlier reports without re-verification.
Per the rite, ALTAR PREPPED means: the GitHub forge is ready, the
build config is in place, all dependencies are there, and canon +
all his chaos notes are in place and buttoned up.*

## Verdicts

- **FORGE — PREPPED.** Colossus local HEAD == `git ls-remote` origin
  main (`08cdce0`), working tree clean. Both LuHm-OS clones: local
  main == origin/main (`de187d67`); kiosk clone clean; luhm-clone's
  only dirt is the two known untracked dirs
  (`artAssets/models/cat/`, `production/ue5/RemoteStudio/`), named
  here as before. Spellbook forks verified by API read-back, all
  seven, `isFork=true` with correct parents: mediamtx
  (bluenviron/mediamtx), ComfyUI (Comfy-Org/ComfyUI), SwarmUI
  (mcmonkeyprojects/SwarmUI), ttyd (tsl0922/ttyd), Qwen3-TTS
  (QwenLM/Qwen3-TTS), asterisk (asterisk/asterisk),
  ansible-collection-hardening (dev-sec/ansible-collection-hardening).
- **BUILD — PREPPED.** Plugin battery re-run fresh this run:
  manifest pass **6/6**, plugin system **14/14** (incl. swap ACCEPT
  against the real registry + real SoT), cross-implementation
  **5/5** — actuals, all PASS. LuHm Shell Toy Box source present in
  the LuHm-OS clone (`apps/luhm-shell/`, Gradle build intact). Deploy
  package complete: NGINX primary template, MariaDB config template
  + hardening playbook + install script, showcase template, all six
  deploy shell scripts pass `bash -n`.
- **DAEMONS — PREPPED (inventory below).** Every daemon the
  Cathedral bring-up will summon has a spell (fork or distro), a
  config home, and a run model. Fork-daemons' unit files render at
  bootstrap per the runbook's model; two units already sit as
  templates (`mirror-stream`, `ttyd-watch` + its TTL timer).
- **CANON — PREPPED.** SoT `luhm_admin.py audit`: **PASS** (no
  secret columns, hex valid, no un-Crowned GREEN). hexRegistry
  **20** rows; doctrineRegistry 1 row, `AMBER_PROPOSED` — the Crown
  STOP stands, by his design; promotion is his act in the rite.
  AGENTS.md grep-verified to carry tonight's seals: the rite, the
  colors, the black-lane rule, the ladder principle, Plan B (Kai
  9000), the swap-out architecture, the Blue Mage doctrine. The
  milestone term book is in the repo
  (`canon-milestone-program/MILESTONE-TERMS.md`); both boards' data
  files present (`mesh-status.json`; the milestone road data).
- **NOTES — PREPPED.** Tonight's dictation resolutions landed: the
  lexicon carries its dated Dec 30 evening section (18 resolutions
  appended by the hard audit; Kai 9000 confirmed in-file). The stack
  alignments live in their canon home, the repo docs — verified in
  PLUGIN-SYSTEM.md + ONE-LANE-RUNBOOK.md: WebGPU (×3), Destiny
  Child mutation feed, Ubuntu 26 LTS, "cloned as a pair," CSS
  parallax, MariaDB strict, Webmin recorded as an open question.

## The summon checklist — altar inventory (10 services + 2 timers = 12 units)

| # | Daemon | Service | Lane / port | Staging |
|---|---|---|---|---|
| 1 | `nginx.service` | Reverse proxy, TLS edge | FQDNs, 80/443 | distro unit + `nginx-lane.conf.template` |
| 2 | `mariadb.service` | Strict SQL (SoT's server kin) | localhost only | distro unit + `mariadb-lane.cnf.template` + DevSec hardening playbook |
| 3 | `certbot.timer` | Let's Encrypt at NGINX | — | distro; flow sealed in the NGINX template header |
| 4 | `mediamtx.service` | Streaming plumbing | under `stream.` :8787 hub | fork `eggie-admin/mediamtx` (MIT); unit renders at bootstrap |
| 5 | `mirror-stream` hub | Stream control face | `stream.` :8787 | `mirror-stream.service.template` staged |
| 6 | `swarmui.service` | Generation front door | `gen.` :7801 | fork `eggie-admin/SwarmUI` (MIT); skeleton in `mirror/generation/` |
| 7 | `comfyui.service` | Generation engine (headless) | `genapi.` :8188, localhost | fork `eggie-admin/ComfyUI` (GPL-3.0, private use); skeleton in `mirror/generation/comfyui/` |
| 8 | `ttyd-watch.service` (+ `ttyd-watch-ttl.timer`) | Watch terminal, read-only | `term.` :7681 loopback | fork `eggie-admin/ttyd` (MIT); both templates staged |
| 9 | `cosyvoice.service` | Voice / TTS (production) | lane-internal | fork `eggie-admin/CosyVoice` (Apache-2.0), own FastAPI server mode |
| 10 | `gpt-sovits.service` | Voice fine-tune lane | lane-internal | fork `eggie-admin/GPT-SoVITS` (MIT), `api_v2.py` mode |
| 11 | `asterisk.service` | VoIP / PBX | SIP, lane + devices | fork `eggie-admin/asterisk` (GPL-2.0, private use); configs in `~/workspace/voip/asterisk/`; deploys from distro package |

Not daemons, by design: **Qwen3-TTS** (third voice spell, library
mode; CosyVoice carries production) and **RealtimeTTS** (streaming
glue inside the serving process).

## Honest edges

- Nothing here brings a daemon *up*: no VM stands. The Oracle key
  registration remains the Professor's RED gate; altar-prepped
  means everything on this side of that gate is verified ready.
- `nginx -t` and live unit checks remain on-node bring-up steps
  (no nginx binary in the sandbox) — the package's standing caveat,
  unchanged.

**Final line: THE ALTAR IS PREPPED.** Forge true, build green,
daemons inventoried, canon buttoned, notes landed. Awaiting the
Professor's word.

---

*Addendum, Dec 30, 2026 ~23:08 (appended, not a rewrite): the
Professor adopted Webmin as the VM backend manager — miniserv on
127.0.0.1:10000, NGINX fronting it at `admin.`. `webmin.service`
joins the summon checklist above, and the inventory count moves
from the 12 units counted here to **13 units** (11 services +
2 timers). The delta is recorded in HEADLESS-SPELLS.md and sealed
in proof-2026-12-30-webmin-alignment.md.*
