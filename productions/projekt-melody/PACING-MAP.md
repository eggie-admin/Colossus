# PACING MAP — GHOST DATA "Femme Fatale" (the Professor's pacing reference)

Built Jan 1, 2027 from his screen recording. His ruling: this recording's timing is
the beat/pacing reference for the montage — "a little off, tighten it up, we're
more professionals." Everything below is the tightened version.

## Source recording — probe facts

- File: `~/workspace/user/media_library/video/73/733e6ed5a08674a0e8243e6ce217f6e8f6645401991be5da92671db103e3551e.mp4`
- Container duration 124.62 s · Video: H.264, 460×822, ~57 fps (the visualizer canvas, see §5)
- Audio: AAC LC, 48 kHz stereo, 124.40 s, starts at +0.085 s in the container
- Player UI in the frames confirms the recording started at the song's 0:00 —
  song position ≈ recording time (video 0:08 → song 0:08; 0:24 → 0:24; 1:00 → 1:00).
  The full track runs 4:40; the recording captured song ~0:00–2:05.

## Files produced

| File | What |
|---|---|
| `assets/femme-fatale-bed.flac` | Full demuxed song audio, lossless (25.0 MB) |
| `assets/femme-fatale-bed.mp3` | Full demux, working MP3 copy (VBR q2, 3.4 MB) |
| `assets/femme-fatale-bed-trimmed.flac` | **Trimmed bed — the working file** (117.87 s) |
| `assets/femme-fatale-bed-trimmed.mp3` | Trimmed bed, MP3 copy |

## Trim log — dead noise removed (his order)

Silence detection run at −45 dB (≥1.0 s) and −35 dB (≥0.5 s):

- **Head: cut 1.00 s.** Dead air 0 → 1.046 s below −35 dB (recorder start-up /
  pre-play quiet). Trim point set at 1.00 s so the bed opens a breath (~0.05 s)
  before the first sound.
- **Tail: cut 5.53 s.** Music ends at 118.87 s (untrimmed timebase); pure silence
  118.867 → 124.395 s. Trim point set at 118.87 s.
- **Middle: nothing cut.** No dead stretch ≥0.5 s below −35 dB anywhere in the body.
- Result: 124.40 s → **117.87 s**.

**Timebases:** `T` = trimmed-bed time (used everywhere below).
Recording time = T + 1.00 s. Song position ≈ T + 1.00 s.

## Beat grid (analysis of the trimmed bed)

- **Tempo ≈ 99.4 BPM** (autocorrelation of the spectral-flux onset envelope;
  treat as ±1 BPM). Beat period **0.604 s**. First beat ≈ **T 0.58 s**.
- Grid tolerance ±0.1 s; tempo may drift a hair over the full 117.87 s — re-snap
  locally per section instead of trusting one global offset.
- Bar (4/4) = **2.415 s** · 2 bars = **4.83 s** · 6 bars = **14.48 s**.

## Energy map (trimmed timebase T)

| T | Section | Level |
|---|---|---|
| 0.00–2.00 | Intro sting / quiet build | RMS ~0.06 |
| **2.00** | **OPENING HIT** — full energy arrives | RMS 0.06 → 0.23 |
| 2.00–~77 | Full-energy plateau | RMS ~0.24 |
| ~77–97.7 | Breakdown (song strips back) | RMS ~0.05–0.07 |
| **97.75** | **FIRST BIG DROP** — largest energy jump in the bed, beat-snapped **T 97.78** (song ≈ 1:38.8) | RMS 0.07 → 0.21 |
| 97.75–117.87 | Post-drop plateau (eases after ~T 110) | RMS ~0.19–0.23 |

## Tightened cut map — montage

His grammar: 5 s cuts (bumper → mill → phone → fight/drive) into a ~15 s Femme
Fatale section that starts with a BANG at the door. Two professional fixes:

1. **Nominal 5.00 s cuts are 8.28 beats — off-grid.** Snap every cut to whole
   bars: each "5 s cut" becomes **2 bars = 4.83 s**, cuts landing on bar lines.
2. **The true drop sits at T 97.75**, far past a ~30 s front. Radio-edit the bed:
   the front rides the build, and the bed **jump-cuts to the drop at the door** —
   the bang IS the drop transient, exactly on the door-open frame.

| Picture (montage timeline) | Length | Bed segment | Notes |
|---|---|---|---|
| 0.00–4.83 Bumper (Mr. Buttons / Pirate Daddy) | 2 bars | T 0.00–4.83 | Opening hit (T 2.00) lands inside the bumper — branding with teeth |
| 4.83–9.66 Mill exit | 2 bars | T 4.83–9.66 | Cut on bar line |
| 9.66–14.48 Phone look | 2 bars | T 9.66–14.48 | Cut on bar line |
| 14.48–19.31 Fight → drive → door approach | 2 bars | T 14.48–19.31 | Door opens on the final beat |
| **19.31–33.79 FEMME FATALE / Lum section** | **6 bars ≈ 14.5 s** | **jump-cut → T 97.75–112.23** | **Starts on the DROP (T 97.78)** — bang, music kicks, AI Lum assets enter |
| after 33.79 | — | post-drop bed in reserve to T 117.87 | Room for the UE5/FO4 closing shots to breathe |

Long-form option (for the 2-3-2 arc development): the bed also supports running
it straight — build T 2–77 under the front, the breakdown T 77–97.7 under the
exhausted arrival, drop T 97.75 for Lum's entrance. Flagged, not chosen.

## Phone-cling draft — bed now available

The trimmed bed (`assets/femme-fatale-bed-trimmed.flac` / `.mp3`) is cleared for
the phone-cling draft's bed-lay pass, replacing the logged Spotify gap. Lay
dialogue over the plateau, duck under voices; if the cling piece wants an
entrance hit, the opening hit (T 2.00) and the drop (T 97.75) are both mapped.

## §5 — VISUALIZER SPEC (from the recording's canvas — for our station build)

What plays behind the song in the recording is a full-screen portrait
**AI-animated avatar film** (Spotify Canvas treatment). Spec to recreate it for
Pirate Daddy Radio's own visualizer:

- **Subject:** one character only — the AI-edited Lum avatar (horned demon-girl:
  glowing violet horns, red crystal forehead/chest gems, red eyes, flame hair,
  heart-cut bodysuit). No text, no logos, no UI inside the visual itself.
- **Framing/camera:** one continuous slow drift, no hard cuts. The loop travels:
  extreme face close-up (0:03) → bust portrait (0:08–0:24) → chest-up with
  pendant detail (0:45) → full-body standing pose (1:00) → soft close portrait
  (1:25) → low-angle detail shot, legs/thigh tattoo over a starfield floor
  (1:50) → loop. Push-ins, slow pans down/across the figure, gentle scale drift.
- **Palette:** cycles between two washes — deep blue/indigo (early) and hot
  magenta/purple (mid/late). Skin tone shifts with the wash (blue-grey →
  pale lavender). Background stays near-black with nebula/starfield sparkle.
- **Reactive elements:** glow/bloom pulses on the horns, eyes and gems; sparkle
  particles thicken in high-energy sections; overall brightness/contrast breathes
  with the track's level. Energy coupling is real: the breakdown (~1:25) goes
  paler, softer, calmer-framed; after the drop the angles get bolder and lower.
- **Motion character:** dreamy and smooth — soft blur, light smear on the drift,
  nothing staccato. The avatar herself is near-still (living-portrait treatment);
  the camera and the light do the moving.
- **Chrome is NOT part of the visual:** the recording's status bar, WhatsApp
  overlay, title/artist block, seek bar and transport controls are phone/Spotify
  UI. Our build drops all of it; the station gets its own lower-third only.
- **"A little off — tighten it up" (his note, applied):** in the reference, the
  pulses and framing changes drift free of the beat. Our version locks to the
  grid in this map: glow pulse on every beat (0.604 s), framing changes ONLY on
  bar lines (2.415 s), palette snap exactly on structural hits — opening hit
  T 2.00, breakdown entry ~T 77, and the drop T 97.78 gets the full snap:
  framing jump + palette flip + bloom flash on the transient, never a frame early.

---

# PROJEKT MELODY — pacing section (added Jan 1, 2027)

GHOST DATA — "PROJEKT MELODY" (feat. AL!CE). The Professor delivered this
second screen recording as the karaoke + pacing master for the piece: the
lyrics view is the karaoke timing source, and the Canvas sway (two anime girls
rocking back and forth) is the stated pacing/motion vibe for the visualizer
treatment. Timed lyrics live in `projekt-melody-lyrics-timed.md`.

## TRIM LAW (Professor's ruling, applies to this pass and every pass)

**The HEAD is never touched — it is the anchor. Trim the TAIL only.** All
pacing below is expressed in the head-anchored timebase (`A`), where A 0.00 is
the first frame of the demuxed bed, dead air included. The first-sound offset
is noted inside the map (A 3.89) instead of being cut away. (The earlier
head-trimmed `projekt-melody-bed-trimmed.*` files still exist in `assets/` but
are NOT the reference; the head-anchored files are.)

## Source recording — probe facts

- File: `~/workspace/user/media_library/video/b6/b6f55b57509d834544d2381116a805cc8d7098345d012bf6d10d2eefe39c38c7.mp4`
- Container duration 123.99 s · Video: H.264, 480×1040, ~60 fps (Now Playing
  Canvas, then full-screen lyrics view from ~0:15 song time; back to Now
  Playing ~1:12)
- Audio: AAC LC, 48 kHz stereo, 123.75 s, starts at +0.218 s in the container
- Player UI confirms playback began ~2 s into the recording; on-screen clock
  is the ground truth for song position. Full track is 3:42; the recording
  covers song ~0:00–1:55 (he stopped it at 1:53, mid-breakdown).

## Files produced

| File | What |
|---|---|
| `assets/projekt-melody-bed.flac` | Full demuxed song audio, lossless (23.0 MB) |
| `assets/projekt-melody-bed.mp3` | Full demux, working MP3 copy (VBR q2, 2.6 MB) |
| `assets/projekt-melody-bed-headanchored.flac` | **Head-anchored bed — the working file** (117.48 s): head untouched, tail cut at A 117.48 |
| `assets/projekt-melody-bed-headanchored.mp3` | Head-anchored bed, MP3 copy |
| `assets/projekt-melody-bed-trimmed.flac` / `.mp3` | Superseded head-trimmed variant (113.64 s) — kept, not the reference |

## Trim log — TAIL ONLY (per the trim law)

Silence detection at −45 dB and −35 dB (both agree):

- **Head: NOT cut.** Dead air A 0.22 → 3.89 stays in the file as the anchor;
  **first sound at A 3.89** (recorder start-up / pre-play quiet). Every time
  below already accounts for it.
- **Tail: cut 6.27 s.** Music ends at A 117.48; pure silence 117.48 → 123.75.
  Trim point set at 117.48.
- **Middle: nothing cut.** No other dead stretch.
- Result: 123.75 s → **117.48 s**, head intact.

**Timebases:** `A` = head-anchored bed time (used everywhere below).
Song position ≈ A − 1.9 s.

## Beat grid (analysis of the head-anchored bed)

- **Tempo ≈ 117.5 BPM** (autocorrelation of the spectral-flux onset envelope;
  treat as ±1 BPM). Beat period **0.511 s**. Strongest periodicity is the
  **2-beat accent cycle at 0.998 s** (r = 0.81 vs 0.62 for the single beat) —
  the track breathes in 2-beat pairs.
- First beat ≈ **A 4.23** (just after first sound). Grid tolerance ±0.1 s;
  re-snap locally per section.
- Bar (4/4) = **2.043 s** · 2 bars = **4.09 s** · 16 bars ≈ **32.7 s**.
- Structural hits land every ~32 s (16 bars): A 35.6 / 67.6 / ~100 — the
  arrangement's own grid, use it for section cuts.

## Energy map (head-anchored timebase A)

| A | Section | Level |
|---|---|---|
| 0.00–3.89 | Dead air (anchor head — kept, never trimmed) | silence |
| 3.89–~30 | Quiet verse bed — vocals enter over a sparse bed ("Baby" sustained) | RMS ~0.10 |
| ~30–35.6 | Build (energy climbs in steps) | RMS 0.11 → 0.22 |
| **35.6** | **DROP 1** — sharp transient (0.25 s window RMS 0.11 → 0.37), full energy arrives | RMS → ~0.33 |
| 35.6–67.6 | Full-energy plateau 1 — the kouhai/senpai block rides here (song ~0:49–1:00) | RMS ~0.33 |
| ~67.1–67.6 | One-bar dip (RMS falls to ~0.11 for a single bar) | dip |
| **67.6** | **DROP 2** — back in at full energy (largest 1 s jump in the bed, +0.14) | RMS → ~0.34 |
| 67.6–99.8 | Full-energy plateau 2 | RMS ~0.33 |
| **~100.1** | **BREAKDOWN** — energy falls away (RMS → ~0.10); "Love sick / Nimbus" lines and the glitch break live here | RMS ~0.10–0.14 |
| 100.1–117.48 | Breakdown tail, slight lift at the very end — recording stops mid-breakdown at song ~1:55; the song's post-breakdown return is NOT in this bed | RMS ~0.10–0.14 |

## Canvas sway — visualizer motion reference

Measured off the Canvas portion (Now Playing view, video ~2.5–13 s; template
tracking on the left figure's head, 6 fps):

- **One full rock (out and back) ≈ 6.5 s (±0.5 s)** — a slow, lazy
  back-and-forth, not a bounce.
- **Amplitude ≈ 25 px on the 480-wide frame (~5% of frame width)**,
  horizontal, with a small vertical nod (~5 px). Ease in/out at the extremes —
  the girls lean, hang, and come back.
- **The sway is NOT beat-locked:** 6.5 s ≈ 12.7 beats at 117.5 BPM, so it
  drifts against the grid — the same "a little off" character he flagged in
  the Femme Fatale reference. For our station treatment, keep the sway's
  period and amplitude but quantize the cycle to the grid (13 beats ≈ 6.64 s,
  or a clean 3 bars ≈ 6.13 s) so the rock and the pulses agree.
- Tracking window ends when the lyrics view opens (~video 14 s); estimate is
  from the clean Canvas window only.

## Karaoke tie-in

Lyric timing (frame-verified, ±1.5 s) is in `projekt-melody-lyrics-timed.md`,
given in both song time and this map's anchored timebase. Karaoke highlights
should snap to this beat grid the same way the visualizer pulses do: line
changes on bar lines (2.043 s) wherever the sung line allows it.
