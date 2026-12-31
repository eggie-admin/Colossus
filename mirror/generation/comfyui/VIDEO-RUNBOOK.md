# Video lane runbook — own-GPU text/image-to-video

*Staged Thu Dec 31, 2026, under the Professor's Cast. Companion to the
image lane in this package (`../README.md`, `../models/manifest.yaml`).
This runbook stages the video half of the generation lane; it runs
nothing. Status: **STAGED, NOTHING RUN** — no video has been generated,
no weights are downloaded, no node is stood up.*

## What is staged

| Piece | Path |
|---|---|
| LTX-Video 2B img2vid workflow (skeleton) | `workflows/video-ltxv-img2vid.api.json` |
| Wan 2.1-1.3B img2vid workflow (skeleton) | `workflows/video-wan21-img2vid.api.json` |
| Video model manifest (versions + licences pinned, **no weights**) | `../models/video-manifest.yaml` |
| Ceiling negative prompt (shared with the image lane, verbatim) | `prompts/negative-ceiling.txt` |

The skeletons are ComfyUI API-format graphs in the image workflow's
conventions: `__SLOT__` placeholders substituted at dispatch, seed /
steps / cfg set at dispatch, and a `_comment` that says what to verify
against the pinned ComfyUI build at stand-up. Node class names are the
Dec 2026 core names; if the pinned build differs, the graph is adjusted
at stand-up — a skeleton is a shape, not a promise.

## Own-GPU only — never the Horde

**AI Horde carries zero video models.** There is no Horde path for
video: no worker config, no PoC, no overflow. Video runs on our own
GPU node or it does not run. (The image lane's Horde privacy rule is
moot here — there is simply no door.) The node is shared with the
image lane: same ComfyUI service (`docker-compose.yml`, localhost
bind), same weights discipline (manifest-pinned, pulled at deploy,
sha256 verified against the manifest).

## Localhost + tunnel discipline

ComfyUI ships with **no authentication** — this is inherited from the
image lane's security law and binds video identically. ComfyUI binds
`127.0.0.1:8188` only; SwarmUI `127.0.0.1:7801` only. Reach the node
from another machine exclusively through an SSH tunnel or the VPN
fabric — never expose 8188/7801 bare to any network. A publicly
reachable ComfyUI is an open generation server for whoever finds it,
and a video-capable one is a more expensive gift than an image one.

## Demux-first law (canon, AGENTS.md 2026-12-11 / 2026-12-15)

FFmpeg's job is demuxing, and it comes **before** any generation step.
Every incoming source video is demuxed on intake into one tidy package
per source: frames into an **APNG**, audio sorted out as **FLAC**.
Never feed a whole undemuxed video into a generation step and hope.

For these workflows that means concretely:

- The img2vid `__SOURCE_IMAGE__` is a frame pulled from the demuxed
  package — never a frame grabbed ad hoc from the raw video.
- Source clip length and cadence come from the demux record, and the
  workflow's frame count is set from them at dispatch.
- The generated clip is a **layer**, not a finished piece: it goes
  back through the demux/composite pipeline (frames + FLAC, chroma
  discipline per canon) before it is anything the Professor grades.

## The ceiling (inherited, non-negotiable)

The generation lane's ceiling binds video exactly as it binds image
(canon, AGENTS.md 2026-12-30): **bare-breast / topless 1990s pin-up
fan service is the line — never pubic hair, genitalia of any kind, or
rectum**, in any brief, frame, or finished piece; every character an
unambiguously adult **fictional** character. Both skeletons take their
negative prompt from `prompts/negative-ceiling.txt` **verbatim** — do
not fork a video-specific negative; one ceiling file governs the lane.
Private lane only: video output lives on the private shelf, never in
public posts or repos; proofs carry text + hash only. The
post-generation review step from the image lane applies per clip
before anything moves.

## How updates reach this lane

Per the Dec 31 addenda to the front-end-only readiness: the **Oracle
VM is the workhorse** that runs this lane once a GPU node stands, and
**GitHub is the update pipeline** — workflow JSON, manifests, and this
runbook are built and sealed in this repo (Colossus), travel the four
lanes, and land on the VM, which pulls them ff-only (clone-canon).
Weights never travel through GitHub: the node pulls them from the
manifest's recorded source at deploy time and verifies the hash.
Cloudflare's role stays traffic control at the edge; its config is
never touched (standing law).

## Stand-up, when the gates fall

1. GPU node stands (the image lane's node — shared; own iron safest).
2. Pull weights per `../models/video-manifest.yaml`; record version +
   sha256 back into the manifest in the same commit.
3. Verify the skeleton graphs against the pinned ComfyUI build; fix
   node names/shapes there, not in spirit.
4. First run is the Professor's word, like every first run in this
   lane: one short img2vid clip at skeleton defaults, ceiling
   negative verbatim, reviewed before anything else is queued.
