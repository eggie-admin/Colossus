# Proof — Xbox control layer note (researched)

*Wed Dec 30, 2026 ~23:51 EST. Opened by Geoffrey: "research a
little bit about how you can AI automate that Xbox app — I
know Xbox XS has an AI system too. I'm wondering if you can
just sort of have a transmogrification layer, maybe boss it
around?" Same night: the Xbox mobile app installed and signed
in on his phone, the Series S set back up on the TV/HDMI-ARC/
CEC chain, Spotify-on-Xbox run as the fast-path experiment.*

## What was produced (research only — nothing installed, no sign-in performed by Lum)

1. **`lecture/xbox-control-layer.md`** (this repo) =
   `~/workspace/research_notes/xbox-control-layer-2026-12-30/NOTE.md`
   — Gaming Copilot's actual state, the programmatic control
   surfaces that exist, the transmogrification verdict, and a
   five-step fast path with its gates.

2. **The headline findings, honestly stated:**
   - **Gaming Copilot cannot be bossed, and isn't there to
     boss.** Beta on PC Game Bar + mobile in 2025; console
     version announced at GDC March 2026; on May 5, 2026 Xbox
     announced it would wind down Copilot on mobile and stop
     development on console. It never shipped on console and
     never exposed an external instruction API anywhere.
   - **The console itself can be bossed.** OpenXbox's
     xbox-webapi-python carries a SmartGlass provider (the
     cloud service behind the official app's remote features):
     wake/off/reboot, launch any app by Store product ID,
     media keys, volume, controller buttons, text input — on
     Series S/X, not just One. Home Assistant's official Xbox
     integration runs on this library at 20k+ installs, the
     reliability proof point. An MCP wrapper over the same
     library already exists on PyPI (xboxlive-blade-mcp).
   - **The LAN SmartGlass core library is legacy:** Xbox
     One-era, last release 1.3.0 (Nov 2020). Named as the
     ancestor, not the road.
   - **Spotify step split in two, plainly:** SmartGlass
     launches Spotify on the console and hands over the TV;
     track-level control remains Spotify Connect's job (the
     connector path already proven the same night). No
     product ID was guessed — the note routes it through the
     console's installed-apps enumeration.
   - **The one sensitive step is named as such:** the
     library's OAuth refresh token is a standing key to his
     Microsoft account. The note binds it to vault discipline
     in full — sealed store only, pointer + sigHex in SQL,
     never chat/proof/repo — and puts the one-time minting
     sign-in in his hand, with the console's Sleep-mode +
     Remote-features settings as the other his-thumb gates.

3. **Fork posture:** per the vendor rule, the layer adopts and
   forks the community stack (xbox-webapi-python; the MCP
   wrapper as a candidate face) rather than inventing one —
   the fork itself is a later build step, not performed here.
