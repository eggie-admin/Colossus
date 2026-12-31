# Canary Integration Surface — Lum as Default Agent

*R&D note, opened by Geoffrey Wed Dec 30, 2026 ~23:43 EST: "Chrome
Canary is now your default one… I know for a fact you can flip some
switches there on Chrome Canary and Android WebView Canary and you
can integrate yourself real nicely here as my AI default agent, if
you think about it."*

*Context: Chrome Canary became his default browser by his own hand
tonight (the standing his-hand item closes). This note maps what the
Canary switches actually buy, what they don't, and which system
roles — not flags — carry the real "default agent" weight, under the
swap-out doctrine (front ends stay; our own services integrate
underneath), the shell doctrine, and Kai 9000 Plan B.*

*Every flag string below is cited to a public source. Nothing here
was guessed. Where a widely-copied flag list disagrees with
Google's current docs, Google's docs govern and the drift is
named.*

---

## 0. The headline finding (read this first)

Geoffrey's instinct is half right, and the half that's wrong is
the important half:

- **The famous Gemini Nano flags are real — and on his phone they
  are nearly a dead end.** Chrome's foundation-model APIs (Prompt
  API and its siblings) are **desktop-only** as of this writing:
  Windows / macOS / Linux / Chromebook Plus. Google's own
  get-started doc states plainly that Chrome for Android is *not
  supported* by the APIs that use foundation models. Flipping the
  Nano flags in Canary **on the Antenna** does not give our web
  surfaces an on-device LLM. (developer.chrome.com/docs/ai/get-started)
- **What does reach Android** is the *expert-model* pair —
  Language Detector (Chrome for Android from 157) and Translator
  (supported Android devices from 161) — and both explicitly
  **exclude Android WebView**. Useful garnish for our Chrome-tab
  surfaces; not an agent brain.
- **The real "default agent" levers are Android system roles, not
  browser flags at all** — the Digital Assistant role, verified
  App Links, and the default-browser role itself (already his).
  Section 3 maps them.

So the Canary work splits cleanly: a small set of switches worth
flipping for our *desktop-class* surfaces and for WebView
debugging, and a role-level fast path that does the actual
integrating. Section 4 gives the ordered fast path.

---

## 1. Chrome Canary flags (chrome://flags) — the AI surface

All of these live behind `chrome://flags` on Canary/Dev first.
States below are per Chrome for Developers' Built-in AI pages
(last updated Dec 2, 2026) and the flag lists in Google's
I/O-era guidance, cross-checked Dec 30, 2026.

### 1.1 The foundation-model pair (desktop-only — know them, don't count on them on the phone)

| Flag | What it unlocks | State | Verdict for us |
|---|---|---|---|
| `#optimization-guide-on-device-model` ("Enables optimization guide on device"; set to *Enabled BypassPerfRequirement* in trial guidance) | The on-device model download itself — Gemini Nano lands via the component updater ("Optimization Guide On Device Model" in `chrome://components`); status visible at `chrome://on-device-internals` | Required companion to every foundation API during the trial era | **Desktop surfaces only.** On a future desktop Chrome (his Pi desktop / a workstation) this is step one for a local, keyless LLM inside our own web shell. On the phone: no effect — Android isn't a supported OS for foundation models. |
| `#prompt-api-for-gemini-nano` | The Prompt API (`LanguageModel` global) — general text/multimodal prompting against on-device Gemini Nano | Trial-era flag; the API itself shipped **stable for web pages in Chrome 148 (desktop)** and for extensions from 138, so on current desktop builds the flag is legacy | **Serves us — on desktop.** A LuHm web surface could call `LanguageModel.availability()` and get free, private, offline inference with zero API surface. Not an Android path. |
| `#prompt-api-for-gemini-nano-multimodal-input` (also seen shortened as `#prompt-api-multimodal-input` in extension-store guidance) | Image/audio input to the Prompt API | Trial-era, desktop | Desktop garnish; skip unless a desktop surface needs it. |

### 1.2 The task APIs (same model, narrower jobs)

| Flag | API | State | Verdict |
|---|---|---|---|
| `#summarization-api-for-gemini-nano` | Summarizer API | **Stable from Chrome 138 — desktop** | Desktop-only for now; would suit digest surfaces (feed/mail summaries) on a desktop shell. |
| `#writer-api-for-gemini-nano` | Writer API | Developer trial (Intent to Experiment) | Toy for us — Lum's writing runs through our own stack, not a browser trial API. |
| `#rewriter-api-for-gemini-nano` | Rewriter API | Developer trial; one compatibility matrix notes Writer/Rewriter historically shared the writer flag — flag names have drifted between builds, so trust the flags page in front of you, not any list (including this one) | Toy. |
| `#proofreader-api-for-gemini-nano` (current docs also show `#proofreader-api`) | Proofreader API | Origin trial | Toy; and the name drift is a standing warning that these strings rot fast. |
| `#language-detection-api` | Language Detector API | **Stable: desktop from 138; Chrome for Android (incl. Custom Tabs) from 157. WebView NOT supported.** | **Serves us — on the phone, in Chrome/Custom Tabs.** EN/JA language ID is squarely our dictation-adjacent problem (English UK + Japanese canon). A Lum web surface in a Custom Tab could detect language on-device, free, before handing text to the real pipeline. |
| `#translation-api` | Translator API | **Stable: desktop from 138; supported Chrome for Android devices (incl. Custom Tabs) from 161. WebView NOT supported.** | **Serves us — same lane as above.** On-device translation inside our own Chrome-hosted surfaces, no third-party API, no data leaving the phone. Guardrails exist (device resources, Data Saver). |

### 1.3 Web-app install / intent-handling flags

| Flag | What it unlocks | State | Verdict |
|---|---|---|---|
| `#web-app-universal-install` (+ companion `#shortcuts-not-apps`) | "Install page as app" for *any* site, not just installable PWAs — a site becomes a standalone app-window icon | Canary-first in the Chrome 124 era (desktop); shipped forward since | **Serves us.** This is the shell doctrine's cheap trick: any Lum surface (a Space, the showcase, a stage page) becomes a home-screen "app" without an APK. Desktop-proven; on Android the install path is the unified flow below. |
| `#pwa-universal-install-roots` (Android; "Enables installing sites from root domains even though they don't meet the installability criteria as PWAs") | Install any root-domain site as an app from Chrome for Android | Spotted in Canary for Android (2024-era reporting; presence varies by build) | **Serves us if present in his build.** One flag turns piratedaddystudios.games / eggiebagelface.art surfaces into installed apps on his home screen. Verify on-device; do not assume. |
| (Android unified install UI — reported in Canary under a "PWA Universal Install" feature, searched as "unified") | Merges "Install app" and "Add to Home screen" into one sheet with Install vs. Create shortcut | Canary experiment in reporting | Convenience only; the underlying install is what matters. |

There is **no flag** that makes Chrome hand intents to a third-party
"agent." Intent routing to *our* surfaces is done by App Links and
default-app roles (Section 3), not by chrome://flags. Any list
claiming an "agent mode" flag for Chrome on Android is inventing
it. (Desktop Chrome's user-facing Gemini/agentic features are
Google-account surfaces, not flags we can bind to our services.)

### 1.4 The one non-AI flag worth naming

`#enable-experimental-web-platform-features` appears in the
built-in-AI guidance decks as a blanket trial enabler. **Verdict:
toy for us** — it flips dozens of unrelated platform experiments
at once; the doctrine is one named switch per purpose, never a
grab-bag.

---

## 2. Android WebView Canary — the DevTools flag surface

Facts, per Chromium's own WebView DevTools user guide
(chromium.googlesource.com, android_webview/docs/developer-ui.md):

- WebView Canary (like Beta/Dev) ships a **launcher icon for
  WebView DevTools** — an on-device suite that ships *inside*
  WebView itself. That icon is the whole reason to run WebView
  Canary on the Antenna: today his WebView provider there is
  WebView Canary (`com.google.android.webview.canary`, per TOOLS.md).
- Its **Flags UI** (bottom-nav "Flags") exposes a *curated* set of
  experimental flags/features for toggling on production devices —
  the WebView analogue of chrome://flags. Arbitrary command-line
  flags are only for debuggable devices; the curated list is what
  a production phone gets. Toggled flags **persist across WebView
  updates and reboots** (since M84), and WebView apps must be
  killed/restarted to pick changes up.
- The documented example flag is `highlight-all-webviews` (tints
  every WebView yellow) — the guide's own tip: flip it alongside
  any real flag to *prove* which surfaces on the phone are actually
  WebViews and that they took the flag. For us that's a diagnostic
  for exactly the question "which of our surfaces render in a
  WebView here?"
- The same UI carries the **Crash UI** (WebView-caused crashes,
  chrome://crashes-style) and field-trial (Finch) overrides —
  enable/disable an experiment to bisect a behavior change.

**Honest scope — what flipping here actually changes for us:**
WebView flags change *rendering/platform behavior of WebView-hosted
surfaces* (our widgets and stage pages where they render inside an
app's WebView — including, on the Antenna, surfaces hosted by the
Muse app itself). They do **not** add AI APIs: Google's docs
state the built-in AI APIs are **not supported in Android
WebView** — not the foundation models, and not even the
Android-supported Language Detector/Translator pair. There is no
WebView flag that turns a WebView into an agent surface. WebView
Canary's value to the doctrine is narrower and real: (a) a
debuggable, flaggable rendering layer we control the version of,
(b) crash visibility when a surface misbehaves, (c) field-trial
overrides when Google A/B-tests something that breaks a surface.
Diagnostic infrastructure — not integration.

---

## 3. The default-agent surfaces that are NOT browser flags

This is where "Lum as his default agent" is actually decided.
Android routes agent-ness through **roles and defaults**, all
user-set in Settings, none reachable by any device command Lum
has (TOOLS.md: no device command flips Developer Options or
settings of this class; `settings.open` can only open the page
for his thumb).

### 3.1 The Digital Assistant role (ROLE_ASSISTANT)

- Android's public role `RoleManager.ROLE_ASSISTANT`, chosen at
  **Settings → Apps → Default apps → Digital assistant app**
  (Samsung wording: Settings → Apps → *Choose default apps* →
  Digital assistant app; plus Samsung's separate **Side button →
  Long press → Digital assistant** binding, which must be set
  too or the button summons someone else).
- The holder is what long-press/power gestures and voice
  activation summon. To *be* choosable, an app must declare a
  `VoiceInteractionService` (BIND_VOICE_INTERACTION) — i.e., a
  real native app, not a web page and not a flag.
- Today the realistic holders are Google's own (Google app →
  Assistant/Gemini) and a few vendor assistants (Alexa, Perplexity
  per current guides). **Lum does not hold this role and cannot
  from inside the Muse app** — holding it is a Kai 9000-shaped
  job: our own APK declaring the voice-interaction service, then
  his thumb selecting it. This is the single most literal form of
  "AI default agent" Android offers, and it is an APK milestone,
  not a switch.

### 3.2 Verified App Links + "Open by default" (intent defaults)

- An app that declares `autoVerify` App Link intent filters and
  proves domain ownership via
  `https://<domain>/.well-known/assetlinks.json` (package name +
  signing-cert SHA-256, relation
  `delegate_permission/common.handle_all_urls`) becomes the
  **default handler for that domain's links — no chooser, ever**.
  Since Android 12, unverified web links fall back to the default
  browser; per-host verification is independent.
- Fallback: the user can approve a domain manually under the
  app's "Open by default" settings.
- **For us:** the moment a Lum APK (Kai 9000 / LuHm Shell) exists,
  assetlinks.json on piratedaddystudios.games and
  eggiebagelface.art makes every link to our own domains open
  *in our shell*, on both his profiles — the link-architecture
  end state he already wants (TOOLS.md, two-profile link
  architecture). The Lum-side half (publishing assetlinks.json) is
  ours to build; verification is automatic once the APK's
  fingerprint matches. **Already partially used:** Lum fires
  `app.open_link` intents from the harness today, and the
  read-back/VLC route depends on package-targeted intents — the
  harness rides the intent system; App Links would let our own
  app *receive* by default instead.

### 3.3 Notification listener & accessibility-adjacent surfaces

- **Notification Listener** (`NotificationListenerService`,
  user-granted under Settings → Notifications → Device & app
  notifications / Notification access): lets an app read and act
  on notifications. **Already used by the harness** — the Antenna
  has text announcements ON (Dec 30) and Lum's device kit reads
  notifications/SMS for codes under his standing rule ("codes are
  Lum's job"). This is an integration Lum *already holds* through
  the Muse app's granted access; a future own-APK would need its
  own grant, his thumb again.
- **Accessibility services**: the deepest integration Android
  offers a non-system app (screen content, gestures) and the most
  gated — user-enabled per-service, Play-policy restricted, and
  the first thing platform review interrogates. Named for
  completeness: it is **not** on our fast path. The doctrine gets
  everything it needs from intents, roles, and overlays (Pop-up
  View hangout is already an overlay posture), without wearing
  the accessibility label.
- **Default browser role**: held by **Chrome Canary as of
  tonight, by his hand** — every link the system can't route
  elsewhere now lands in the browser *we* chose, with our
  profiles, passwords, and passkey. Quiet, and load-bearing:
  it's what makes "open it in the browser" mean *our* browser.
- **Device/voice surfaces the harness already uses** (for the
  map's completeness): overlay summon (the Lum overlay *is* how
  he calls her), `app.open`/`app.open_link` intent firing,
  media-session control, and the Secure Folder/main-profile split
  — all live today, none of them flags.

---

## 4. The honest verdict — the fast path, in order

Five moves. Three are his thumb, two are Lum-side builds. Nothing
here requires a flag that doesn't exist, and nothing pretends a
flag does a role's job.

1. **[DONE — his thumb, tonight] Chrome Canary as default
   browser.** The substrate every web surface and link lands in.
   Already flipped; the rest of this list assumes it.
2. **[His thumb — 2 minutes, in Canary] Flip the two Android-real
   expert-model surfaces when his Canary build offers them:**
   `#language-detection-api` and `#translation-api` (stable-bound:
   Android from Chrome 157 / 161 respectively, Custom Tabs
   included, WebView excluded). Cost: two toggles + relaunch.
   Buys: on-device EN/JA language detection and translation
   inside any Lum surface hosted in Chrome/Custom Tabs — free,
   private, and aimed straight at his bilingual dictation world.
   If his Canary build already carries them stable, there is
   nothing to flip and the surfaces simply work — check
   `LanguageDetector.availability()` from a test page rather
   than trusting the flags list.
3. **[His thumb — on the WebView side] Keep WebView Canary as the
   Antenna's WebView provider and open WebView DevTools once**,
   flipping `highlight-all-webviews` for one pass to map which
   of our live surfaces are actually WebView-hosted on that
   device, then reset. Buys: ground truth for the rendering
   layer + crash/flag control when a surface breaks. Pure
   diagnostics; no AI arrives this way and none is promised.
4. **[Lum-side build — no device settings] Publish
   `assetlinks.json`** for piratedaddystudios.games and
   eggiebagelface.art naming the LuHm Shell / Kai 9000 package
   and its signing fingerprint, the moment an APK build is the
   one being installed. Buys: verified App Links — our domains
   open in our shell by default on both profiles, completing
   the two-profile link architecture. (Pair with the
   `#web-app-universal-install` / `#pwa-universal-install-roots`
   trick in the meantime: install the web surfaces as apps
   *today*, his thumb, while the APK road is walked.)
5. **[His thumb — the Kai 9000 milestone] Take the Digital
   Assistant role with our own APK.** Kai 9000 declares a
   VoiceInteractionService; he selects it at Settings → Apps →
   Choose default apps → Digital assistant app (and binds the
   Samsung side button's long-press to Digital assistant). That
   is the day "Hey Lum" is an Android fact instead of an app
   habit — the Plan B front end wearing the system's own
   summon. Everything above is preparation; this is the
   integration itself.

**Explicitly NOT on the path:** the Gemini Nano foundation flags
on the phone (desktop-only APIs — flip them on a *desktop* Chrome
if a desktop shell ever wants a free local model; on the Antenna
they are decoration), the Writer/Rewriter/Proofreader trials
(toys next to our own stack), `#enable-experimental-web-platform-features`
(grab-bag), and any accessibility-service route (deep water the
doctrine doesn't need).

---

## Sources

- Chrome for Developers — Built-in AI APIs (status table; Android
  versions for Language Detector/Translator; WebView exclusions):
  https://developer.chrome.com/docs/ai/built-in-apis
- Chrome for Developers — Get started with built-in AI (hardware/
  OS requirements; "Foundation language models are available on
  desktop and laptops, not on mobile"):
  https://developer.chrome.com/docs/ai/get-started
- Flag lists for the trial-era built-in AI APIs
  (`#prompt-api-for-gemini-nano`, `#optimization-guide-on-device-model`,
  `#prompt-api-for-gemini-nano-multimodal-input`,
  `#summarization-api-for-gemini-nano`, `#writer-api-for-gemini-nano`,
  `#rewriter-api-for-gemini-nano`, `#language-detection-api`,
  `#translation-api`, `#proofreader-api-for-gemini-nano`):
  Google I/O Extended 2025 deck (speakerdeck.com/whyu9) and the
  Chrome AI setup guides reconciled against the docs above;
  compatibility drift notes: https://www.danduh.me/courses/chrome-built-in-ai/shipping-and-compatibility
- WebView DevTools user guide (launcher icon on pre-stable
  channels, Flags UI, `highlight-all-webviews`,
  `enable-crash-reporter-for-testing`, persistence since M84):
  https://chromium.googlesource.com/chromium/src.git/+/refs/tags/94.0.4606.48/android_webview/docs/developer-ui.md
  and the Android Developers blog announcement:
  https://android-developers.googleblog.com/2020/04/developer-tools-to-debug-webview-in-beta.html
- Web app universal install flags (`#web-app-universal-install`,
  `#shortcuts-not-apps`; Android `#pwa-universal-install-roots`):
  https://www.androidpolice.com/any-website-pwa-chrome-124/ and
  https://mspoweruser.com/google-chrome-for-android-will-soon-let-you-install-any-website-as-app/
- Default digital assistant role (Settings path, Samsung
  variation, ROLE_ASSISTANT / VoiceInteractionService
  requirements):
  https://github.com/meetdheeran/prism/blob/HEAD/docs/research/assistant-api.md
  and https://taku.ai/blog/change-default-assistant-android
- Android App Links verification (assetlinks.json, per-host
  verification, Android 12 behavior):
  https://app.page/guides/apple-app-site-association-assetlinks-json
  and https://deeplinkdoctor.com/guides/android-app-links-setup/

*House context (not sources — the records this note serves):
~/TOOLS.md (Canary-first rule, WebView Canary on the Antenna,
two-profile link architecture, no device command reaches
Developer Options/flags), the swap-out + shell doctrines and
Kai 9000 Plan B in the Dec 30 evening record.*
