# Proof — Video lane staging (Dec 31, 2026 ~01:20 EST)

Cast by the Professor in the main chat ("you just keep working love,
cast cast cast cast") — closing the one thin lane found in tonight's
front-end-only readiness audit: video generation was STAGED with "no
video workflow staged yet." Terminal-side only; no generation, no
downloads, no device or browser work, no Cloudflare config touched.

## Staged (all in `mirror/generation/`, image-lane conventions)

- `comfyui/workflows/video-ltxv-img2vid.api.json` — LTX-Video 2B
  img2vid skeleton, ComfyUI API format, `__SLOT__` placeholders and
  dispatch-set seed/steps/cfg exactly as the image workflow; negative
  slot takes `prompts/negative-ceiling.txt` verbatim. JSON validated.
- `comfyui/workflows/video-wan21-img2vid.api.json` — Wan 2.1-1.3B
  img2vid skeleton, same conventions; three weight slots (UNET /
  umt5 CLIP / VAE) matching how Wan loads. JSON validated.
- `models/video-manifest.yaml` — the two candidates in the image
  manifest's format: LTX-Video 2B (Lightricks custom open licence,
  revenue-threshold terms as known, flagged VERIFY) and Wan 2.1 1.3B
  (Apache-2.0 as known, flagged VERIFY). **No weights downloaded;
  every sha256 null.** YAML validated.
- `comfyui/VIDEO-RUNBOOK.md` — own-GPU only (AI Horde has **zero**
  video models; no Horde path exists or is staged), localhost +
  tunnel discipline (ComfyUI has no auth — inherited security law),
  the demux-first law (FFmpeg demuxes source to APNG frames + FLAC
  before any generation step; the workflows' source frame comes from
  the demux package), the anatomy ceiling inherited verbatim from
  the image lane (breast is the line; private lane only), and the
  update route (GitHub → four lanes → Oracle VM, per the Dec 31
  readiness addenda; weights never travel through GitHub).
- `README.md` — supporting-pieces table extended with the three
  video pieces.

## Corrected in the same pass

- `FRONTEND-ONLY-READINESS.md` §2 (workspace original +
  `mirror/deploy/` copy): the stale "no video workflow file is
  staged yet" line now records this staging; Lum's post-gate work
  for video reads "console wiring, first run, proof." The section
  header's verdict is unchanged in substance — video is still
  STAGED and still inherits the image lane's node; it is no longer
  the lane with nothing staged.

## Still gated (unchanged)

- A GPU node (shared with the image lane; own iron safest) — no
  node stands.
- The Professor's word for the first run, as with every first run
  in this lane.
- Nothing is generated, nothing is live, no weights exist on disk.
  The skeletons' node class names are to be verified against the
  pinned ComfyUI build at stand-up, as their `_comment` fields say.

Seat: Lum (orchestration). Commit: this proof lands with the staging;
hash recorded in the commit itself.
