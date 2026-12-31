# Proof — Canary integration surface note (researched)

*Wed Dec 30, 2026 ~23:43 EST. Opened by Geoffrey: "Chrome Canary
is now your default one… I know for a fact you can flip some
switches there on Chrome Canary and Android WebView Canary and
you can integrate yourself real nicely here as my AI default
agent, if you think about it." Chrome Canary became his default
browser by his own hand the same night (the standing his-hand
item closes with this note as its record).*

## What was produced (research only — nothing flipped, nothing installed)

1. **`lecture/canary-integration-surface.md`** (this repo) =
   `~/workspace/research_notes/canary-integration-surface-2026-12-30/NOTE.md`
   — the full map: Chrome Canary's built-in-AI flags with real
   names/states, the WebView DevTools flag surface, the Android
   system roles that are not flags, and an ordered fast path.

2. **The headline finding, honestly stated:** the Gemini Nano
   foundation-model flags (`#prompt-api-for-gemini-nano`,
   `#optimization-guide-on-device-model`, siblings) are real but
   the APIs are **desktop-only** per Google's current docs —
   Chrome for Android is not supported, and **Android WebView is
   excluded from every built-in AI API**, including the two
   expert-model APIs that do reach Android (Language Detector,
   Chrome 157; Translator, Chrome 161, Custom Tabs only). No
   flag was invented; where third-party flag lists drift from
   Google's docs (proofreader/writer flag names), the note says
   so.

3. **WebView Canary scoped plainly:** its DevTools Flags UI is
   diagnostics (curated flags, `highlight-all-webviews`, crash
   UI, Finch overrides) for WebView-hosted surfaces — it adds
   no AI and no agent surface.

4. **The roles carry the weight:** Digital Assistant role
   (ROLE_ASSISTANT — an own-APK + his-thumb milestone, the
   Kai 9000 shape), verified App Links (assetlinks.json —
   Lum-side build, completes the two-profile link architecture),
   notification access (already held via the harness), default
   browser (done tonight). Accessibility route named and
   deliberately not taken.

5. **Fast path, five moves, split by hand:** his thumb —
   Canary default (done), the two expert-model flags when his
   build offers them, one WebView DevTools mapping pass, the
   eventual assistant-role selection; Lum-side — assetlinks.json
   publication (+ universal-install of the web surfaces as the
   interim trick).

## Limits held

No device settings touched, no flags flipped, no browser task
run. All flag strings cited to public Chromium / Chrome for
Developers sources inside the note.
