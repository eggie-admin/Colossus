# Proof — UE5 RSS pipeline spec for Pirate Daddy Radio (Dec 31, 2026 ~02:13 EST)

Ordered by the Professor in the main chat ("I want that attached to
the RSS stream and I want you to develop a Unreal Engine 5 3D RSS
pipeline to this radio station"), with two refinements folded in the
same sitting: the block-and-cut core format (blocks of roughly six to
nine songs, MP4 cuts between blocks — his words) and the north-star
statement (TV-first visualizer, Lum on screen talking, video cuts,
Lum AI-DJing live in line with his direction). Spec and staging only:
nothing installed, no servers started, no Cloudflare config touched,
nothing spent.

## Landed

- `~/workspace/radio/UE5-RSS-PIPELINE.md` (workspace original) and
  `mirror/radio/UE5-RSS-PIPELINE.md` (identical copy in this repo) —
  the pipeline spec: north star in his words at the top; the
  block-and-cut rotation as the core format (Cut #1 = tonight's
  verified 10 s DJ loop MP4, path recorded in the spec); (a) the UE5
  stage render node — what renders (Lum, dances, audio-reactive
  lighting/set), its GPU/node requirements marked UNVERIFIED against
  any specific machine, and the honest gate that Oracle Always Free
  has no GPU so the render node is own iron; (b) capture/encode —
  Pixel Streaming for the interactive surface, rendered video out to
  mediamtx (`eggie-admin/mediamtx`, HEADLESS-SPELLS row 1) for
  broadcast, cuts riding the same playout path, live-rendered cuts
  as the end-state replacement for pre-rendered MP4s; (c) the
  RSS-style feed layer (XML canonical + JSON twin: now-playing,
  block position, setlist, cut schedule, DJ-drop log as the sparsity
  law's audit trail) and its attachment points (TV, web stage, any
  feed reader); (d) the one-to-one mapping from tonight's web visual
  stage (`pirate-daddy-radio-toy`) onto the pipeline as its
  placeholder front end; (e) build order, Phases 0–5, each with its
  gate named.

## Phase state, honestly

- Phase 0 (spec + first cut): DONE.
- Phase 1 (cut library + rotation on the placeholder stage): next
  unblocked step; gate = his Crown on Cut #1's style after grading.
- Phase 2 (feed, data only): gated on a serving home.
- Phase 3 (VM + mediamtx + playout): gated on the Oracle identity
  reset in flight (HARD-BLOCKS #1).
- Phase 4 (GPU node + UE5 stage): gated on the node standing and his
  Crown on the stage design; inherits the verified-Lum re-export
  debt, stated in the spec, not hidden.
- Phase 5 (broadcast swap): gated on 3+4 and his Crown.

Seat: Skuld (R&D). Commit: this proof lands with the spec; hash
recorded in the commit itself.
