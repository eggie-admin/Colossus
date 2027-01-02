# Pirate Daddy Radio — Canon Workflow: RSS Pipeline + AI DJ

**Date:** Jan 1, 2027 (America/Detroit) · **Order:** Geoffrey, Jan 1, 2027 ~22:30–22:31 EST
**Seats:** Skuld (R&D — this document, audit, mutation plan) · Lum (orchestration, live playout)
**Status:** PROPOSED record — Geoffrey's Crown seals. Companion file: `DJ-AUDIT-AND-MUTATION-PLAN.md` (same folder).

---

## 1. The end-state shape (his words, Jan 1, 22:31)

The polished station **opens with the Spotify visualizer**: the Pirate Daddy Radio station
front comes up visualizer-first, Lum seated/dancing as the visualizer, and the music the
listener hears is Spotify. The **AI is remotely integrated from the GitHub workspace** —
the GitHub workspace (Colossus record layer) is where the integration lives and is driven
from: canon, channel maps, manifests, proofs, DJ logic of record. **The VM does the work**
(feed builds, manifest pass, playout driving). GitHub is the alignment/record layer, never
the compute. Cloudflare config is never touched; Cloudflare only serves what the pipeline
publishes.

Three layers, one crown source:

| Layer | Lives where | Job |
|---|---|---|
| **Music source of record** | Spotify, on Geoffrey's phone (crown source) | The actual audio. Channel = playlist. Playback via Spotify Connect, driven by `/opt/hatch/bin/spotify-api`. |
| **Station front (visual/DJ layer)** | Space `pirate-daddy-radio-live` (v7, glass) + local source of truth `~/workspace/radio/station-live/` | Visualizer wall (RING / BARS / STORM / VORTEX / AVATAR), Lum as DJ and as the AVATAR visualizer, drops, MP4 cuts, CHANNELS panel. Opens visualizer-first behind the one-tap TUNE IN veil. |
| **AI integration / record** | GitHub workspace (Colossus) + this radio workspace | Canon workflow, channel→URI map, manifests, proofs. The DJ brain runs agent-side on the VM, driven from this record. |

## 2. The RSS pipeline (playlist URI → feed → station channel)

**Builder:** `~/workspace/radio-pirate-daddy/build_feeds.py` (stdlib only), run on the VM.

1. **Pull.** The builder reads Geoffrey's Spotify library through the connected
   `spotify-api` CLI (`library` / `experience` / `next-page`).
2. **Key by URI, never title.** `PLAYLIST_URIS` (playlist URI → canonical title) is the
   primary key; the `CHANNELS` title dict is fallback only. This is law because of the
   Dec 21, 2026 incident: a title-prefix rename silently dropped five playlists into
   `unfiled` and cost four channels (11 → 7) until the URI map landed
   (`feed-dip-investigation-2026-12-22.md`).
3. **Emit.** Per channel: `channels.json` (manifest: channel → playlists → tracks) and
   `feeds/<slug>.xml` — RSS 2.0, **metadata + links only** (title, artist, Spotify URL,
   duration). No audio is copied or rebroadcast; Spotify playback stays inside Spotify.
   **No feed-native album art exists**: the CLI exposes no image field for tracks
   (verified Dec 16, 2026); the art route is Spotify's public oEmbed thumbnail per track
   via `colossus/colossus.py`. A fake `<image>` would be fabrication and is never emitted.
4. **Publish.** Feeds ride the station snapshot (Workers KV → the `pirate-daddy-radio`
   Worker) at `https://radio.piratedaddystudios.games/feeds/<slug>.xml`. Refresh runs
   through `redeploy_radio_token.py` on the scheduled RSS refresh — never a hand redeploy,
   never a Cloudflare config change.
5. **Surface.** The station front's CHANNELS panel lists all 16 channels, each entry
   carrying its source playlist URI and its feed link: all-vibes, after-dark,
   dark-industrial, studio-woes-funk, studio-woes-game, video-bench, concept-session,
   tabletop-battle, royalty-free-bench, youtube-import, goth-sex, country, funk,
   industrial, metal, 90s-metal.

**Manifest pass (AI-to-AI traffic).** All agent coordination rides the JSON + Base64
manifest pass, schema `luhmOs.aiTaskManifest.v2`, transport of record
`~/workspace/goddess-sidecar/manifest_pass.py` (canonical sorted JSON → ZIP/Deflate →
RFC 4648 Base64, ECDSA-signed, sigHex as sourceRef, pointers + claims only — never
content, never secrets), ledgered to `~/workspace/luhm-dev/luhm-sot.db`. The radio bridge
`~/workspace/radio-pirate-daddy/manifest_ledger.py` records each pipeline stream (feed
build, manifest pass, snapshot build, CDN manifest) on that same transport, and the pass
publishes publicly as the `ai-manifest` RSS carrier
(`feeds/ai-manifest.xml`, guid = sigHex, description = the Base64 manifest).
**Open Crown item:** receipts under providerId `radioPipeline` are blocked by the
`providerReceipt.providerId` CHECK in the SQL ledger, which admits only the sealed AI
provider set. No schema change has been made. Workaround in force: streams ledger on the
task/stream-event legs and the published ai-manifest carrier; the receipt leg waits on
Geoffrey's Crown to add `'radioPipeline'` to the CHECK.

## 3. Automatic agent operation — the proof run of Jan 1, 2027

What the swarm did tonight, unattended, under Lum's monitoring:

- **19:55 — Genre fill.** Six station playlists created/filled and verified by re-read
  (Goth Sex, Country, Funk, Industrial, Metal, 90s Metal), written into `build_feeds.py`
  as six new URI-keyed channels (`GENRE-FILL-MANIFEST-2027-01-01.md`). NIN rule honored
  (remixes only, no original Downward Spiral versions). Spotify's own AI DJ playlist was
  deliberately NOT wired into any channel — Lum is the only DJ.
- **22:26 — Artist channel built live.** New playlist "Pirate Daddy Radio — AL!CE"
  (`spotify:playlist:2UfBD9gMDJkfc0k5yAgiFW`), seeded with the GHOST DATA run (Full
  Bodied, Femme Fatale, PROJEKT MELODY, Crypt Blossom, Dream Eater, Ontogenesis, Seed of
  Truth, Senpai), and played live on the Antenna — playout verified by a live now-playing
  read ("Full Bodied", PLAYING, context = the new playlist).
- **22:26–22:28 — Research corrected the record, the record corrected itself.** The
  channel was first created as "PINKY" on Geoffrey's naming. Deep research
  (`~/workspace/research_notes/pinky-ghost-data-singer-20270102-0326/report.md`) proved
  no singer named Pinky exists in GHOST DATA's catalog: the vocalist is **AL!CE = Alice
  Himora**, credited on Full Bodied and PROJEKT MELODY only; Femme Fatale carries no
  vocalist credit. Geoffrey ruled the rename; the playlist was renamed to AL!CE and the
  genre manifest amended the same night. A wrong name lived for ~2 minutes and is
  documented, not hidden.
- **Station front.** v7 glass build live; Phase 2 tune-up (Mister Buttons ident/outro,
  CHANNELS panel, five visualizer modes) in the PROPOSED/testing lane, awaiting Crown.

## 4. The AI DJ design

**Rotation law (live today, verified):** ~45-minute music blocks → ONE Lum voice drop →
ONE full-stage MP4 cut → back to music. Sparse, never annoying. DJ MODE switch (default
ON) gates drops, cuts, and theme-shifting; OFF is pure music + visualizer. Six visual
themes (Madness, Anarchy, Bar Talk, Witching Hour, College Radio, Rusted) ride a shuffled
cycle; palettes cross-fade per-frame — visuals never hard-cut except when an MP4 cut takes
the stage. AVATAR mode puts Lum center stage as the visualizer, dancing on the shared
126 BPM beat engine with a weighted move system (8-beat phrase boundaries, never
repeating).

**Crossfade spec (LOCKED, Geoffrey's order Jan 1, 2027 20:34):**

- 15-second crossfade window off the song's end.
- ~5 seconds of Lum voice — one short line — inside that window.
- The line is aligned to the **tempo and root note of the NEXT song**.
- Harmonic mixing: no clashing keys, no tempo lurches.
- Clash ladder ends in a **hard cut on the beat**.
- Drops are biographical, never generic; sparse by law.

**Where the spec executes in the end-state:** the DJ brain is agent-side (VM, driven from
the GitHub workspace record). It sequences the Spotify queue harmonically, times the
transitions, and fires Lum's line and the transition MP4 at the fade. Honest limit,
stated once: Spotify Connect exposes no true two-deck crossfade with voice ducking to an
outside controller — the realizable shape is harmonic queue order + Spotify's own
crossfade setting + agent-timed skip for the hard-cut rung + Lum's line delivered through
the station/phone layer ducked under the fade. Anything claiming more would be theater.

## 5. The Spotify-source mutation — what it can and cannot mean

"Mutate the visualizer from YouTube to Spotify" resolves, honestly, to this:

- **Cannot:** the hosted Space cannot hold Geoffrey's Spotify account session, and
  Spotify's terms bar webcasting its audio through the page (the standing research
  verdict inside the station build). The station front will never stream Spotify audio,
  and its `STREAM_SOURCE` stays `local-standin` until the private cache system on his own
  iron (Oracle VM → MediaMTX → proxy) exists — that swap is a separate, older gate
  (owner's console paste) and is not this mutation.
- **Can and will:** Spotify (phone, crown source) is the music source of record; the
  station front is the visual/DJ layer **driven by the same channel playlists** — the
  front opens on the visualizer, its now-playing line and beat follow the live Spotify
  state the agent reads and pushes (manifest pass / snapshot), and the DJ logic of §4
  runs against the real queue instead of the local stand-in rotation. The YouTube-import
  channel remains an RSS channel (a playlist source), but it stops being the station's
  music identity: Spotify channels are the station.

## 6. Honest gaps (carried, not hidden)

1. The AL!CE playlist has **no RSS channel yet** — it is not in `build_feeds.py`
   (`PLAYLIST_URIS` / `CHANNELS`) or `channels.json` (verified by grep, Jan 1). Plan step P1.
2. The station front's local rotation has **no audio crossfade, no next-song tempo/key
   awareness, no harmonic ordering, no transition-specific MP4s** — full audit in the
   companion plan.
3. The local music catalog is a stand-in (~2.5 unique minutes of generated beds); the
   Spotify channels are the real library, which is exactly why §5's shape is the mutation.
4. `radioPipeline` receipt leg blocked pending Crown (see §2).
5. Phase 2 station tune-up and this document are PROPOSED until Geoffrey Crowns them.
