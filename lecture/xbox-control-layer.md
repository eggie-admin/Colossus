# XBOX CONTROL LAYER — CAN LUM BOSS THE XBOX?

*Researched Wed Dec 30, 2026, ~23:51 EST. Opened by Geoffrey:
"research a little bit about how you can AI automate that Xbox
app — I know Xbox XS has an AI system too. I'm wondering if you
can just sort of have a transmogrification layer, maybe boss it
around?" Live context the same night: the Xbox mobile app
(com.microsoft.xboxone.smartglass) installed and signed in on
his phone; the Series S set back up on the TV / HDMI-ARC / CEC
chain; Spotify-on-Xbox was the night's fast-path experiment.*

**Verdict up front:** the transmogrification layer is real, but
it does not go through the Xbox's own AI — because, as of this
writing, the console effectively has none. Microsoft stopped
developing Gaming Copilot for console in May 2026 before it ever
shipped there. The layer instead goes *under* the AI chair:
Lum speaks and reasons → a community SmartGlass library is the
hands → the console obeys. Power, app launch (Spotify
included), media keys, controller buttons, text input — all
drivable. Copilot cannot be bossed; the console can.

---

## 1. THE XBOX'S OWN AI — GAMING COPILOT

What it was: a consumer chatbot assistant. Beta in 2025 on PC
(Game Bar widget) and the Xbox mobile app — ask about the game
on screen by text or voice, screenshot-aware answers,
achievement/profile/subscription lookups, game recommendations.
At GDC in March 2026 Microsoft announced a native console
version for later in 2026.

What happened to it: on **May 5, 2026**, Xbox chief Asha Sharma
announced Microsoft would "begin winding down Copilot on
mobile and will stop development of Copilot on console"
(reported by PC Magazine; tracked in the Muzer explainer,
checked Dec 25, 2026). The console version never had a public
release. The Game Bar PC version was not mentioned in the
announcement.

Integration surface: **none, at any point.** Gaming Copilot
never published an API, webhook, or instruction channel for
third parties. The developer-facing material around it
concerned games opting their telemetry *in* so Copilot could
read them — the opposite direction from an outside agent
driving Copilot. It was a resident who took questions from the
player, not orders from another program.

**Plain statement: Gaming Copilot cannot be bossed, and on
the Series S there is no Copilot resident to boss.** The AI
chair on the console is empty. Lum does not subordinate the
Xbox's AI; she fills the vacancy from outside.

## 2. THE HANDS THAT DO EXIST

### 2a. The official Xbox app (consumer surface, not a tool)
Remote Play (console streams to phone/PC/browser; on mobile it
moved to xbox.com/remoteplay in April 2025), console remote /
touch controls, library management, the QR pairing he used
tonight. It is a UI for a human thumb — there is no supported
way for a program to drive the app itself. Its value to the
layer: it is the account's front door and the fallback when
everything else breaks.

### 2b. xbox-webapi-python (OpenXbox) — the working hands
A Python library that authenticates to Xbox Live with **his**
Microsoft account via OAuth2 and exposes the Xbox web APIs —
including a **SmartGlass provider**, the cloud-relayed console
control service that is the same backend the official Xbox
app's remote features ride on. This is the surface that works
on Series X|S, not just Xbox One.

Supported console operations (SmartGlass provider, as exercised
by its largest downstream user — see reliability below):
- Console list / status (which consoles are his, what's running)
- **Wake up**, turn off, reboot
- **Launch a title/app by Store product ID** (one-shot launch)
- Media: play, pause, next, previous
- Volume up / down / mute (rides the console's device-control path)
- Controller: A, B, X, Y, Up/Down/Left/Right, Menu, View, Nexus (Guide)
- Go Home, Go Back, text input

Plus the read side of Xbox Live: profile, presence, friends,
messages, achievements, game history.

**Reliability proof point:** Home Assistant's official Xbox
integration is built on this library (in HA core since 0.117,
actively maintained, supports Xbox One and Series S/X). Its
media_player entity launches any installed app by product ID;
its remote entity sends the command list above. Twenty
thousand-plus HA installs run this stack against the same
endpoints. That is the strongest public evidence the
undocumented endpoints are stable enough to build a household
layer on — with the standing caveat in §4.

**Maintenance state:** xbox-webapi-python is the live core of
the OpenXbox ecosystem (the SmartGlass core library depends on
it for auth; downstream projects keep shipping on it — e.g.
the PyPI package `xboxlive-blade-mcp`, an MCP server wrapping
this library with a SmartGlass console-control tool:
power_on, power_off, reboot, mute, unmute, volume, play,
pause, go_home, go_back). Note what that means: **an MCP-shaped
hands layer for this exact stack already exists in the wild.**
Lum's side of the layer would not be invented; it would be
adopted and forked, per the vendor rule.

### 2c. xbox-smartglass-core-python (the LAN protocol) — legacy
The original OpenXbox SmartGlass protocol library: direct
local-network control of the console — discovery, power on/off,
media control, title launch via its bundled REST server
(endpoints of the shape `/device/<liveid>/poweron`,
`/device/<liveid>/launch/<app_id>`), GameDVR triggering, the
Stump/IR channel. Honest state: **Xbox One-era, last release
1.3.0 in November 2020, unmaintained.** It documents and
implements the One-generation protocol. For a Series S it is
not the road; the cloud SmartGlass provider in 2b is. Keep it
on the shelf as the local-network ancestor, not the plan.
(A Glama-listed community MCP server, `xbox-ai-controller`,
advertises UDP-5050 discovery, power, launch — Spotify named
explicitly — and device-code auth against "Xbox One or Xbox
Series" consoles. Enthusiast-grade, listed but not
independently verified here; named as a lead, not a load-bearing
fact.)

### 2d. Xbox Live REST (official, documented) — the read side
Microsoft's documented Xbox services REST reference
(docs.xbox.com) covers profile, presence, social, achievements,
messages — data about the account and the player. Console
*control* is not part of the published partner surface; it
lives in the SmartGlass service that 2b reaches. So the
official docs give Lum eyes (what's he playing, is the console
awake, what's installed is enumerable through the webapi
providers) while the hands stay community-built.

## 3. THE TRANSMOGRIFICATION VERDICT

The sane architecture, in his terms:

```
Geoffrey (voice / text)
        ↓
LUM — the layer: canon logic, DJ intent, the speaking part
        ↓
xbox-webapi-python SmartGlass provider (forked, ours)
   [or the blade-mcp wrapper adopted as the MCP face]
        ↓
Microsoft's SmartGlass cloud service (his account, his tokens)
        ↓
The Series S → HDMI-CEC wakes the TV/ARC chain behind it
```

- **What gets bossed:** the console. Power, launch, media keys,
  buttons, text. The console's own settings expose HDMI-CEC
  options, so a SmartGlass wake can cascade: console up → TV
  up → the ARC audio chain alive — the exact chain he rebuilt
  tonight.
- **What does not get bossed:** Gaming Copilot. Not because it
  outranks Lum — because it was cancelled on console before it
  shipped and never had an instruction surface anywhere. There
  is nothing to subordinate. The layer *replaces* the missing
  resident AI from outside the box.
- **The Spotify step, specifically:** yes, the layer can do
  the whole trick. SmartGlass one-shot launch takes Spotify's
  Store product ID (discoverable from the console's
  installed-apps enumeration — no ID is guessed here) and puts
  Spotify on the TV. But launch is not conducting: once Spotify
  is foregrounded, choosing tracks/playlists still runs through
  **Spotify Connect**, where the console appears as a Connect
  device — tonight's proven path with the Spotify connector.
  Two hands, two jobs: **SmartGlass opens the app and hands
  over the television; Connect picks the record.** SmartGlass
  media keys (play/pause/next/previous) also land while media
  apps run, as a coarser fallback.

## 4. FAST PATH + GATES

**First trick: "Lum — Xbox on, Spotify."** Console wakes, TV
chain follows, Spotify opens on the big screen.

1. **His thumb (console, ~2 min):** Settings → Devices &
   connections → Remote features → **Enable remote features**;
   power mode set to **Sleep** (wake does not exist in Energy
   saving — this is the silent killer of every such setup).
   Optional in the same pass: the console's HDMI-CEC options so
   wake pulls the TV/ARC chain up with it.
2. **His thumb (the sensitive step):** one OAuth sign-in to
   mint the token pair. xbox-webapi authenticates via an Azure
   AD app registration (his own registration — personal
   Microsoft accounts, localhost redirect — is the clean form;
   the library also ships a shared default client identity,
   named here only to be ruled second-choice). He signs in
   once, in his own browser/app surface; any 2FA challenge is
   his to answer. **This is a credential act, done by his hand,
   once.**
3. **Lum-side:** install the (forked) library on a LAN host —
   the Pi or the VM when it stands. The resulting `tokens.json`
   holds an OAuth **refresh token: a standing key to his
   Microsoft/Xbox account.** Vault discipline applies in full:
   the token file lives in the Secure Vault / sealed secrets
   store only; SQL and canon hold a **pointer and sigHex only,
   never the token**; nothing token-shaped passes through chat,
   a proof, or a repo. If the refresh token ever dies
   (password change, revocation), step 2 is simply re-run by
   his hand.
4. **Lum-side:** enumerate his consoles through the library,
   record the Series S's LiveID as a pointer (an identifier,
   not a secret), run a wake test while he watches the TV.
5. **Lum-side:** launch Spotify by product ID, confirm it
   foregrounds, then let Spotify Connect (already connected
   tonight) take the music. First trick complete.

**Gate list, plainly:**
- **Token custody** is the whole ballgame: one refresh token,
  vault-sealed, pointer-only everywhere else. No tokens in
  chat, SQL, proofs, or git — ever.
- **Sleep mode or nothing:** if the console's power mode is
  switched to Energy saving by anyone, wake silently stops
  working until it's set back.
- **Undocumented endpoints:** the SmartGlass cloud service is
  reverse-engineered, not contracted. Microsoft has changed
  these endpoints before and the community patches after;
  Home Assistant's installed base makes breakage loud and
  fixes fast, but the official Xbox app remains the fallback
  of record.
- **Non-child account required** for the webapi auth — his
  account qualifies; noted because the library refuses child
  accounts outright.
- **Two token families, kept separate:** Microsoft/Xbox OAuth
  (this note) and Spotify's own connection (tonight's) are
  different keys to different houses; the layer holds both,
  neither substitutes for the other.
- **Nothing here touches the console's software:** no mods, no
  exploits — every operation is one the official app itself
  performs, driven by a different pair of hands.

## SOURCES (public, cited)

- Gaming Copilot wind-down, May 5, 2026 — PC Magazine via
  aphnetworks.com, "Your Xbox Won't Get Microsoft Copilot AI
  Features After All"; windowsforum.com, "Xbox Ends Gaming
  Copilot & Cancels Console AI Version by May 2026"; muzer.ai,
  "Gaming Copilot explained: what is left in 2026" (checked
  Dec 25, 2026). Beta scope and GDC console announcement —
  GameSpot, "Gaming Copilot AI Assistant Is Coming To
  Current-Gen Xbox Consoles This Year."
- xbox-webapi-python README (auth via own Azure AD app,
  tokens.json, provider model) — github.com/OpenXbox/
  xbox-webapi-python, master, read Dec 30, 2026.
- Home Assistant Xbox integration (supported devices incl.
  Series S/X; media_player launches apps by product ID;
  remote command list; Remote features + Sleep prerequisites)
  — home-assistant.io/integrations/xbox.
- xbox-smartglass-core (features, REST server endpoints,
  1.3.0 dated 2020-11-02) — pypi.org/project/xbox-smartglass-core.
- xboxlive-blade-mcp (MCP server on xbox-webapi-python;
  SmartGlass command set) — pypi.org/project/xboxlive-blade-mcp.
- xbox-ai-controller MCP listing (UDP 5050 discovery, launch
  incl. Spotify, device-code auth) — glama.ai MCP schema
  listing, SherrySoft/xbox-ai-controller. *Listed, unverified.*
- Xbox services RESTful reference — docs.xbox.com/reference/live.
- Remote Play requirements (Remote features on, Sleep power
  mode, mobile moved to browser April 2025) — Xbox Support
  pages as summarized at gametrends.com/xbox-remote-play
  (checked Dec 16, 2026).
