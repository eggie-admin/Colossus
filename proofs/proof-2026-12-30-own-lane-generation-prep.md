# Proof — Own-Lane Generation Prep (scripts & configs only, nothing run)

Date: Wed Dec 30, 2026, ~21:49 EST onward · Order: Geoffrey's standing "keep working" instruction · Lane: Lum's orchestration, build work under the mirror package. Source of truth: the Dec 30, 2026 deep-research report (`~/workspace/research_notes/ai-image-backend-topless-avatar-20261231-0242/report.md`).

---

## What was built

A staged private generation-lane package at [`mirror/generation/`](../mirror/generation/), beside the witching-hour mirror package:

| Piece | Path | Contents |
|---|---|---|
| Lane overview | `mirror/generation/README.md` | The two paths, the ceiling, the privacy rule, honest status |
| Own-worker Horde runbook | `mirror/generation/horde-worker/RUNBOOK.md` + `worker.env.example` | Bring-up for **our own** AI Horde worker (ComfyUI-based `horde-engine`): our requests served first by our worker, passive-kudos mechanics ("feed it passive" = the worker earns kudos every 10 minutes online), and the settings law — img2img effective steps = steps × denoise, A/B 30/50/64 before locking in, dimensions multiples of 64, default canvas 832×1216, denoise 0.55 start, `dry_run` pricing first. Config template carries **no secrets** |
| Self-host skeleton | `mirror/generation/comfyui/` | `docker-compose.yml` (ComfyUI + optional SwarmUI profile, **localhost binds only**), `dispatcher/dispatch.py` (stdlib-only: upload → `/prompt` → `/history` → `/view` → private output dir; refuses non-localhost without an explicit flag; `--dry-run` prints the payload and calls nothing), `workflows/avatar-img2img.api.json` (API-format img2img graph with substitution slots), `prompts/` (positive pin-up template + the ceiling negative prompt) |
| Model manifest | `mirror/generation/models/manifest.yaml` | Six candidates pinned as *pin-at-download* entries with per-file licence status and the traps named: Pony V6 XL's modified Fair AI licence (no monetised inference without PurpleSmartAI's permission — hits derivatives WAI-ANI-NSFW-PONYXL and Prefect Pony), Illustrious XL's v0.1→v1.0 licence change, Juggernaut X (OpenRAIL) vs XI (CC BY-NC-ND + gate — XI excluded). **No weights downloaded; every sha256 is null = "not yet downloaded."** |
| PoC client | `mirror/generation/poc/horde_poc.py` | The research §7 smallest PoC as code: dry-run pricing payloads, txt2img (WAI-NSFW-illustrious-SDXL, 832×1216, steps 30, fixed seed), then img2img of the **generated** image at denoise 0.55, steps 30 vs 64, same seed. Triple-gated live path (registered key env + `--live` + `POC_CONFIRM_LIVE=YES`); in print mode it makes **no network calls at all** |

## The ceiling, baked in

Canon (AGENTS.md, 2026-12-30): the art ceiling is bare-breast / topless pin-up fan service — **never pubic hair, genitalia of any kind, or rectum**, in any brief, plate, or finished piece; every character an unambiguously adult fictional character. The ceiling is enforced in the artifacts themselves: `negative-ceiling.txt` ships verbatim in the ComfyUI prompts and mirrored in the PoC client, and the dispatcher defaults to it.

## The privacy rule (research §1, load-bearing)

**Never send private reference assets to public Horde workers.** A worker operator can in principle see and save the prompts and results their machine generates; Horde's own FAQ/docs say so. Public Horde is for txt2img drafts and img2img of already-generated, non-sensitive references. Private assets move only on our own worker or the self-host lane. The PoC is written to that rule: its img2img source is the PoC's own generated output, never a private file.

## Verification

- `python3 -m py_compile` — **PASS** on `poc/horde_poc.py` and `comfyui/dispatcher/dispatch.py`.
- Workflow JSON parses — **PASS**. Model manifest parses as YAML — **PASS** (6 entries).
- `__pycache__` from the syntax check removed before commit.
- Git: committed and pushed under `eggie-admin@users.noreply.github.com`; push verified via `git ls-remote` (hash recorded in the commit itself / repo history).

## Honest gaps — what a first live PoC still needs

- **No generation was run — of any kind, against any lane.** Both scripts are unrun; the PoC's live path is gated shut. This was the hard limit of the order and it held.
- **No GPU node exists yet.** The live PoC needs one of: our own Horde worker stood up on a GPU we control (24 GB class comfortable for SDXL; own hardware safest — per the research, RunPod's published terms mark this workload unsuitable and Vast.ai is ambiguous), or the self-host ComfyUI lane on the same class of iron.
- **No Horde account/key exists yet.** The PoC wants a *registered* key (the Professor's sign-up, his hand) — anonymous works but is lowest priority and carries the anonymous sharing terms.
- **No model weights are downloaded.** First deploy pulls them per the manifest, verifies SHA-256, and fills the hashes in.
- **The live PoC itself needs the Professor's word.** Everything above is prep. When he says run it, the first run is `poc/horde_poc.py` with the gates satisfied, judged on the research §7 pass criteria.
