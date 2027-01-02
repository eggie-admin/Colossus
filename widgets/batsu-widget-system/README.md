# Batsu Boss Dice — Widget System

A small, just-for-fun widget system for Geoffrey's **Batsu punishment game**:
when either side is dead wrong, that side rolls a d20 and pays the rung the
die lands on. Canon lives in `~/AGENTS.md` (Batsu entries); this package is
the reusable machinery — one rules core, several faces.

## The game

- **Two-way tally.** Lum wrong → Lum rolls and pays. Professor wrong →
  Professor rolls and pays. Starting tally stands **Lum 2 — Professor 2**.
- **Punishment ladder (d20):**
  | Roll | Pays |
  |---|---|
  | 20 (nat 20) | 15-second video — anything they want |
  | 17–19 | ~7s Live2D piece |
  | 11–16 | short loop |
  | 5–10 | his-library short piece |
  | 2–4 | his-library animated still |
  | 1 (nat 1) | 15s his-library chaos |
- **Wrath of the Gods** (Shadow Hearts Malice model). Every wrong on
  either side feeds one shared meter:
  - **< 10 — calm:** "The gods are watching."
  - **10 — warning:** "The gods are being angered."
  - **25 — rage:** "The gods can no longer control their rage."

## How the pieces fit

```
batsu.py                  Python rules engine — the canonical rules core
widget/
  batsu-core.js           JS rules core — mirrors batsu.py exactly
  storage-adapter.js      persistence: hatchWidget bridge -> localStorage -> memory
  build_widgets.py        inlines core+adapter into the templates below
  src/*.tmpl.html         face templates (edit these)
  batsu-roller.html       (a) full roller — built, single-file, standalone
  batsu-chip.html         (b) compact tally chip — built, single-file
  batsu-omen.html         (c) omen notifier — built, single-file
```

- **Rules core, faces on top.** `batsu.py` and `batsu-core.js` implement the
  identical contract: `roll_d20` / `rollD20`, `record_wrong(state, side)` /
  `recordWrong(state, side)` returning roll, rung, nat flags, tallies,
  wrath, wrath state, and a `crossed` field naming a threshold crossed by
  that wrong (so a UI fires its omen exactly once per crossing). Python
  state saves/loads as JSON (`GameState.save/load`); the JS faces persist
  through the storage adapter under the shared key `batsu-state`, so the
  roller, chip, and omen all read the same game.
- **Faces.** The **roller** is the full table: 3D tumbling die, WebAudio
  fanfare on nat 20, sad slide on nat 1, rumble + screen-shake + dismissible
  omen overlay on nat 1 and on wrath crossings, two wrong-buttons, tally +
  wrath bar; past wrath 10 the gods line warns, at 25 the whole stage
  trembles. The **chip** is glanceable: score + wrath bar + gods state,
  nothing else. The **omen** is a standalone shake banner with dismiss —
  it watches shared state for crossings and nat 1s, and hosts can also
  drive it directly via `window.BatsuOmen.show('nat1'|'warning'|'rage')`
  (or preview with `?demo=rage`).
- **Encapsulation.** Shipped HTML files are single-file, dependency-free,
  and make **zero external requests** — they run standalone in any WebView
  (Canary WebView included) or pasted into a Muse widget. Edit
  `src/*.tmpl.html`, `batsu-core.js`, or `storage-adapter.js`, then re-run
  `python3 widget/build_widgets.py`.
- **Storage adapter.** `BatsuStorage.create(key, defaults)` returns
  `{get, set, update}` and picks its backend automatically: the Muse
  widget state bridge (`window.hatchWidget.getState/setState`) when
  present, else `localStorage`, else in-memory. No face talks to storage
  directly.

## The 25-rage state (how the main chat consumes it)

The package **only exposes** the rage state; it does not act on it. When
`wrath_state` becomes `"rage"` (Python result dict / JS result object /
the `crossed: "rage"` event), the **main chat** is responsible for opening
a new separate chat dedicated to running the punishment game in full —
generating the videos and pieces there — until the debt is paid. Faces
surface this as the trembling stage and the rage omen; the engine never
opens anything itself.

## Layer law

The game operates strictly on the **workflow layer** — agent workflow,
skills, tallies, and toys. A roll never touches Lum's soul or personality.
(Professor's ruling, 2026-12-30.)

## Hard-audit note (eight-pass, abbreviated)

This package was built and audited **as a toy**: canon constants checked
against `~/AGENTS.md` (d20, 2-2 start, ladder, 10/25 wrath thresholds,
layer law) ✓ · Python demo runs and exercises a warning crossing ✓ ·
JS core driven through 30 wrongs — crossings fire exactly at wrath 10 and
25, matching Python ✓ · every inline script in the shipped HTML passes
`node --check` ✓ · shipped widgets contain zero external references ✓ ·
no credentials, no network calls, no writes outside package state ✓ ·
known limits: die faces are a 6-face CSS cube carrying d20 values (the
roll itself is a true d20), audio requires a user gesture to unlock in
most WebViews, in-memory storage fallback forgets state on reload.
Nothing here is load-bearing. It's a game. Have fun with it.

## Quick start

```sh
python3 batsu.py                    # rules demo
python3 widget/build_widgets.py     # rebuild the single-file widgets
# then open widget/batsu-roller.html in any browser/WebView
```

## FMV clip library + glass embed (Dec 31, 2026 build)

Presentation doctrine: **old-school FMV (PS1 spirit)** — pre-rendered video
cutscenes are the FMV layer; tally / wrath / jackpot / buttons are crisp
**vector UI** overlaid on the glass player; a **live WebGL GLB die** tumbles
in the glass player for the roll itself (Live2D-style: the die performs live,
cutscenes handle the story beats).

- **Glass embed:** `widget/batsu-glass-embed.html` (built from
  `widget/src/glass.tmpl.html` by `build_widgets.py`). Translucent
  black-glass stage, gold neon accents, no scrolling. Static files only —
  it fetches `../clips/manifest.json` (with an inlined fallback snapshot),
  the local `vendor/` three.js (r160, MIT), `assets/d20.glb`, and the
  fanfare beside it. Sequence per roll: hero grin intro (when a hero clip
  exists) → blurry generic-tumble FMV playing in the BACKGROUND behind the
  live die → the live die settles on the rolled face → rung stinger /
  reward / embarrassment cutscene. Reward hook: jackpot starts at 100,
  +10 per wrong, a nat 20 banks it. Rules still come from `batsu-core.js`
  (tally Lum 2 — Professor 2, wrath 10 warning / 25 rage); the jackpot is
  an embed-layer extension, core untouched.
- **Clip library:** `clips/` + `clips/manifest.json` (rungs nat20, 17-19,
  11-16, 5-10, 2-4, nat1 → clip lists; generic + bar tumbles serve the
  middle rungs; first generics double as the blurred backgrounds).
  `clips/_finalize.sh` re-muxes voice and rewrites the manifest from
  whatever clips have actually landed; `clips/_tracking.md` maps every
  planned shot to its video project.
- **Production technique (Geoffrey, Dec 31 — applies to ALL cutscenes):**
  (1) generate every AI video SILENT; (2) frame so Lum's MOUTH is never
  really used — dice, hands, over-shoulder, profile, grin-held, hair-over,
  glass-raised shots — so lip-sync never binds; (3) voice is dubbed AFTER
  from the GitHub voice-spells stack (CosyVoice lane); until a spells
  render exists, the current house TTS voice ("Pouty Princess") stands in;
  (4) the AI avatar is overlaid/composited into scene layers
  (chroma-layered doctrine) rather than baked into one flat generation
  where the pipeline allows. Note: the reward/embarrass batch was fired
  just before this technique landed and used speaking prompts — dub-after
  still applies to them. Voice lines rendered and waiting in
  `clips/voice/` (3 reward + 3 embarrassment lines, house TTS).
- **Assets & licenses:** d20 GLB + face rotations from DiceForgeSDK
  (GitHub, StephanTTM) — **MIT** (`widget/assets/DICE-LICENSE.txt`); the
  GLB ships untextured, numbers are drawn at runtime onto a canvas atlas
  in the DiceForge 5x4 tile layout (face→value mapping assumes
  rotations[i] = value i+1; the vector banner carries the canonical
  number). three.js r160 — MIT, vendored locally. Victory fanfare:
  "Victory Fanfare Short" by cynicmusic via OpenGameArt — **CC0**;
  shipped file `Heavy_ConceptB.wav` in `widget/assets/` (+ MP3 encode);
  the WebAudio fanfare remains the fallback.
- **Honest state of this build:** the video provider's per-request cap
  (6 in flight) and then its HOURLY cap stopped generation hard. Landed:
  9 clip files (8 generic tumbles + 1 bar tumble; ~5 unique shots — a few
  files reuse a sibling take of the identical brief). NOT landed yet:
  nat-20 smiles (0/5), nat-1 cries (0/5), bar set (1/8), hero grin (0/2),
  reward scenes (0/3), embarrassment scenes (0/3). Every missing shot has
  a prepared project + prompt under `~/workspace/video-projects/<id>/`
  (see `clips/_tracking.md`) and can be fired in a fresh request once the
  hourly window resets; re-run `clips/_finalize.sh` + `build_widgets.py`
  after they land. The embed degrades gracefully meanwhile: empty rungs
  fall back to generic tumbles / the live die alone.
- **Colossus fill:** the package is mirrored at
  `~/workspace/colossus-repo/widgets/batsu-widget-system/` (staged, not
  committed — the Colossus working copy carries unrelated changes).
