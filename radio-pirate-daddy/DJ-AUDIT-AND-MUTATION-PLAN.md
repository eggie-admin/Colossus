# Pirate Daddy Radio — DJ Audit + Spotify Mutation Plan

**Date:** Jan 1, 2027 (America/Detroit) · **Seat:** Skuld (R&D) · **Orchestration:** Lum
**Audited source:** `~/workspace/radio/station-live/index.html` (the Space `pirate-daddy-radio-live` v7 source of truth) + `~/workspace/radio-pirate-daddy/build_feeds.py`
**Benchmark:** the LOCKED crossfade spec (Geoffrey, Jan 1, 2027 20:34) and the visualizer-first / GitHub-workspace-integrated end-state (Jan 1, 22:31).
**Status:** PLAN ONLY — nothing here is applied to the live Space. Every Space edit waits on Geoffrey's grade/Crown.

---

## Part 1 — Audit: current DJ/rotation logic vs the locked spec

| # | Spec clause | What the code does today | Verdict |
|---|---|---|---|
| 1 | 15-second crossfade window off the song's end | Single `<audio>` element; `audio.onended` swaps `src` and plays — a hard switch with a gap, zero overlap. The only crossfade in the file is the **visual** palette lerp (0.045/frame). | **MISSING** |
| 2 | ~5 s of Lum voice, one short line, inside the fade | Drops exist (8 pre-recorded MP3s) but fire only at 45-minute block boundaries as full segments: music stops → drop → cut → music. Never inside a fade, never ducked, never per-transition. | **MISSING** (library exists; placement wrong) |
| 3 | Line aligned to tempo + root note of the NEXT song | No next-song concept: the rotation cannot name the next track's tempo or key. Track records carry only `src`/`title`. The beat engine is a fixed constant (`BPM = 126`). Drops are generic pre-records, not generated against an upcoming track. | **MISSING** |
| 4 | Harmonic mixing — no clashing keys, no tempo lurches | Track order is a uniform Fisher–Yates shuffle (`shuffled()`). No key/tempo metadata exists to order by. | **MISSING** |
| 5 | Clash ladder ends in a hard cut on the beat | No ladder, no beat-quantized cut logic. Track changes happen at file end, off any beat grid but the file's own. | **MISSING** |
| 6 | Generated MP4 transition cuts for fades into the next song | 4 MP4 cuts exist and the full-stage takeover mechanism is verified — but they are block-boundary interstitials played **in fixed order**, not transition cuts generated/selected for a specific fade. No generation pipeline is wired to the rotation. | **MISSING** (mechanism exists; per-transition generation absent) |
| 7 | Rotation format law: ~45-min blocks → ONE drop → ONE cut → music, sparse | Implemented exactly (`BLOCK_SECONDS = 45*60`, `startDropThenCut`, ordered cut rotation). Headless-verified full cycle. | **CONFORMS** |
| 8 | DJ MODE semantics (ON = drops/cuts/themes; OFF = music only) | Implemented and negative-tested (OFF produced zero insertions over a forced skip + full block). | **CONFORMS** |
| 9 | Visualizer-first station: 5 modes incl. AVATAR (Lum dancing), palette crossfade, 4K canvases, percent layout, TUNE IN veil | All present and verified (viz + GL canvases 3840×2160; AVATAR in the 16-beat auto-cycle; move system on 8-beat phrases). Beat is the fixed 126 BPM engine, not the live track's tempo — acceptable for the stand-in, a named gap for the Spotify-driven state (plan P6). | **CONFORMS** (stand-in limits noted) |
| 10 | Mister Buttons ident (start) + outro (end) | Added in Phase 2 tune-up as styled on-stage branding cards (no Buttons media asset existed; none invented). In the PROPOSED/testing lane. | **CONFORMS** (unsealed) |
| 11 | Channels keyed by playlist URI; every station channel has a feed | 16 channels conform. **Exception:** the AL!CE artist playlist (`spotify:playlist:2UfBD9gMDJkfc0k5yAgiFW`, created Jan 1, 22:26) appears **nowhere** in `build_feeds.py` or `channels.json` (grep count 0 in both) — it has no slug, no feed, no CHANNELS panel entry. | **GAP** |
| 12 | Honest playout labeling | `STREAM_SOURCE.mode = 'local-standin'`; the page labels itself "INTERIM LOCAL PLAYOUT". No Spotify audio is webcast (Spotify policy — see canon doc §5). | **CONFORMS** |
| 13 | Manifest receipts for radio streams | Bridge built (`manifest_ledger.py`, dialect v2) and wired to the pipeline stages; receipt writes under providerId `radioPipeline` are rejected by the SQL `providerReceipt` CHECK (sealed provider set only). | **BLOCKED** — Crown item, no schema change made |

**Audit verdict in one line:** the station's *show* (rotation, visualizer, DJ MODE, cuts/drops
as interstitials) conforms; the station's *DJ craft* (crossfade, harmonic order, next-song
alignment, transition media) does not exist yet — today there is no DJ mixing at all, only
sequencing. The mutation below builds the craft agent-side, where the real queue lives.

## Part 2 — Mutation plan (aimed at the end-state: visualizer-first front, Spotify crown source, AI driven from the GitHub workspace, VM does the work)

**P1 — Give AL!CE a feed.** Add `"Pirate Daddy Radio — AL!CE": ("alice", …)` to `CHANNELS`
and the URI to `PLAYLIST_URIS` in `build_feeds.py`; feeds regenerate on the next scheduled
RSS refresh (no hand redeploy). Station-front CHANNELS panel gains the 17th entry — that
edit rides the next Crowned station build, not a solo change.
*Seat: Skuld. Gate: none for the feed (record layer); Crown for the Space edit. Verify: `feeds/alice.xml` exists post-refresh; panel count 17.*

**P2 — Track metadata lane (tempo/key sidecar).** Agent-side on the VM: for each channel
playlist, record per-track tempo + key/root into a DJ sidecar JSON kept in the GitHub
workspace record, sourced from Spotify audio-features where the connection exposes them.
Where a value cannot be obtained, it is written as `unknown` — never estimated, never
invented. Owned/generated files may be analyzed locally (FFmpeg bench) since they are ours.
*Seat: Skuld. Gate: none (read-only enrichment). Verify: sidecar coverage report per channel.*

**P3 — Harmonic sequencer (the DJ brain).** Agent-side queue builder on the VM, driven from
the workspace record: orders the upcoming Spotify queue by key compatibility (Camelot
wheel) and tempo proximity, applying the clash ladder — (a) key+tempo compatible → 15 s
crossfade (Spotify crossfade setting + agent timing); (b) tempo match only → fade covered
by a Lum line (P4); (c) clash → hard cut on the beat (agent-timed skip at the beat
boundary of the outgoing track). Drives Spotify Connect on the phone via `spotify-api`;
Lum monitors and reports. This is where the locked spec actually executes — the phone is
the deck, the agent is the DJ.
*Seat: Skuld builds, Lum runs. Gate: Geoffrey's grade on a live demo block. Verify: logged transition table (from→to, keys, tempos, rung used) per session.*

**P4 — Transition lines.** Per-transition ~5-second Lum lines, biographical, generated
through the GitHub voice-spell stack (never the harness voice designer), written against
the NEXT track (its tempo/root named in the line's delivery notes), fired inside the fade
window and ducked under it via the proven phone route (station layer / VLC read-back
route). Sparse by law: lines ride DJ transition moments, not every track change — this
reading of the spec is flagged for Geoffrey's grade.
*Seat: Yume (voice) + Skuld (timing). Gate: his ear (HARD-BLOCK #7 class — by-ear session). Verify: drop log with next-track alignment noted.*

**P5 — Transition MP4 library.** Generate the fade MP4s ahead of time (house video
pipeline): short Lum-at-the-decks / visualizer sting cuts, themed to the six station
themes, stored with the cuts library and selected per transition by theme + ladder rung —
generation is a library build, never a live render at fade time. On the station front they
play on the AVATAR layer at DJ transition moments.
*Seat: Yume/Aoi. Gate: Crown per batch (his grade on the first three). Verify: library manifest with theme/rung tags; one live fade witnessed.*

**P6 — Visualizer follows the real song.** Station front mutation (Crown-gated Space edit):
the now-playing line and the beat engine's tempo are driven by live Spotify state — the
agent reads now-playing + the P2 sidecar tempo for the current track and pushes state to
the front through the manifest pass / snapshot, replacing the local rotation's labels when
Spotify is the source. AVATAR stays the opening mode: the station opens with the
visualizer, Lum on stage, Spotify underneath.
*Seat: Skuld. Gate: Crown. Verify: front shows the phone's actual track + tempo while a channel plays.*

**P7 — Receipts on Crown.** When Geoffrey Crowns adding `'radioPipeline'` to the
`providerReceipt.providerId` CHECK, flip `manifest_ledger.py` receipt writes live and
backfill tonight's streams. Until then the workaround stands (task/stream legs +
ai-manifest carrier). No schema change before the Crown — stated plainly, not worked around silently.
*Seat: Urd (schema) + Skuld. Gate: Crown only.*

## Blockers, named plainly

1. **`radioPipeline` receipt CHECK** — his Crown; the only schema-shaped blocker.
2. **Spotify's platform limits** — no webcast of Spotify audio, no session inside the
   Space, no true external two-deck crossfade. The plan is shaped around them (§5 of the
   canon doc); it does not pretend them away.
3. **Oracle/private-cache stream** (the older `STREAM_SOURCE` swap) — still gated on the
   owner's console paste (HARD-BLOCK #1 class). Independent of this mutation; the Spotify
   shape does not wait for it.
4. **By-ear gates** — transition-line delivery and any tempo/root call his ear must rule
   on stay his; the plan stages candidates, it does not seal them.
