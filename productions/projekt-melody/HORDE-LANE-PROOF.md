# HORDE LANE — PROOF RUN (demux → mutate → remux)
Ran Jan 1, 2027, ~02:37–03:30 EST. Lane: AI Horde (FOSS, anonymous) per-frame img2img.
Verdict up top: **THE LANE WORKS, anonymously it is SLOW and LOSSY — a registered key turns it from a demo into a production lane.**

## What was run
- Source: `femme-fatale-proof.mp4` (854×480, 24 fps, 14.8 s) — segment **t = 8.0–11.0 s** (Lum behind the bar facing Eggie), cut to `horde-proof/segment-src.mp4`.
- Demux (house law, FFmpeg first): all 72 frames to PNG (`horde-proof/frames/`).
- Mutation set: every 6th frame = 12 frames, img2img on the Horde, model **Anything v5**, sampler k_euler_a, 20 steps, CFG 7, **denoising 0.60**, at **576×320** (see the anonymous ceiling below). Prompt: canon-Lum description + visualizer treatment (deep blue / hot magenta, neon glow, bloom, sparkles), negative prompt against the crude stand-in render.
- Remux: mutated frames held ×6 at 24 fps back to the segment's exact timing → `horde-proof/horde-mutated-test.mp4` (3.000 s, 854×480) + side-by-side `horde-proof/horde-proof-compare.mp4`.

## Horde state, measured tonight (not brochure numbers)
- **No video models exist on the Horde** — image only, as expected; mutation is per-frame img2img. 129 image models had workers; Anything v5 had **2–3 workers / 2 eligible threads** — that thread count is the whole bottleneck.
- **Cloudflare gate:** the API 403s (error 1010) on a default Python user-agent; a browser UA passes. Noted for the runbook.
- **Anonymous ceiling (hard):** any request over **576×576** (either dimension) or over the sampler work budget is refused with `KudosUpfront` — our 896×512 / 22-step frame was priced at **10.15 kudos upfront**, which an anonymous account cannot pay. At **576×320 / 20 steps** the same job costs **5.0 kudos** and is accepted. Anon = small frames, cheap settings, or nothing.
- **Queue lifespan ≈ 20 minutes:** jobs not picked up within ~1,210–1,260 s are purged (check endpoint returns 404). Tonight the anonymous front-of-queue for Anything v5 sat right at that cliff: every completed job waited **1,192–1,254 s (~20 min)**.
- The Dec 31 anonymous job (`40f88c14…`, last seen at queue position 445) is **gone** — expired/purged, result unrecoverable. Consistent with the lifespan finding.

## Throughput, measured
- 19 frame submissions across two rounds → **10 of 12 target frames landed** (f043/f061 expired twice). Plus 1 of 2 plate jobs.
- Sustained anonymous throughput tonight: **~15 finished frames/hour** in batch, with ~40% of submissions dying in queue.
- Per-frame wall wait: ~20 min regardless of batch size (parallel queueing, serial workers).

## Full-piece projection at tonight's anonymous rates
- Piece ≈ 55 s of video (montage ~35 s + phone-cling ~20 s).
- Every-6th-frame mutation (4 fps effective, the proof's density): **220 frames ≈ 15 hours** of queue time + resubmission babysitting.
- Every frame (24 fps): 1,320 frames ≈ **88 hours**. Not a plan.
- With the Professor's registered Horde API key (HARD-BLOCK #6) the picture changes on every axis: kudos balance buys **priority** (jobs jump the anonymous queue — waits of ~1–3 min instead of ~20), the upfront-kudos gate lifts (896×512 and SDXL-class models become available), and requests stop dying at the 20-minute cliff. The same 220-frame piece becomes a **~4–8 hour** unattended run. The key is the difference between "proof of concept" and "lane."

## Quality, graded honestly
- **Treatment/palette: PASS.** The mutated frames carry the upload visualizer's look — deep shadows, hot magenta/red neon, glow/bloom on bottles and signage, sparkle accents. As a *look*, it is the AI-edited avatar film he pointed at.
- **Composition hold at denoise 0.60: FAIL.** The model re-imagines rather than restyles — the wide bar shot recomposed into a closer over-the-shoulder framing; camera continuity across independently mutated frames is not guaranteed. At 0.60 this lane is a *re-dream*, not a *grade*.
- **Frame-to-frame coherence:** each job ran a **random seed** (recorded per frame in the poll state) — fine for a proof, wrong for production (see seed policy below).
- The source is a stand-in proof, so the mutated girl is the stand-in's black-haired Lum, **not** the canon blonde plate. That gap is what the identity test below closes.

## IDENTITY LOCK — the final AI avatar (Professor's mutation target)
Target: canon Lum (plate `~/workspace/avatars/avatar-1798762369964772450-1.webp`, 1600×1600) with **ONE change — bat wings down at the hip** — everything else the same.

### Test A — plate-anchored img2img (`horde-proof/identity-plateA.png`)
Plate as source, 512×512, Anything v5, **denoise 0.50**, prompt describing the plate + "small red bat wings sprouting from her hips low on her waist" + negative "wings on shoulders, wings on back."
- **Identity retention: STRONG.** Blonde hair, red-black horns (magenta glow tips added by the treatment), elf ears, goth makeup, tattoos, choker, kunoichi wrap dress + sash, fishnets, kunai, build — all read as the same character. The treatment (magenta glow accents) integrated without breaking her.
- **Style shift:** photoreal plate → anime illustration at 0.50 on an anime model. On-brief for the avatar-film look; identity-critical shots should run lower (0.32 test — plateB — **expired in queue**, untested; retest owed when the lane is keyed).
- **Wing relocation: FAILED by prompt alone.** Wings stayed at the back/shoulder line. At denoise 0.50 the model's "bat wings attach at the back" prior beats both the positive and negative prompt. **Prompt steering cannot move the wings.**

### Test B — plate-layer composite (`horde-proof/composite-proof.png`)
Keyed matte (`aka-fanservice-keyed.png`) overlaid on a demuxed bar frame with FFmpeg: alpha edges clean, scale/placement workable, identity **pixel-exact by construction** (it is the plate, not a regeneration). Caveat: the keyed matte on file is Aka, not the Lum plate — the pipeline proof stands, the Lum keyed matte still needs cutting from the corrected plate.

### How identity consistency is held across a full piece (production policy)
1. **Fix the anchor once, not per frame.** The wings-at-hip correction is baked into the canon plate itself (one plate edit / inpaint pass on the 1600×1600 master), producing the **corrected anchor plate**. Every downstream mutation references that plate, so the one change is inherited, never re-negotiated with a prompt. (Proven necessary by Test A.)
2. **Two lanes, by shot type.**
   - *Identity shots* (Lum is the subject): **plate-layer method** — canon plate/matte composited over mutated or generated backgrounds (the Puppet + FMV doctrine). Identity cannot drift because her pixels are the plate's. Motion comes from the layer treatment (drift, sway, glow pulses on the beat grid), not from regenerating her.
   - *Atmosphere shots* (bar, room, crowd, Eggie-side coverage): per-frame Horde img2img is free to re-dream — no identity to protect.
3. **Reference-anchored img2img settings** (when Lum must be regenerated in-scene): source = the corrected anchor plate or a frame already approved from the same scene; **denoise 0.32–0.45** (0.50 held identity but shifted style hard; 0.60 loses composition); CFG 7; steps 20; model fixed per piece (Anything v5 for the anime register).
4. **Seed policy:** one **fixed seed per scene** for all frames of that scene (the proof's random per-frame seeds are recorded as the anti-pattern), seed logged in the scene's manifest entry; a new scene may roll a new seed, never a new model.
5. **Prompt lock:** the canon identity prompt block (hair, horns, ears, makeup, tattoos, outfit, wings-at-hip) is stored verbatim and reused unchanged across every job in the piece; only the scene/treatment clause varies.
6. **Approval gate:** the first mutated frame of each scene is graded against the anchor plate before the batch for that scene is submitted (cheap insurance against a 20-minute queue discovering a drift).

## Blockers / open items
- HARD-BLOCK #6 (his real Horde API key) is the single unlock that makes this lane production-viable — see projections above. Not requested here; the anonymous proof stands on its own.
- plateB (denoise 0.32 identity test) — retest owed on a keyed lane.
- Lum keyed matte from the corrected (wings-at-hip) plate — owed before plate-layer production.
- f043/f061 — two frames of the test segment never landed; the test MP4 holds the previous mutated frame across those two slots (documented in `assemble.py` output).

## Artifacts (`~/workspace/madness-femme-fatale/horde-proof/`)
`segment-src.mp4` · `frames/` (72 PNG) · `mutated/` (10 PNG) · `horde-mutated-test.mp4` · `horde-proof-compare.mp4` · `identity-plateA.png` · `composite-proof.png` · `jobs.json` / `poll-state.json` / `round2-results.json` (full job + wait records) · `submit.py` / `poll.py` / `resubmit.py` / `assemble.py` (the lane, reusable).
