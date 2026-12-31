# Proof — Headless Spells hunt (Blue Mage)

*Wed Dec 30, 2026 ~23:00 EST. Geoffrey's order: "find GitHub spells
to mimic the services from a headless approach from the Oracle VM
and our GitHub workspace." Deliverable:
[`mirror/deploy/HEADLESS-SPELLS.md`](../mirror/deploy/HEADLESS-SPELLS.md).*

## What was done

- Read the lane first: `ONE-LANE-INVENTORY.md`,
  `ONE-LANE-RUNBOOK.md`, `PLUGIN-SYSTEM.md`, the voice spells report
  (`github-anime-voice-spells-20261225-0255/report.md`), the VoIP
  build status (`~/workspace/voip/BUILD-STATUS.md`), and the
  own-lane generation prep (`mirror/generation/`).
- Inventoried `eggie-admin`'s existing forks via the GitHub API
  (100+ repos) so nothing was double-forked.
- Sanity-checked every candidate upstream via `gh api` (stars,
  last push, licence, archived state) on 2026-12-30.
- Forked the missing spells with `gh repo fork --clone=false` and
  verified each with an API read-back (`isFork=true`, correct
  parent).

## Forks executed tonight (6, all verified isFork=true)

| Fork | Parent | Licence |
|---|---|---|
| eggie-admin/mediamtx | bluenviron/mediamtx (21,048★, pushed 2026-12-30) | MIT |
| eggie-admin/ComfyUI | Comfy-Org/ComfyUI (154,016★, GPL-3.0) | GPL-3.0 ⚠️ |
| eggie-admin/SwarmUI | mcmonkeyprojects/SwarmUI (4,939★) | MIT |
| eggie-admin/ttyd | tsl0922/ttyd (12,769★) | MIT |
| eggie-admin/Qwen3-TTS | QwenLM/Qwen3-TTS (15,624★) | Apache-2.0 |
| eggie-admin/asterisk | asterisk/asterisk (3,798★) | GPL-2.0 family ⚠️ |

## Already forked (verified, not re-forked)

- `eggie-admin/CosyVoice` ← QwenAudio/CosyVoice (Apache-2.0) —
  headless via its bundled FastAPI runtime.
- `eggie-admin/GPT-SoVITS` ← RVC-Boss/GPT-SoVITS (MIT) — headless
  via `api_v2.py`.
- `eggie-admin/RealtimeTTS` ← KoljaB/RealtimeTTS (Apache-2.0) —
  forked Dec 24, 2026; the streaming glue, not a daemon.
- `eggie-admin/ansible-collection-hardening` — the MariaDB
  hardening role's home (stack-completion pass).

## Verdicts

- **Streaming → mediamtx** (headless-pure single binary; Owncast
  named runner-up as a public-surface platform, deliberately not
  forked; SRS heavier than the lane needs).
- **Generation → ComfyUI + SwarmUI** confirmed as already chosen;
  the only gap was the missing forks, now closed. ComfyUI has also
  moved houses upstream: `comfyanonymous/ComfyUI` →
  `Comfy-Org/ComfyUI`; the fork pins the new home.
- **Watch terminal → ttyd** confirmed; fork closed.
- **Voice serving → the engines' own API-server modes** (CosyVoice
  FastAPI runtime, GPT-SoVITS api_v2.py) + Qwen3-TTS forked to
  complete the stack; RealtimeTTS already held as glue.
- **VoIP → Asterisk** forked (GPL-2.0 posture: run, never
  redistribute modified; deploy stays distro-package per the
  ladder in `~/workspace/voip/BUILD-STATUS.md`).
- **NGINX / MariaDB / certbot** — distro-native, one line each in
  the map; no hunt, by the task's own terms.

## Licence flags carried forward

ComfyUI GPL-3.0 and Asterisk GPL-2.0 — both fine for private
self-hosting, both obligations if a modified build were ever
distributed (the lane distributes neither). Qwen3-TTS's default
branch is quiet since 2026-03-17 per the API read — watch item,
not a blocker; CosyVoice carries the production recommendation.

## Honest status

Forks and the map are done and verified. Nothing was installed or
deployed — no VM stands yet (the Oracle API-key registration is
the standing RED gate, the Professor's hand). When the VM is born,
the bring-up order in `ONE-LANE-RUNBOOK.md` gains its spells from
this map, daemon by daemon.
