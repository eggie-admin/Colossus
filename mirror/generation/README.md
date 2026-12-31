# Generation lane — own-lane image generation prep

*Staged package, Wed Dec 30, 2026 (late evening). Built under Lum's
orchestration on the Professor's standing "keep working" instruction.
Source of truth: `~/workspace/research_notes/ai-image-backend-topless-avatar-20261231-0242/report.md`
(deep research, Dec 30, 2026).*

## What this is

The private image-generation lane for the avatar pipeline — the route
around gatekept hosted editors. Two paths, one rule set:

| Path | Folder | Role |
|---|---|---|
| **Own-worker AI Horde** | `horde-worker/` | Free proof/overflow lane. We run **our own** Horde worker (ComfyUI-based); our requests are served by our worker first. Public Horde workers are **never** trusted with private assets (see the privacy rule). |
| **Self-host ComfyUI + SwarmUI** | `comfyui/` | The production lane. Private by construction: our GPU, our checkpoints, our bucket. SwarmUI is the human front door; ComfyUI is the headless backend. |

Supporting pieces:

| Piece | Path |
|---|---|
| Model manifest (versions + licences pinned, **no weights downloaded**) | `models/manifest.yaml` |
| Proof-of-concept client (**dry-run only, unrun**) | `poc/horde_poc.py` |
| Video workflow skeletons (LTX-Video 2B + Wan 2.1-1.3B img2vid, **unrun**) | `comfyui/workflows/video-*.api.json` |
| Video model manifest (same discipline, **no weights downloaded**) | `models/video-manifest.yaml` |
| Video lane runbook (own-GPU only — Horde has zero video models) | `comfyui/VIDEO-RUNBOOK.md` |

## The ceiling (canon, AGENTS.md 2026-12-30 — non-negotiable)

The art ceiling is **bare-breast / topless 1990s pin-up fan service, and
nothing past it**: never pubic hair, genitalia of any kind, or rectum, in
any brief, plate, or finished piece. Every character is an unambiguously
adult **fictional** character. The ceiling is enforced in the workflow
itself — the fixed negative prompt in `comfyui/prompts/negative-ceiling.txt`
is load-bearing, as is the post-generation review step — not left to hope.

## The privacy rule (from the research, §1)

**Never send private reference assets to public Horde workers.** A worker
operator can in principle see and save every prompt and result their
machine generates; Horde's own FAQ and docs say so. Public Horde is for
txt2img drafts and img2img of *already-generated, non-sensitive*
references only. Private assets move only on the self-host lane or on our
own worker.

## Honest status

- **STAGED, NOTHING RUN.** No image generation of any kind has been run
  against any lane. The PoC script is written and syntax-checked, left
  unrun on purpose.
- **No GPU node is stood up yet.** A first live PoC still needs one of:
  (a) our own Horde worker on a GPU we control, or (b) the self-host
  ComfyUI lane on a 24 GB-class GPU (own hardware, or a host that has
  confirmed this workload in writing — RunPod's published terms mark it
  unsuitable; Vast.ai is ambiguous, per the research §4).
- **The live PoC itself needs the Professor's word.** When he gives it,
  the first run is `poc/horde_poc.py` exactly as specced in the research
  §7: registered key, dry-run pricing first, txt2img at the ceiling, then
  img2img of the *generated* reference at denoise ~0.55, steps 30 vs 64,
  same seed.
