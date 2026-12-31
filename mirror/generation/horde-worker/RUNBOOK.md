# Runbook — our own AI Horde worker

*Staged Wed Dec 30, 2026. Nothing here has been run. Facts are from the
Dec 30, 2026 deep-research report (§1, §1a, §7); where the installed
worker's own README disagrees with this runbook, the installed version's
README wins — pin the worker version in the node image and record it here.*

## Why our own worker

- The Horde FAQ confirms: **your own requests are always served first by
  your own worker, regardless of kudos.** Our jobs execute on our GPU;
  the Horde is only the scheduler.
- **"Feed it passive" is documented behaviour, not slang:** a worker
  earns kudos for each request it fulfils **and every 10 minutes it
  stays online**, and the account's total kudos sets its starting place
  in line. Leaving the worker online while idle is exactly how the
  economy is designed to be used — it banks priority for later and costs
  only electricity. It changes neither content rules nor privacy.
- Horde's current worker engine (`horde-engine` on PyPI) is itself a
  **pinned ComfyUI wrapper** — everything learned here transfers directly
  to the self-host lane (`../comfyui/`).

## Privacy boundary (read before starting the worker)

- A worker joined to the **public** Horde may pick up strangers' jobs
  when idle, and strangers' workers are why we never send private assets
  to the public queue. Our worker serving *our* requests first does not
  make the public queue private for *other* people's machines.
- Rule: private reference assets are img2img'd **only** when the job is
  guaranteed to land on our own worker (own worker online and first in
  line for our account) or on the self-host lane. Anything else: use
  generated, non-sensitive references only.
- Keep the worker's model list narrow (the manifest checkpoints) and the
  thread count modest so the GPU stays ours-first in practice, not just
  in queue theory.

## Bring-up (skeleton — pin versions at deploy time)

1. **GPU node**: 24 GB-class card for SDXL comfort (16 GB workable,
   8 GB minimum with offload stalls). Own hardware preferred; a hosted
   GPU only with the host's written confirmation for adult artistic
   workloads (research §4 — RunPod terms mark unsuitable, Vast.ai
   ambiguous).
2. **Install the official worker** (`horde-engine`, PyPI). Record the
   exact version in the node image; do not float on latest.
3. **Configure** from `worker.env.example`:
   - a **registered** Horde API key (not anonymous `0000000000` —
     anonymous is lowest priority and carries the anonymous sharing
     terms),
   - a worker name unique to us,
   - `priority_usernames` set to our Horde account so friends-and-self
     jobs jump our own queue,
   - the model list = the checkpoints in `../models/manifest.yaml`
     (download weights from the manifest's pinned sources, verify
     SHA-256 against the manifest at install, fill the hashes in).
4. **Start the worker**, confirm it appears in the Horde worker list and
   is serving the manifest models.
5. **Leave it online** — passive kudos accrue every 10 minutes.

## Generation settings law (from the research §1a — bake into every client)

- **Dimensions are multiples of 64 — hard API rule.** Non-multiples are
  rejected (`InvalidSize`). Default canvas for this pipeline:
  **832×1216** (SDXL portrait bucket). Keep the source asset's aspect
  ratio for img2img; upscale afterwards.
- **Img2img effective steps = steps × denoising_strength.** At denoise
  0.5–0.75, a 64-step request delivers ~32–48 effective steps — in the
  normal quality band. At denoise near 1.0, 64 steps is mostly waste
  (diminishing returns ≈50 steps; every extra step is more kudos and
  more queue time on a small NSFW worker pool).
- **A/B before locking in:** one fixed seed at **30 / 50 / 64 steps** at
  the target denoise; expect 50→64 to be a small gain at ~28% more
  cost/time. The PoC (`../poc/horde_poc.py`) runs the 30-vs-64 leg.
- **Denoise starting point: 0.55** for avatar img2img (Horde's own guide:
  the middle is where img2img is most useful; typical 0.75 is already
  aggressive for identity work).
- **Flags:** `nsfw: true`, `censor_nsfw: false` on every in-ceiling job,
  so jobs route only to NSFW-accepting workers. An individual worker's
  private censorlist can still return a censored image — rerun lands on
  another worker.
- **Ceiling in the prompt pair, always:** positive prompt states an
  unambiguously adult fictional character; negative prompt is
  `../comfyui/prompts/negative-ceiling.txt`, verbatim, no edits without
  a canon update.
- **Price before you spend:** every new job shape gets a `dry_run: true`
  call first (the FAQ baseline is 50 steps at 512×512 ≈ 10 kudos,
  scaling ~linearly with steps and pixels).
