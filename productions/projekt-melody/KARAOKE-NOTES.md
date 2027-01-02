# KARAOKE NOTES — PROJEKT MELODY (primary) / Femme Fatale (parked variant)

Built Jan 1, 2027. Canon law held throughout: **soft subtitles only** — these
are sidecar files, never baked into picture. The .ass is the karaoke master;
the .srt is the plain twin for players that can't do \k sweeps.

## Deliverables

| File | What |
|---|---|
| `projekt-melody-karaoke.ass` | Karaoke-timed ASS, word/syllable `\k` highlight, 22 lines, glow underlay layer |
| `projekt-melody-karaoke.srt` | Same 22 lines, same windows, plain text |
| `karaoke/build_karaoke.py` | The builder (master lines + whisper JSON in → sidecars out) |
| `karaoke/transcribe.py` | faster-whisper runner (word timestamps) |
| `karaoke/whisper-pm-anchored.json` | Whisper pass on the anchored bed (reconciliation source) |
| `karaoke/check-1..3.png` | libass render-verification stills |

## Timing source — what the karaoke is built against

- **Bed:** `assets/projekt-melody-bed-headanchored.flac` (117.48 s). Timebase
  **A** = this file's own clock, head anchored (dead air 0.00–3.89 kept;
  first sound A 3.89). All subtitle times are in A.
- **Line windows:** `projekt-melody-lyrics-timed.md` — the Professor's screen
  recording (Spotify lyrics view) read frame-by-frame by the processing
  agent. This is the timing master, per his ruling. Its own stated accuracy
  is ±1.5 s; treat this karaoke pass as draft-grade to that tolerance.
- **Reconciliation:** faster-whisper (small, int8, CPU) was run on the
  anchored bed for word-level shape inside the master windows. Whisper's
  absolute timing on this track runs ~1–3 s later than the frame-read
  windows in several places and its text is heavily garbled (dense,
  processed vocal), so it was used ONLY where its in-window word count
  matched the master line (2 of 22 lines: #10 "I'll be your Kouhai",
  #17 "All the things from your dreams"). Every other line's word/syllable
  sweep is distributed proportionally by syllable weight across the master
  window. Master windows were never moved on whisper's say-so.
- **Bar snap:** per the PACING-MAP karaoke tie-in, line boundaries were
  snapped to the beat grid (first beat A 4.23, bar = 2.043 s) whenever the
  move was ≤ 0.6 s. Most boundaries moved < 0.35 s.

### Confidence flags (read before grading the piece against these)

- **Line 2 "Do you crave me?"** — weakest line. The master window
  (A 29.9–36.9) is when Spotify showed the line current, but whisper hears
  the phrase sung at A ~36.1–38.2, and the master's own frame note
  ("boldest line at song 0:34" = A ~35.9) agrees with whisper. The event
  spans the master window; if the sung phrase truly sits at its end, the
  sweep will feel early. Flagged for the Professor's ear on the next pass.
- **Lines 9–16 (the kouhai/senpai block)** run ~1 line/second in the master
  itself; after bar-snapping and non-overlap clamps, some events are as
  short as 0.4–0.65 s (lines 10, 12, 14). Sweeps there are fast — faithful
  to the master, but the tightest part of the file.
- **Line 1 "Baby"** is one sustained note across A 4.23–29.90; its \k fill
  is a single 25.7 s sweep. That's what the song does; it will read as a
  slow burn-in, not a bug.
- **Line 21 "Open wide"** was not caught on any sampled frame of the
  recording (per the master file) — placed by lyric-sheet sequence inside
  the glitch break. Lowest verification of any line.
- Whisper also "heard" a segment at A ~62.9–65.7 inside what the master
  marks as instrumental (♪) — treated as a whisper hallucination, ignored.

## Styling (canon karaoke law)

- Canvas: PlayRes 3840×2400 (the piece's 16:10 master). Bottom-centre,
  MarginV 190/2400 ≈ 8% — text sits UP in the platform safe area, clear of
  TikTok/IG/FB GUI chrome.
- **BBC-style treatment:** bold type, white sung fill, thick black outline
  (7 px at this PlayRes), soft black shadow, plus a magenta **glow
  underlay** (second event layer, `\blur8`, 30%-alpha violet-pink, gentle
  fade) under every line — the blue↔magenta palette from his visualizer
  reference.
- Karaoke sweep: unsung text renders in dim violet-grey (secondary
  colour); the `\k` sweep turns each syllable chunk bright as it's sung.
  Syllable splits are hand-checked for this lyric set (cir-cuit-ry,
  O-ver-load-ing, Mul-ti-thread, se-cu-ri-ty, Kou-hai, Sen-pai, …).
- **Three fonts, intermixed:** lines rotate Liberation Sans Bold →
  DejaVu Serif Bold → Liberation Sans Bold Italic (pale-pink tint).
  Simplification, stated honestly: canon says three fonts intermixed *per
  thought*; the rotation is applied per line across each section rather
  than mixed inside a single line, which keeps the sweep legible. If the
  render machine lacks these exact fonts, libass/players substitute —
  the picks are metric-common families chosen for that reason.
- **Verification:** rendered with ffmpeg/libass over a dark canvas at
  A 38.5 / 53.5 / 98.5 (`karaoke/check-1..3.png`): sweep position mid-line
  correct in all three, fonts rotate as designed, no overflow, glow reads
  as a halo, text sits in the safe area. PASS.

## Femme Fatale — PARKED VARIANT (status: method proven, no sidecars)

The Femme Fatale karaoke was **not** built, deliberately. Two
faster-whisper passes over `assets/femme-fatale-bed-trimmed.flac`
(plain, then lyric-prompted with the Velvet Underground sheet as
`initial_prompt`) each recovered only a single fragment — the model
classifies nearly the whole track as non-speech (the vocal sits too
processed/low in GHOST DATA's mix for whisper-small on this bench).
Writing sidecars would have meant pasting the published VU lyrics onto
guessed timings, which is fabrication, not transcription. The pipeline
(builder + styles + snap) is song-agnostic and proven on PROJEKT MELODY;
the FF variant un-parks the moment a usable timed-lyric source exists —
ideally the same trick as this song: a screen recording with the Spotify
lyrics view open. Raw attempts kept at `karaoke/whisper-ff.json`.

## Re-derivation — when the Professor's NEW recording lands

The song may swap; the pipeline reruns cleanly. Order of operations:

1. Processing agent demuxes the new recording → head-anchored bed
   (TRIM LAW: head never cut, tail only) + frame-read timed lyrics
   (`<song>-lyrics-timed.md`, new timebase) + PACING-MAP section with the
   new beat grid.
2. Transcribe the new bed:
   `~/.venvs/karaoke/bin/python karaoke/transcribe.py <new-bed.flac> small karaoke/whisper-<song>.json novad`
   (VAD stays OFF — the Silero VAD zeroed out this material entirely;
   see Tooling notes.)
3. In `karaoke/build_karaoke.py`: replace the `LINES` table with the new
   timed-lyrics windows, set `FIRST_BEAT` / `BAR` from the new pacing
   section, extend the `SYLLABLES` map for the new vocabulary, adjust the
   output filenames + ASS title.
4. Run the builder from the folder root:
   `cd ~/workspace/madness-femme-fatale && ~/.venvs/karaoke/bin/python karaoke/build_karaoke.py karaoke/whisper-<song>.json`
5. Re-run the libass still check at three timestamps (one per section)
   before calling it done; update this file's confidence flags with
   whatever the new master/whisper reconciliation shows.

## Tooling notes (bench quirks, for the next runner)

- faster-whisper 1.2.1 lives in `~/.venvs/karaoke` (pip venv; model
  `small` is cached in `~/.cache/huggingface` — the download completed
  despite HF's anonymous-throttle warning).
- **PyAV is broken for this pairing:** installed av 19.2.0 dropped the
  `metadata_errors` kwarg that faster-whisper 1.2.1 passes to `av.open`.
  `transcribe.py` therefore decodes audio itself (ffmpeg → 16 kHz mono
  float32 → numpy array → `model.transcribe(array)`). Do not "fix" it
  back to file-path input without pinning av first.
- **VAD off, always, for this catalogue:** with `vad_filter=True` the
  PROJEKT MELODY bed returned ZERO segments (healthy audio: RMS 0.257,
  peak 1.07 — the Silero VAD rejected the dense electronic mix wholesale).
- RAM on this box is tight (~1 GB free during the runs); small/int8 is
  the ceiling. `medium` is not cached and was not attempted.
- Cross-check on file: the superseded head-trimmed PM bed aligns at
  anchored +3.84 s exactly (cross-correlated), if any older timing in the
  trimmed timebase ever needs converting.
