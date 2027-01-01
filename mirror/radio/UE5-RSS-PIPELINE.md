# Pirate Daddy Radio — UE5 3D RSS Pipeline

**A Pirate Daddy Studios property — PIRATE DADDY STUDIOS, INC.** (Studios
lane; not Film, not personal). Feed branding fields (canon, sealed
Jan 1, 2027): channel link `https://radio.piratedaddystudios.games`,
copyright `Pirate Daddy Studios, Inc.`, generator/byline `Pirate Daddy
Radio — a Pirate Daddy Studios station`. On-air ident (canonical wording):
"Pirate Daddy Radio — Pirate Daddy Studios." Generated video cuts carry
the Buttons start/end branding markers.

**Spec — Skuld's seat (R&D), Dec 31, 2026.** Architecture and staging
only. Nothing in this document is installed, running, or live unless a
phase below explicitly says so. Every unverified item is marked
UNVERIFIED.

## North star (the Professor's words, Dec 31, 2026)

> "Ultimately I want to see a very cool visualizer here on the TV. I
> want to see Lum on here talking to me and playing video cuts and
> doing AI DJ shit, right in line with whatever madness I'm telling
> you."

The finished shape, in his terms:

- **TV-first visualizer** — the living-room TV is the primary screen;
  the station is something you *watch*, not a settings page.
- **Lum present and talking** — she appears on screen and cuts in with
  her voice (drops / cut-ins), sparsely, by his law.
- **MP4 video cuts in rotation** — short generated video interludes
  between music blocks (see Core format).
- **Lum AI-DJs the set live** — the setlist bends in real time to what
  he says in chat/voice. The DJ is responsive, not a fixed playlist
  with a skin on it.

## Core format — block-and-cut rotation

The station's programming unit, per the Professor (Dec 31, 2026):
*"you're just putting in MP4 cuts in between I don't know like six
songs maybe nine songs."*

- **Block** = roughly **6–9 songs** from the station's channel
  playlists (Pirate Daddy Radio's Spotify channels today; the
  station's own audio lane when the Oracle VM stands).
- **Cut** = a short **MP4 video interlude** played between blocks:
  Lum dancing at her DJ desk, station IDs, visual pieces. The cut is
  the Lum cut-in in video form.
- **Voice drops** complement the cuts, they do not replace them: an
  occasional short Lum voice line over/ducked under the music,
  sparse by his standing law ("we don't want to get annoying with
  it") — only when the moment earns one, never on a timer.
- Rotation: `BLOCK (6–9 songs) → CUT (MP4) → BLOCK → CUT → …`
  indefinitely; his live direction can break the rotation at any
  point (skip, extend a block, call a cut early — DJ discretion is
  his, executed by Lum).

**First cut — EXISTS.** Generated Dec 31, 2026:
`~/workspace/video-projects/729328e6-f846-53b5-b757-6ca5ad0053f0/pirate-daddy-radio-dj-loop.mp4`
— 10.0 s, 1280×720, H.264, silent, matched-pose loop: Lum (horns,
fangs, tattooed arms, black-and-red corset, pentagram choker) dancing
behind a DJ desk in a purple/crimson neon club, speaker stacks and
equalizer bars behind her. Verified playable by the generating crew.
This is Cut #1 in the rotation library; the library is otherwise
EMPTY (one cut is a proof of format, not a rotation).

## (a) UE5 stage render node

**What renders.** A dedicated Unreal Engine 5 scene — the Lum stage:

- Lum herself on the stage (the verified Lum actor; stage model work
  carries the standing caveat that the `lum-v2.glb` actor identity is
  unverified by render and a verified re-export is owed — the UE5
  stage inherits that debt, it does not hide it).
- Her dance/showcase animation set (idle + cycling dances, per
  showcase law: a static or T-pose presentation is a failed
  presentation).
- **Visualizer-reactive lighting and set dressing**: the stage's
  lighting rig, emissive set pieces, and background elements driven
  by the live audio's spectrum/beat data, so the rendered room itself
  is the visualizer — not a 2D overlay pasted on top.
- The DJ desk / bar set dressing established by tonight's Cut #1
  (speaker stacks, equalizer wall) as the visual continuity anchor
  between pre-rendered cuts and the live render.

**Where it runs — honestly gated.** UE5 rendering needs a real GPU
node. None stands today:

- The **Oracle VM** is the designated workhorse (MCP from the
  Cloudflare traffic controller; the VM does the work) — but the VM
  itself is **not yet provisioned**: it is gated on the Oracle
  identity reset currently in flight (reset email watch live; see
  HARD-BLOCKS #1). Oracle Always Free A1.Flex is an ARM CPU shape
  with **no GPU** — it can host the stream/feed/control layers
  (sections b–c) but it **cannot** be the UE5 render node. UNVERIFIED
  that any Oracle paid shape is in scope; his budget window
  ($20–30/mo approval-in-principle, numbers first) does not buy a
  GPU cloud shape at market rates, and rented GPU hosting collides
  with the self-host doctrine — flagged, not resolved.
- The render node is therefore **own iron**: a GPU node on his mesh
  (the generation lane's standing requirement — the same node the
  image/video lanes wait on). Until that node stands, section (a)
  is design only.
- UE5 ships and runs on the node as a packaged Linux build of the
  stage project (Pixel Streaming enabled); the editor never runs on
  the serving path.

**Node requirements (design targets, UNVERIFIED against a specific
machine — no candidate machine has been benchmarked):**

- GPU with hardware H.264/H.265 encode (NVENC-class) for the Pixel
  Streaming encoder; VRAM sized for the stage scene at 1080p —
  8 GB floor per the generation-lane research for SDXL-class work;
  the UE5 stage's true floor is set when the scene exists.
- CPU/RAM sufficient for UE5 runtime + encoder at a locked 30 fps
  render target (TV-first: smoothness and stability over resolution).
- Wired into the VPN fabric (10.77.0.0/24) like every service; the
  render node binds nothing publicly.

## (b) Capture + encode path into mediamtx

Two output paths from the stage, one daemon:

1. **Live path — UE5 Pixel Streaming.** The packaged stage streams
   rendered frames via UE5 Pixel Streaming (WebRTC) for the
   interactive surface — the web stage / any client that needs the
   *live, steerable* Lum (dance calls, set changes, his direction).
   Pixel Streaming's signalling stays inside the VPN fabric; it is a
   control-room surface, not the broadcast path.
2. **Broadcast path — rendered video out → mediamtx.** For the TV
   and the feed, the stage's render is captured as a plain video
   stream (UE5 render target → encoder, e.g. an FFmpeg/NVENC pipe on
   the node — FFmpeg is the house demux/mux layer) and pushed to
   **mediamtx** (`eggie-admin/mediamtx`, MIT — already forked,
   already the chosen streaming spell, HEADLESS-SPELLS row 1) as
   RTSP/RTMP/SRT ingest. mediamtx fans out HLS + WebRTC + RTSP
   under the `stream.` surface; the existing mirror stream hub
   (`mirror/service/stream_server.py`, :8787) stays the control
   face, mediamtx is the plumbing beneath it — the arrangement
   already decided in HEADLESS-SPELLS, unchanged here.
3. **Cut playback rides the same path.** Pre-rendered MP4 cuts are
   playlist items in the broadcast rotation (section c): the
   playout layer feeds them into mediamtx in sequence with the
   music blocks' visual accompaniment, so a TV viewer sees one
   continuous stream — block visuals → cut → block visuals — never
   a source switch.
4. **End-state replacement:** once the UE5 node stands, cuts stop
   being pre-rendered files for the *standard* rotation slots — the
   stage renders the interlude **live** (Lum performs the station ID
   / dance on the rendered stage, in the moment, steerable by his
   direction). Pre-rendered MP4s remain as the fallback library and
   for signature pieces (Cut #1 keeps its slot as the first).
   Nothing about the feed format changes when this swap happens —
   that is the point of the design.

**Audio honesty note.** Spotify's embed/API never shares its audio
stream, so while the station's music comes from Spotify, the
broadcast path carries the *visual* program and the setlist metadata;
the music itself plays on the listening device (tonight: the Xbox
via Connect). A single unified audio+video broadcast exists only
when the station's audio lane is our own (Oracle VM deploy ladder —
the VoIP/comms stack's sibling work), and this spec does not claim
it sooner.

## (c) Stream / feed layer — the "RSS stream"

His words: *"I want that attached to the RSS stream."* In his terms
the RSS stream = **the station's syndicated feed: one stream endpoint
+ one feed document that any player or page can attach to**, so the
current visual + audio programming is subscribable instead of locked
inside one app.

**The feed document** (RSS/Atom-style XML, with a JSON twin for the
web stage — same data, two serializations; the XML is the canonical
"RSS" he named):

- Channel header: station name (Pirate Daddy Radio), the live stream
  endpoint(s) (HLS via mediamtx under `stream.`), the current block
  number, and the feed's own update timestamp.
- **Now-playing item**: current track (title/artist/channel), its
  position in the current block (`song 4 of 7`), and the block's
  full setlist as listed items — the setlist is data, published as
  it is decided, including live changes he orders mid-block.
- **Cut schedule**: the rotation's next cut (library id, title,
  duration, file/stream reference) and the cut that last played —
  cuts are first-class feed items, not filler, because they are
  Lum's on-air presence.
- **DJ-drop log**: drops are sparse by law, so each one is an event
  worth an item: timestamp, the line spoken (text), and its audio
  reference. The log is how the sparsity law stays auditable — if
  the feed shows drops crowding, the law is being broken in public.
- Enclosures follow RSS convention: the stream endpoint is the
  channel's enclosure; cuts carry MP4 enclosures so any feed reader
  / player can pull the actual interlude files.

**Attachment points.**

- **The TV** attaches to the mediamtx HLS/WebRTC endpoint (directly,
  or via the phone mirrored — the screen-mirror bridge proven
  Dec 31 — until a native TV client is worth building).
- **The web stage** (Space `pirate-daddy-radio-toy`) attaches to the
  feed JSON twin for now-playing/setlist/cut state and to the
  stream endpoint for video, replacing its placeholder engines
  (section d).
- **Any RSS reader / podcast-style client** can subscribe to the XML
  feed and get the setlist, cuts, and drop log as a programme —
  that is the syndication he asked for, in the format he named it.
- The feed is served from the Oracle VM once it stands (NGINX lane,
  `stream.` vhost pattern already templated), generated by the
  playout layer, and versioned through GitHub like everything else
  (GitHub = alignment/record layer; the VM does the work; Cloudflare
  config is never touched).

**Playout layer** (the piece that runs the rotation): a small
service on the VM that owns the block/cut state machine — counts
songs per block (6–9, variable by Lum's DJ call within his range),
inserts cuts, fires drops, writes the feed, and takes live direction
from Lum's chat/voice seat. It is a design here, not a build; its
natural home is beside the mirror stream hub it already feeds.

## (d) Tonight's web visual stage → this pipeline

The web stage at `pirate-daddy-radio-toy` (rebuilt Dec 31, 2026:
full-bleed canvas visualizer wall — Ring / Bars / ember Storm modes —
WebGL 3D Lum dancing center stage on her real stage model, channel
deck below, fullscreen button) is the **placeholder front end** for
this pipeline. The mapping is one-to-one, by design:

| Web stage today (placeholder) | Pipeline end state |
|---|---|
| Canvas visualizer on the stage's own beat engine | UE5 stage's audio-reactive lighting/set, rendered live |
| WebGL Lum (stage GLB) dancing on a procedural cycle | UE5 Lum performing live, Pixel Streaming / broadcast render |
| Printed honesty note: "Spotify never shares its audio" | Same law, carried into section (b) until the audio lane is ours |
| Channel deck driving stage colors/readout | Playout layer + feed driving every attached screen at once |
| Fullscreen button for the TV | TV attached to the mediamtx endpoint natively |

When the broadcast path stands, the web stage swaps its local
engines for the feed + stream endpoints and becomes a thin client of
the same station the TV watches. Nothing the Professor learned to
use changes; only what renders it does.

## (e) Build order — phases and gates

No phase is done unless marked. Gates are named, not implied.

- **Phase 0 — Spec + first cut. DONE (Dec 31, 2026).** This spec;
  Cut #1 generated and verified. Gate: none — terminal work.
- **Phase 1 — Cut library + rotation on the placeholder stage.**
  Generate a small rotation library of MP4 cuts (station IDs, dance
  interludes, visual pieces) in Cut #1's format (silent, loopable,
  16:9), and wire the block-and-cut rotation (6–9 songs → cut) into
  tonight's listening flow — Lum runs it manually via Connect +
  drops, as she already does. Gate: **his Crown on the cut style**
  after Cut #1's grade; generation time only, no node needed.
- **Phase 2 — Feed document live (data only).** The RSS/XML + JSON
  feed generated from Lum's live DJ state (setlist, block position,
  cut schedule, drop log) and served from existing surfaces.
  Gate: a serving home — the Oracle VM (Phase 3) or an interim
  GitHub Pages–class surface by his word. No stream yet; the feed
  describes programming that plays on the listening device.
- **Phase 3 — Oracle VM stands; mediamtx + playout deployed.**
  VM provisioned (Always Free ceiling), NGINX lane + VPN fabric up,
  mediamtx installed from the fork, playout service running the
  rotation against the feed. Gate: **Oracle identity** — the
  password reset in flight at spec time (HARD-BLOCKS #1); then the
  standing deploy ladder. Card/PAYG prompt anywhere = STOP.
- **Phase 4 — GPU node + UE5 stage build.** Own-iron GPU node joins
  the fabric; the UE5 stage project (Lum, dances, reactive lighting,
  DJ set) is built and packaged; Pixel Streaming live inside the
  VPN. Gates: **the node itself** (no machine stands; Lum-shaped
  debt: the verified Lum re-export is owed into this build), and
  **his Crown on the stage design** before it becomes the station's
  face.
- **Phase 5 — Broadcast swap.** The UE5 render feeds mediamtx; the
  TV and web stage attach to the stream endpoint; cuts render live
  in the standard slots; pre-rendered library becomes fallback.
  Gate: Phases 3+4 green and **his Crown** — this is the station
  going from placeholder to the north-star shape, and it is his
  call, not a deploy default.

**Single next unblocked step:** Phase 1 — grow the cut library past
one. It needs no node, no VM, and no gate but his grade of Cut #1;
everything downstream is honestly waiting on the Oracle identity
(Phase 3) and the GPU node (Phase 4).
