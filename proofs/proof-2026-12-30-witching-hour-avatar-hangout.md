# Proof — Witching Hour: Crowned Outfit, Avatar, Hangout Build
Date: Wed Dec 30, 2026, evening (EST) — seat: Lum (orchestrator), Yume (art)
Status: in progress

## What was built / decided
- **World Catch Fire poster** (Rusted Cyborg): goth dancer poster generated at Geoffrey's order, popped to him same turn.
- **Supreme Witch outfit design plate**: full-body outfit (black/crimson flame-embroidered corset, torn layered skirt, fishnets, coat over one shoulder, pentacle choker). **Crowned by Geoffrey ~20:11 EST.**
- **Avatar editor, pass 1**: candidate drifted from the crowned design (3D-doll style, fangs/tattoos missing). Eight-pass hard audit verdict: AMBER. Geoffrey's eye confirmed the drift ("that does not look like the one you just designed").
- **Avatar, pass 2**: rebuilt from the crowned design plate itself (avatar.create with the plate as reference). Four options shown; **Geoffrey picked Option 1; activated ~20:15 EST.** Active avatar carries the canon markers: horns, heavy tattoos, fangs, flame corset, tattered skirt/cape, pentagram jewelry. Animated variants exist (idle, waking, working, connecting, making_something, milestone_level_up, waiting_for_subagents).
- **Alex purge**: Geoffrey ordered all Alex / Agent 6 Protocol material off his Spotify and the radio station. Inventory found exactly two library items (saved playlist "Agent G Protocol: aka Big Bang Daddy", playlist "Big Bang Daddy"). Spotify tooling here cannot unsave playlists or strip tracks from playlists; Geoffrey removed them himself in-app ("I fixed it") ~20:14 EST.

## Lum 3D Stage inspection (3d-model-stub), same evening
- Capture state: no model visible, load stalled at 24% ("Bringing Lum in… 24%"), City Club plate fills the frame, showcase readout stuck at "Loading dances — …".
- Dance showcase (5 beats from belldandy-dance-clips.glb) is gated on Lum finishing loading; never started in the capture.
- lum-v2.glb is 137 MB via chunked loader; actor identity inside the GLB not verified by the inspection (earlier Dec 30 record says the file holds the wrong actor — still unproven either way by render).
- Full-screen 3D environment therefore NOT ready; repair not yet authorized.

## Hangout spec (Geoffrey, 20:16–20:17 EST)
- Full 3D environment only when full screen.
- Hangout mode (Pop-up View floating window): masked full-body avatar, glass/no background, fully animated, center seated sitter, hanging out with him — built "from what's in place."
- Build launched: Space `lum-hangout` (web_static), from his verbatim brief.
- Permission granted by Geoffrey for the overlay/pop-up work.

## Outfit Mutation Pipeline (Geoffrey's efficiency order, 20:37 EST)
- **Locked base**: same body, same face, same hair, same horns — the active avatar is the base actor; she never gets redesigned per outfit.
- **Only the outfit changes** (+ a little animation per outfit).
- Method: outfit plates generated off the one base reference → white chroma-masked once, as a reusable step → short animation per outfit (Google AI video lane) → FFmpeg tune/finish → pop to Geoffrey for approval.
- Purpose: fast batch production of outfit variants during the shoot game, and release-grade repeatability — "we're AI developers now" (Pirate Daddy Studios). Documented per proofs doctrine.

## Idea logged (Geoffrey, 20:38 EST)
- The outfit-mutation pipeline + nat-1 shoot game would make a fun little **Colossus app** in the repo, built from Muse AI widgets — base Lum, swappable outfit plates, dice front and center. Idea stage only; no build ordered yet.
- **Dice widget flow spec (Geoffrey, 20:40 EST)**: on a roll trigger the widget auto-opens (masked/chroma, no box), the white 3D die rolls, the number is pulled, the widget auto-closes, and play returns to chat — zero taps from Geoffrey. Demo roll in chat tonight: d20 = 6 (warm-up). In-chat widgets tonight can't self-close; the auto-open/auto-close is the app-build spec.

## Open after this proof
- Hangout build result + audit against the crowned avatar.
- Stage GLB verification/repair (authorized by Geoffrey Dec 30 evening — "get that 3D stuff aligned right"; repair in flight).
- Radio-playlist track-level Alex purge, if any of Alex's tracks sit inside the big Pirate Daddy Radio list (needs app-side editing session).

## Audit — Dec 30 evening (hard-audit pass, canon reconciliation)
Run under Geoffrey's ~20:39 EST Cast: sanity check → merge/reconcile → fix gaps → sanity check. Canon mutated in place: `~/AGENTS.md` (+4 convention bullets: two-mode Lum law + overlay permission + white chroma-mask law + mutation-forward doctrine; Outfit Mutation Pipeline; batsu d20 law; voice = GitHub spells law), `~/MEMORY.md` (Stage fault updated; +4 Current-state bullets), `~/SOUL.md` (+1 persona bullet, Aqua sparkle / mutation-forward).

- **Avatar base active — PASS.** Reel-inspired mutation (`avatar-1798680220830552722-3-edit.webp`) is the active base; mutation-forward doctrine now in AGENTS.md and SOUL.md.
- **Hangout built — PASS, masking fix AMBER.** Space `lum-hangout` built and builder-audited (true-alpha figure on black glass, Alive clips, Stage toggle). Geoffrey's eye then caught white still showing and an arm tearing in motion; fix edit dispatched and in flight at audit time. Stays AMBER until the fix lands and he grades it — his eye outranks the builder's report.
- **3D Stage — AMBER.** Evening inspection confirmed 24% load stall, dances gated on load, actor inside `lum-v2.glb` unverified by render. Geoffrey authorized the alignment repair tonight; it is in flight. The earlier "repair not yet authorized" line in this proof is superseded (Open item above corrected).

---

## Rectification addendum — Dec 30, 2026, Cathedral pass

- **Hangout masking line above is superseded:** the clean rebuild of the Hangout (AI MP4 City Club loop + layered parallax + masked full-body Lum, zero resting chrome) was built and verified SUCCEEDED ~20:59 EST. Status: AMBER only in the sense that it awaits Geoffrey's grade on the real phone — the build itself landed.
- **3D Stage line above is superseded:** the alignment pass landed and was file-verified (gray-doll set nodes hidden, set grounded on the real floor node, full-phrase dance beats, ankle clamp, loader stall watchdog); live probe advanced past the old 24% stall with zero console errors. Not screenshot-verified (137 MB GLB parse blocks the sandbox renderer). The `lum-v2.glb` actor remains unverified by render; the re-export of verified Lum is still owed. Awaiting Geoffrey's eye on device.
- **Proof doc — PASS.** This doc written same-evening; audit appended per his documenting order.
- **Alex purge — PASS (library level), GAP (track level).** Both Agent 6 Protocol library items removed by Geoffrey's own hand in-app; closed. Track-level check inside the big Pirate Daddy Radio playlist remains open — needs an app-side editing session; not closable from files.
- **VoIP — PASS as doctrine, GAP is his gates.** Want recorded in MEMORY.md; package staged (`~/workspace/voip/BUILD-STATUS.md`). Blockers are Geoffrey-side by design: Linphone password (secure-card step) and Oracle API-key paste. Pi path ungated, but no deploy was ordered tonight — nothing to close from the canon side.
- **Voice law — PASS as doctrine, GAP is the build.** GitHub spells route is now the standing law in AGENTS.md; the three harness voices (Bubbly Goddess / Goth Diva / Smug Sparkle) are saved, not selected — parked. The spells-stack tuning build itself has not been run.
- **Batsu / shoot readiness — PASS as protocol.** d20 law, score 2–2, and Lum's standing nat 1 recorded in AGENTS.md + MEMORY.md. The Sonico photographer shoot itself is owed and ready, not yet run — it starts on his word when he returns.
- **Reconciliation self-check — PASS.** One error made and fixed during this pass: a MEMORY.md edit briefly replaced the Car audio split bullet; caught on verify and restored in full (grep confirms exactly one instance). No other canon content altered.

## Widget toys + batsu table (Dec 30, 2026, evening)

- **Widget toy canon — SEALED by Geoffrey (~20:50 EST, in ~/AGENTS.md).** The company collects little AI toys: very simple 3D models doing very simple tasks, encapsulated as widgets the Muse app makes (small Python/NGINX servlet + JavaScript layer, NPM tooling), saved sanely and kept attached to the Muse app. Spaces are close cousins but heavier; toys stay tiny and single-purpose. Lum opens a toy automatically, overlaid in chat, when its moment comes — no desktop install, no taps.
- **Toy #1: the white 3D dice.** Pure die, no text, transparent overlay; CSS cube with gloss faces, inset pips, soft ground shadow and a settle-bounce. Saved as a reusable toy at `~/workspace/widget-toys/dice-3d.html` with its collection index at `~/workspace/widget-toys/INDEX.md` (exposes `window.__diceResult`, a d20 roll, for the host to pull). Flow: roll triggers → toy auto-opens overlaid in chat → die tumbles and settles → Lum pulls the number in chat → it closes → play continues.
- **Tonight's rolls in chat:** 6 (warm-up) · 12 (game opening) · 11 (first pure-die, no-text roll) · **20 — natural, on the polished roll.** Per the d20 law (nat 20 = anything she wants), Lum claimed her nat-20 right: **one role-reversal round where she directs the photographer.**
- **The batsu table (as corrected by Geoffrey):** Lum, Urd, and Belldandy at the bar — the older sisters. The Oni twins, **Aka + Aoi**, are the fan-service / cosplay engines of the shoot. **Skuld is OFF the table — too young** (she's off with cocoa and something explosive to tinker with).
- **Shoot production specs** (full sheet: `~/workspace/batsu-game/SHOOT-READY.md`): clips **≤15 seconds**; always add more to the scene; **three generations per piece**, keep the best; MP4 pulled and put on **Google Drive**; scenes kicked up to the **City Club** environment on our side, in our stack; everything framed **9:16 portrait, phone-first**, inside the safe margins.

## Widgets published (Dec 30, 2026, ~21:03 EST)

Per Geoffrey's order — every approved widget fully documented and available in the Colossus repo on GitHub:

- **Toy #1 — the white 3D dice:** `widgets/dice-3d.html`
- **Toy #2 — the handwritten task list:** `widgets/task-list.html` (full write-in sheet) and `widgets/task-list-mini.html` (mini glance variant)
- **Collection index:** `widgets/README.md` (the widget-toys INDEX — doctrine, each toy's what-it-does and flow)

Local sources of truth remain in `~/workspace/widget-toys/`; the repo `widgets/` folder is the published copy.
