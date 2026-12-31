# The Bug-Fix Catalog — a human-centered body of work

**Compiled:** Dec 31, 2026 · **Lane:** Pirate Daddy Studios — portfolio / license material
**Method:** every entry below was read in context in its source file before it was cataloged. Restatements of the same fix were merged; nothing was cataloged from a bare keyword hit.

## The two lanes (Professor's framing, Dec 31, 2026)

- **Proof-of-concept lane (public):** anything on the public social lanes labeled AI-generated is a **proof of concept** — it demonstrates the pipeline's ceiling. It is the shop window.
- **Product lane (licensable):** the **human-centered corpus** — the directed builds, the debugging, and the workarounds and bug corrections cataloged here — is the licensable product. A human director found the failure, chose the fix, and verified it; the AI seats executed under direction. That chain of human judgment is what a license buys.

Canon said this plainly a month before the catalog existed: the Project Hydra assembly includes *"publication of his AI-workflow workarounds, debugging, and bug fixes so people can learn from them"* (`~/workspace/canon/SOURCE-OF-TRUTH-ADDENDUM-2026-12-03.md`).

## The corpus at a glance

**48 distinct documented fixes** across 9 domains:

| Domain | Entries |
|---|---|
| Code / CI / GitHub | 7 |
| DNS / TLS / Infrastructure | 6 |
| Android / Termux / Devices | 6 |
| Browser / Access / Accounts | 7 |
| X11 / Display / Kiosk | 4 |
| Audio | 4 |
| Pipeline / Media | 5 |
| Blender / 3D | 6 |
| Canon / Process | 3 |

The heaviest clusters are **access-and-accounts workarounds** (getting a tremor-and-dictation-first director through login systems designed for typists), **CI/GitHub rectifications** (a month of merge-queue and audit failures diagnosed to root cause), and **export/pipeline bugs** (faults that produced plausible-looking wrong output — the dangerous kind).

## Honest caveats — what was searched, what wasn't

- **Searched and read:** `~/workspace/canon/` (incl. the Nov 22 merge/alignment bundles, the rectification passes, the TLS Watch bundles), `~/workspace/colossus-repo/mirror/` + `proofs/`, `~/AGENTS.md`, `~/TOOLS.md`, `~/workspace/luhm-dev/`, `~/memory/topics/`, the Claire conversion record, the cast-stage/station-live build records, the Dec 4 X11 sanest-approach research packet, and the Dec 31 live-visualizer research report.
- **Not exhaustively searched:** the raw connector audit dumps under `canon/repo-audit-2026-12-14/raw/` (machine JSON, skimmed by file list only), the dated production-version archives in `~/memory/topics/` (sampled, not line-read), chat transcripts, and the ~130-PR GitHub backlog (its fixes live in PR bodies not mirrored locally). The true corpus is larger than 48; 48 is what is *documented in the local record and verified by reading*.
- No credential values appear in any entry. Where a fix touched secrets, the entry describes the shape, never the value.

---

## Code / CI / GitHub

**1. TLS Watch cried wolf on a dead origin.**
Problem: the TLS Watch workflow failed the whole run if *any* host was RED for *any* reason; the apex domain pointed at a decommissioned origin, so a known reachability state failed the watch daily and masked real certificate problems.
Fix: the audit script now classifies reachability failures (DNS failure, timeout, refused, unreachable) as **UNREACHABLE** — recorded in the receipt, never GREEN, but not run-failing — while trust failures on a reachable host (bad chain, hostname mismatch, expired, wrong issuer) stay RED and still fail the run. Six stubbed classification cases, all passing. Merged as PR #597.
Source: `~/workspace/canon/tls-watch-fix-2026-11-25/README.md`

**2. The Copilot coding agent wasn't entitled — so the fix was written by hand.**
Problem: the TLS Watch fix was assigned to GitHub's Copilot coding agent twice; the second, approved attempt returned **401 Unauthorized** from the coding-agent API while the GitHub connection itself was healthy — the agent simply isn't entitled on the account.
Fix: the identical patch was written in-house and staged as a drop-in file for Crown instead of waiting on the vendor agent. Diagnosis discipline recorded with it: pull the failing run's annotations and log *first*, classify the failure class, then change code.
Source: `~/workspace/canon/tls-watch-fix-2026-11-25/README.md`; `~/workspace/luhm-dev/TLS-WATCH-COPILOT-BRIEF-2026-11-24.md`

**3. PR #607: 34 files committed as base64 blobs broke every audit.**
Problem: a plugin-endpoint re-point PR failed 26 of 30 CI checks within seconds. Root cause, proven locally: 34 of its 36 files had been committed as single-line **base64-encoded transport blobs** instead of their real contents, so every audit that parses JSON or Python died at character 0.
Fix: decoded all 36 files and verified semantically against main — every change was a pure one-line endpoint substitution and nothing else — then restored the decoded contents on the branch, keeping the substitution. All eight local audits exit 0 on the restored tree.
Source: `~/workspace/colossus-repo/mirror/deploy/` (run log: `~/workspace/canon/rectification-seal-2026-12-01/RUN-LOG.md`)

**4. The GitHub App grant couldn't create refs (403) — the merge queue froze.**
Problem: the Nov 22 convergence run staged six PRs as local bundles because the GitHub App integration returned 403 on ref creation; the bundles sat unfiled for days.
Fix: the Professor repaired the grant by hand (Nov 26); writes were verified the same day and the bundles were filed as PRs #599–602, two of which merged in the Nov 30 sweep. (Same wall, different door: the App also cannot fork — entry 7.)
Source: `~/workspace/canon/rectification-2026-11-29/RECTIFICATION.md`; `~/workspace/canon/rectification-2026-11-29/SWEEP-2026-11-30.md`

**5. The "20 live tools vs 15 in repo" drift was a measurement artifact.**
Problem: standing records claimed the live harness exposed 20 MCP tools against 15 in the repo source — an apparent deployment drift that kept resurfacing in audits.
Fix: the repo's assembled surface was counted properly — 15 core + 3 harness + 2 summoner tools, all registered by the canonical entrypoint = **20, name-for-name identical to live. True delta: 0.** The drift was closed as a documentation error, and the records that said "15" were flagged for correction.
Source: `~/workspace/canon/rectification-2026-11-29/SWEEP-2026-11-30.md`

**6. Live `tools/list` responses truncate — verification channel degraded.**
Problem: fresh live verification of the harness is intermittently impossible: `tools/list` responses truncate mid-stream (`http.client.IncompleteRead`, ~9–10 KB of a 12,496-byte response), twice in one day.
Fix: none claimed — the finding is documented honestly, name-level parity rests on the last verified record, and the recommended remedy (a CI source-contract check against a captured live snapshot) is recorded with it. A cataloged non-fix: knowing exactly which of your checks you currently cannot trust is itself correction work.
Source: `~/workspace/canon/rectification-2026-11-29/SWEEP-2026-11-30.md`

**7. Forking through the app integration fails — the `gh` CLI route works.**
Problem: collecting community repos by forking them hit two walls: the Muse GitHub App integration returns 403 "Resource not accessible by integration" on fork, and the first manual mass-upload alternative (1,682 files hand-moved into Drive) was a sprawl disaster.
Fix: fork from the terminal — `gh repo fork <owner>/<repo> --clone=false` under the account's OAuth login (repo scope), verified `isFork=true` — and move repositories by **rsync/rclone sync only**, one Drive folder as the access point, never hand-upload.
Source: `~/AGENTS.md` (fork-to-his-Git collection route; sync, never hand-upload)

## DNS / TLS / Infrastructure

**8. Cloudflare button-up: duplicate tokens, a live template rule, and Rocket Loader.**
Problem: the Cloudflare account had accumulated 14 duplicate API tokens, a leftover firewall template rule, Rocket Loader interfering with pages, an untrimmed cipher list, and no www→apex redirect.
Fix: one recorded pass — 14 duplicate tokens deleted, template rule disabled, Rocket Loader off, ciphers trimmed, www→apex 301 set.
Source: `~/workspace/canon/milestone-reconciliation-2026-11-29.md`

**9. Email authentication: duplicate SPF, missing DKIM.**
Problem: the domain's email authentication was messy enough to threaten deliverability of the business FQDN mail.
Fix: resolved Nov 29 in the Cloudflare pass — a **single** SPF record, DKIM (`cf2024-1`) published, Email Routing on, and DMARC `p=reject` deliberately kept.
Source: `~/workspace/canon/rectification-2026-11-29/RECTIFICATION.md`

**10. The Oracle console door was Google SSO all along.**
Problem: days were spent chasing an IDCS password / reset-email route to the Oracle console that never worked.
Fix: the Professor's own Dec 23 route doc holds the answer — console sign-in is via **Google SSO** on his Google account. The reset-email watch was cancelled, the browser route closed, and the remaining step reduced to one short console visit (API-key paste + three console values) feeding a terminal launch loop. Wrong-door chases are now a named failure mode: check the route doc before fighting a login.
Source: `~/workspace/goals/oracle-vm-web-and-file-server/hidden_files/PROVISIONING-ROUTE.md`

**11. Passwordless beats passwords — passkeys and authenticator first.**
Problem: password practice strict enough for modern attack pressure is unusable for end users — doubly so for a director with a tremor and number-memory injury; SMS codes are the weakest link in the chain.
Fix: standing doctrine — prefer passkeys / authenticator / provider-sentry sign-in wherever offered (passkeys are ECDSA, the same primitive as the house signature law); saved passwords are legacy scaffolding to be replaced as services offer sentry routes; when a service's MFA defaults to a passkey prompt, the SMS fallback is reached deliberately via "try another method," never by default.
Source: `~/memory/topics/canon-security-accounts-detail.md`

**12. Every hosted service replaced by a forked, self-hosted spell.**
Problem: the lane needed streaming, generation dispatch, TTS, VoIP, a watch terminal, and a VM admin surface — every hosted SaaS option violated the no-rented-hosting doctrine.
Fix: each service is an open-source, self-hostable project **forked to the house GitHub** (fork = version pin), licence read before adoption, run on the own VM as a systemd daemon, configured from the repo. MediaMTX (streaming), SwarmUI/ComfyUI (generation), ttyd (watch terminal), CosyVoice/Qwen3-TTS/GPT-SoVITS (voice), Asterisk (PBX), Webmin (admin). GPL flags (ComfyUI, Asterisk) read and reasoned through *before* adoption, not discovered after.
Source: `~/workspace/colossus-repo/mirror/deploy/HEADLESS-SPELLS.md`

**13. Webmin: front the miniserv, don't replace it.**
Problem: replacing Webmin's miniserv outright with a custom front worked worse than miniserv itself.
Fix: miniserv binds **127.0.0.1 only** with its own TLS off; NGINX fronts it on a gated admin vhost (source range + basic auth + no-store headers, Let's Encrypt at NGINX). His recorded experience governs: the front server and miniserv working together beat either alone.
Source: `~/workspace/colossus-repo/mirror/deploy/HEADLESS-SPELLS.md`

## Android / Termux / Devices

**14. The carrier blocks hotspot — Samsung's "Call & text on other devices" is the workaround.**
Problem: Consumer Cellular does not allow hotspot/tethering on the plan, so the tablet had no mobile-data path of its own.
Fix: **Call & text on other devices stays ON** — it is the entire workaround: the tablet rides the phone's mobile network through it. (An early suggestion to turn it off for the car-audio mesh was superseded by the Professor's clarification the same afternoon; the unrelated Multi Control OFF stands.)
Source: `~/workspace/canon/CALL-THE-ACTOR-CONCEPT-2026-12-13.md`; `~/memory/topics/geoffrey-life-health-family.md`

**15. Secure Folder isolation: Acode inside, Termux outside.**
Problem: Samsung Secure Folder walls its apps off from the rest of the device — terminals and AI tooling installed inside the folder can't reach the working environment outside it.
Fix: the **Acode / Acode X terminal workaround** inside the folder; **Termux lives outside Secure Folder**, aligned to Edge Gallery (which carries the coding/Python environment). Two countries, each with its own sanctioned door.
Source: `~/memory/topics/canon-systems-infrastructure.md`

**16. Never compile on the phone.**
Problem: compiling on the Samsung phone is a battery/heat failure waiting to happen — his words: "it will probably catch on fire."
Fix: builds live in the Linux workspace (GitHub/Linux environment); the phone is a control surface and runtime, never a build host. Companion file-writing rule from the same Termux-era pass: never make him type configs in Nano/Vim by hand — small direct file writes instead.
Source: `~/memory/topics/canon-mission-stack-detail.md`

**17. On-device models ship throttled — tune them before judging them.**
Problem: local models (Edge Gallery / Gemma on the phone) ship crippled by default settings and run throttled, reading as far dumber than they are.
Fix: tune before any run — give the model ~80% of system resources and kill background processes first; Samsung Device Care is the easy cleanup route.
Source: `~/TOOLS.md` (on-device model tuning)

**18. Termux demoted to its true lane; the old repos demoted with it.**
Problem: the early stack treated Android/Termux repositories (Hydra/KAI/Vue donor trees) as runtime authorities, and their vocabularies kept colliding with the crowned spine.
Fix: storage law — Android/Termux = **runtimeMount**: installed runtime, bounded cache, physical proof only; never source authority. The old Hydra/KAI/Vue/Termux repos are formally **migration references, not runtime authorities**; GitHub is source, Drive is durable binary storage, databases point to files and never become the file server.
Source: `~/workspace/canon/storageLawV1.md`; `~/workspace/canon/README.md`; `~/workspace/canon/ONI_PROTOCOL_V2.md`

**19. The Play Console account-type trap: personal would publish his legal name.**
Problem: mid-signup, a disclosure check showed a *personal* Play Console developer account can display the legal name publicly — unacceptable under the house privacy law.
Fix: the personal path was stopped before any payment or submission and switched to an **organization account** (Pirate Daddy Studios, business FQDN contact). Generalized the same night into law: on every developer/API account offering the choice, he is an **organization**, never a personal name.
Source: `~/memory/topics/canon-systems-infrastructure.md`

## Browser / Access / Accounts

**20. Samsung Browser out; Chrome Canary in — with per-device targeting.**
Problem: Samsung's browser and apps are, in the Professor's words, "buggy as hell," and browser tasks kept routing through them.
Fix: Chrome Canary is the default browser everywhere it exists — but targeted per device: the S24 FE carries `com.chrome.canary`; the Antenna device has **no Chrome app at all** (its "Canary" is the WebView Canary), so the package is omitted there and the default handler takes the link. Targeting the package blindly on the Antenna fails with "can't open this link."
Source: `~/TOOLS.md` (browser routing; Canary split by device)

**21. The VM browser made usable: strip it to a form-filling tool.**
Problem: the cloud VM browser lags, dies, and throws connection errors; pretty rendering made it worse.
Fix: images OFF on every site, desktop mode ALWAYS (reversing the earlier device-following viewport rule — desktop reading mode and pinch navigation beat the lagging mouse), minimum bandwidth as the point, no persistent logins ever, cookies/cache cleared and everything logged out on close. The browser exists to fill login forms; after that, work goes through APIs.
Source: `~/TOOLS.md` (VM browser hardening); `~/memory/topics/canon-security-accounts-detail.md`

**22. Location locks routed around with Authenticator — and Gmail confirms as backup.**
Problem: location-lock challenges ("was this you?") kept tripping AI automation mid-flow; the remote-API approval route was too convoluted for him to approve.
Fix: two sanctioned doors — (a) **Google Authenticator 2FA**: the agent enters the saved vault password, the Professor reads the current code from his app, codes are never stored; priority services named (Google, GitHub, Facebook, Instagram, Threads, Meta Business, TikTok). (b) Location locks specifically are answered through Gmail: the "was this you" email lands in his Gmail and gets confirmed there.
Source: `~/TOOLS.md` (VM browser hardening §4); `~/AGENTS.md` (full-auto default)

**23. The vault only fills on its saved domain — so logins go Google-first.**
Problem: the Secure Vault fills a login only on the domain it was saved under, while his phone's password popup is domain-flexible; sign-ins kept stalling on domain mismatches, and 1Password was being reached for as the route.
Fix: **Google-first login** — Sign in with Google / Google-saved passwords / passkey-thumb (his Canary profile carries the passwords plus a biometric passkey) before anything else; 1Password disconnected and never the route. The one-time fix for a genuine domain mismatch is a single secure-entry capture, after which the new domain fills automatically.
Source: `~/TOOLS.md` (credential practice; Google-first login); `~/memory/topics/canon-security-accounts-detail.md`

**24. A saved login is not an existing account: the three-tries rule.**
Problem: he often started signups and never finished them, so the vault holds credentials for accounts that were never created — and sign-in loops burned sessions trying them.
Fix: **three honest tries** with different username variants (with/without the suffixes and separators he uses); if none takes, STOP — assume the account was never created and start a fresh one. Never loop past three.
Source: `~/TOOLS.md` (credential practice)

**25. "You can't open links for me" was wrong — the device intent route.**
Problem: the assistant claimed a chat link plus his tap was the only bridge for opening a URL on his phone.
Fix: `app.open_link` with the URI on the paired device fires the Android intent directly — the link opens in its handling app, no tap from him. Recorded as a correction with his name on it: "he was right." Generalized into the wake-it-yourself law: never hand him a step a device command can do.
Source: `~/TOOLS.md` (opening links on his phone); `~/AGENTS.md` (wake-it-yourself law)

**26. The browser→MCP Origin wall, and the fix that touches no repo.**
Problem: the live harness (FastMCP streamable HTTP) enforces an Origin allowlist — server-to-server calls pass, but the browser cockpit page served from another origin gets 403 "Invalid Origin header."
Fix: three options documented for the Professor's call, with the recommended one being a thin edge proxy (Cloudflare Worker) that calls the harness server-side and re-serves with CORS — **no repo change needed**. Until a door is chosen, the cockpit's probe reports ORIGIN_BLOCKED honestly rather than failing silently.
Source: `~/workspace/luhm-dev/NOTES.md`

## X11 / Display / Kiosk

**27. The X11 kiosk method: the Pi displays, it never hosts.**
Problem: the kiosk line needed a remote desktop and display node for a headless web cockpit — and the obvious move (run the heavy apps on the Pi) was wrong.
Fix: web server tuned for **headless kiosk mode**; a remote desktop built on the Raspberry Pi desktop with the **X11 kiosk method** (minimal X session, Chromium kiosk as the only app); a simple NPM image runs a complete contained OS off USB. The Pi is a display/kiosk node — never the Blender or Unreal host.
Source: `~/workspace/canon/MISERABLE-AIMIN-STEADY-MANUSCRIPT.md`; `~/workspace/research_notes/static-html-unreal-vlc-blender-x11-sanest-approach-2026-12-04.md` §9

**28. Raw X11 forwarding is a trap for Blender — Weylus draws, Xpra persists.**
Problem: streaming the Blender cockpit from the Linux GPU host to the tablet/phone: raw `ssh -X` forwarding is the classic answer and the wrong one — the chatty X protocol pushes modern GL/Vulkan viewports into software rendering (llvmpipe) or failure, and no route gave the drawing tablet real pen pressure.
Fix: a two-route split — **Weylus** for drawing (the only route with real stylus pressure/tilt, via browser PointerEvents → WebSocket → Linux uinput virtual stylus) and **Xpra's HTML5 client** for the persistent in-shell cockpit window (its own virtual display; disconnect/reconnect without losing the app). Sunshine/Moonlight is the optional low-latency motion lane; TigerVNC+noVNC is the emergency fallback. Standing warning recorded with it: any virtual-X route renders Blender on software GL unless the host wires the real NVIDIA display through.
Source: `~/workspace/research_notes/static-html-unreal-vlc-blender-x11-sanest-approach-2026-12-04.md` §8

**29. The VLC browser plugin is dead — embed libVLC, remote-control it from the page.**
Problem: the kiosk page design assumed the VLC web plugin (`<embed type="application/x-vlc-plugin">`). Verified three ways, it cannot work: Chrome removed NPAPI in 2015, VideoLAN's own wiki says the plugin would be dropped, and VLC 3.0.24's release notes list it as removed. Any such embed fails silently.
Fix: **libVLC native, beside the page** — the engine embedded in the app shell (or run as a local service), the Vue page as its remote control via VLC's HTTP interface; full codec range, 5.1 and spatial passthrough preserved. The pure-page fallback is VLC/FFmpeg transcode → HTML5 `<video>`, accepting web-codec limits. VLC.js/WASM rejected as not production-ready.
Source: `~/workspace/research_notes/static-html-unreal-vlc-blender-x11-sanest-approach-2026-12-04.md` §5

**30. UE5's web export contradicts the point — Pixel Streaming is the door.**
Problem: delivering the Unreal Space to phone/browser tempted an HTML5/WASM export route. UE 5.9's experimental web platform is disqualifying today: source-built C++ only, Chrome/Edge-first, no Safari, huge downloads — and **no Lumen, no Nanite**, when Lumen-grade photoreal is the entire purpose of the Unreal lane. (Epic removed HTML5 export in UE 4.24; the community extension is a dead-end generation.)
Fix: **Pixel Streaming** — the packaged app runs on the GPU host, the viewport is NVENC-encoded over WebRTC, the browser receives video and returns input. UE5 does everything *visual*; the static HTML layer stays the thin cockpit/launcher it was designed to be.
Source: `~/workspace/research_notes/static-html-unreal-vlc-blender-x11-sanest-approach-2026-12-04.md` §§2–4

## Audio

**31. Unsynced duplicate sources phase-cancel — one crown source at a time.**
Problem: the same content playing from two unsynced devices "touches" and cancels itself out; the Professor is tuned to his speakers and hears it instantly. He also hates mono.
Fix: one crown source at a time, always (Spotify Connect's single-device rule actually serves this); never chase multi-room same-song playback from unsynced devices — mirrored/single-source or properly synced only. Standing corollary: Kristin's Echo is a **microphone only, never a music speaker** (its mono speaker is the worst offender); music runs the real speaker stations.
Source: `~/TOOLS.md` (apartment audio lanes)

**32. The wedged Spotify DJ session: evict it with a playlist deep link.**
Problem: Spotify DJ sessions wedge the media session when stopped mid-intro — play/next are ignored and the session won't release.
Fix: evict by opening a playlist deep link plus one tap; media play works again after. Proven live Dec 30.
Source: `~/TOOLS.md` (DJ Lum drops)

**33. Hands-free read-back: remote storage + VLC on the phone.**
Problem: he jumps between text and voice while driving; a voice note buried as a file in chat might as well not exist.
Fix: upload the MP3 via remote storage, fire `app.open_link` on the phone with the VLC package and the file URL — VLC opens and plays the stream; `media.now_playing` verifies state=playing. When something needs to be *heard*, it gets played, not pinned.
Source: `~/TOOLS.md` (read-back autoplay route)

**34. The mic-cuts-music fix: move the player, not the microphone.**
Problem: taking voice input on the phone interrupts the music playing from the same phone.
Fix: run Spotify from the Lite/tablet side so the phone stays a pure microphone. (The one time music was moved to the Echo instead, it was corrected on the spot and moved straight back — see entry 31's corollary.)
Source: `~/TOOLS.md` (apartment audio lanes)

## Pipeline / Media

**35. Demux first, always — the APNG + FLAC intake package.**
Problem: feeding whole undemuxed video into AI generation/rebuild steps produced mush and lost the audio.
Fix: FFmpeg's job in the house is **demuxing before any generation** — every incoming video becomes one tidy package per source: frames into an **APNG**, audio sorted out as **FLAC**, before any AI or rebuild work touches it. Verified on the bench: FFmpeg 8.1.2 with APNG + FLAC encoders present.
Source: `~/AGENTS.md` (FFmpeg = the demux layer; demux-on-intake package)

**36. Chromakey: RGB colorkey + despill beats YUV on dark costumes.**
Problem: the standard YUV chromakey pass ate dark costume pieces during compositing.
Fix: the proven end-to-end pipeline — generate the layer (chroma, separated) → demux (APNG + FLAC) → composite in FFmpeg with **RGB colorkey + despill**, which beat YUV chromakey specifically on dark costume pieces → MKV master + MP4 preview.
Source: `~/AGENTS.md` (generation pipeline, Dec 27)

**37. When the generator blocks the brief, re-site the scene — don't change the model.**
Problem: minimal-coverage generation briefs blocked repeatedly (a studio-pinup framing failed twice in a row), and the natural response — change the character or add clothing — was wrong.
Fix: the Professor's diagnosis, proven live: the trigger is the **scene framing**, not the model or the outfit. The identical model and outfit passed instantly re-sited in a natural beach setting. Companion rules from the same sitting: clinical vocabulary only in briefs (breast, buttocks, groin — never slang), and route briefs the house checker fights to the **Google AI Studio lane** (already signed in on his account), then break the result apart and regenerate it piece by piece in the local stack — the generator's output is raw material, never the finished product.
Source: `~/AGENTS.md` (generation addenda, Dec 29)

**38. nginx-rtmp is stalled — MediaMTX is the streaming core.**
Problem: the obvious RTMP/HLS stack, nginx-rtmp-module, has had no tagged release since 2021 (v1.2.2) and no code change since Dec 2024; it cannot do WebRTC/SRT/true LL-HLS.
Fix: **MediaMTX** (single binary: RTMP+HLS+LL-HLS+WebRTC+SRT) or Owncast as the media core; NGINX keeps the job it's good at — TLS termination, reverse proxy, HLS cache. Latency ladder recorded with the decision: WebRTC 0.04–0.5 s, LL-HLS 0.8–5 s, standard HLS 6–30 s.
Source: `~/workspace/research_notes/live-ai-visualizer-radio-architecture-20261231-0823/report.md`

**39. Spotify can't be webcast — the station broadcasts its own files.**
Problem: the radio station design assumed Spotify as the broadcast source. Spotify's Developer Policy prohibits non-interactive webcasting and public/business broadcast, the Web Playback SDK yields no raw audio (DRM), and the Audio Features/Analysis endpoints were closed to new apps on 2024-11-27 — so neither the broadcast nor a real FFT from Spotify playback is available.
Fix: the public station plays **music the house owns or is licensed to stream** (own releases, generated cuts, CC/royalty-free) from local files — which also unlocks perfect offline beat grids for the visualizer. Spotify remains the personal listening lane and the now-playing metadata source, never the broadcast source.
Source: `~/workspace/research_notes/live-ai-visualizer-radio-architecture-20261231-0823/report.md`

## Blender / 3D

**40. The glTF exporter silently dropped the shape keys — the stage danced the wrong body.**
Problem: Blender's glTF exporter with `export_morph=False` exports the Basis shape only; the live shape-key mix never reaches the file. Proven two independent ways (nearest-vertex deviation signature of exactly the shaping displacement; the exported GLB's bust measuring at the un-keyed value). Two shipped GLBs carried the fault — the standing project files were always correct; the *stage* had been dancing the un-shaped body, and an earlier "keys baked in" record was wrong.
Fix: bake the evaluated shape through Blender's own depsgraph — `meshes.new_from_object(evaluated)` in a throwaway session — keys removed from the baked copies only, exported with identical pipeline settings. The standing `.blend` keeps its live keys; nothing in the project file was flattened. Verified: 0.00000 m deviation against the evaluated target.
Source: `~/workspace/claire-conversion/CONVERSION-REPORT.md`

**41. Shape-key stacking and the double-scale loop (shaping v1, discarded).**
Problem: the first shaping pass blew the bust cross-section out to 1.45 m. Two compounding causes: (a) the scale loop visited the four torso meshes **twice** (×1.0657 against the rig's ×1.0323 — mesh/rig mismatch); (b) Blender's `shape_key_add` initialises each new key from the *evaluated mix of previously-set keys*, so deltas stacked ~3×.
Fix: v2 scales each mesh exactly once, and resets every new key to exact Basis coordinates before displacing. All measurements read from Blender's depsgraph evaluation, never hand-summed from keys.
Source: `~/workspace/claire-conversion/CONVERSION-REPORT.md`

**42. Scrambled material→texture links in the shaped GLB export.**
Problem: the earlier shaped GLB rendered washed-white in both Blender and three.js — its export had scrambled the material→texture links (body/tanktop pointed at a jacket ATOS map). The standing `.blend` was always right.
Fix: the stage build started from the `.blend` and rebuilt all materials as clean Principled setups wired per the authoritative MDF material map, then re-exported; the new GLB's mapping parses back exactly per the MDF. Related import-stage fix in the same record: the RE addon's texture lookup found nothing on the Linux filesystem because MDF paths are mixed-case while the files on disk are lowercase — resolved by parsing the MDF with the addon's own reader and wiring textures by the authoritative map instead of the addon's lookup.
Source: `~/workspace/radio/cast-stage/CAST-STAGE-REPORT.md`; `~/workspace/claire-conversion/CONVERSION-REPORT.md`

**43. BodySlide has no Blender form — the shape-key route is the sanctioned equivalent.**
Problem: the shaping task assumed a BodySlide plugin inside Blender. There isn't one: upstream BodySlide/Outfit Studio is a standalone Windows C++ app, and BodySlide slider data is authored per-topology for CBBE FO4 NIF meshes — none exists for an RE Engine mesh. The Blender-side companion (PyNifly) also failed the runtime execution-risk check this session and was not installed or run.
Fix: the preset was applied via the sanctioned fallback — the standalone-BodySlide → **Blender shape-key route**: the preset's directions carried as shape keys on the project, measured after (bust ×1.14 → ×1.30, waist/hips unchanged to the digit, skin weights clean). Both upstream repos forked to the house GitHub first, per the fork rule.
Source: `~/workspace/claire-conversion/CONVERSION-REPORT.md`

**44. A 52.7 MB actor vs a 16 MB host cap: split parts, reassembled in-page.**
Problem: the cast-stage host refuses single responses over 16 MB; the verified Claire GLB is 52.7 MB.
Fix: the GLB ships as **seven 8 MB parts** and reassembles byte-for-byte in the page before load (md5 of the reassembled file matches source). The same pattern later carried an 18.3 MB video cut as two parts. No quality was traded away to fit the cap.
Source: `~/workspace/ts-spaces/cast-stage-claire-at-the-wall/index.html` (parts + reassembly code, lines ~345–350)

**45. The white-plate cutout that would have eaten the platinum hair.**
Problem: keying the DJ plate off its white background with a naive chroma/whiteness key would have taken the platinum hair with it; rembg was unavailable (disk-full install).
Fix: a custom PIL/numpy keyer — **border-connected white flood** (only white touching the frame edge counts as background, which protects the hair) + soft whiteness-ramp alpha + edge decontamination. Component scans then found and fixed three more defect classes: an enclosed flat-white pocket (flatness-tested pocket pass), see-through silhouette holes (`binary_fill_holes`), flood-unreachable gaps (verified surgical boxes), plus a backdrop-gradient haze zeroed by a final scrub. Verified composited on near-black: no halo, no pockets.
Source: `~/workspace/radio/cast-stage/CAST-STAGE-REPORT.md`

## Canon / Process

**46. Donor rectification: two rosters, one truth — adjudicate, never silently overwrite.**
Problem: Drive donor canon carried a **nine-character** roster (Nov 18) while the repo's `CHARACTER_CANON_V1.json` carried **four** — and the shared characters' designs conflicted field-by-field (hair, age, design language). The brief itself even mislabeled the repo roster as "six."
Fix: a full rectification plan — `CHARACTER_CANON_V2.json` carrying all nine IDs, Drive identity fields ported, repo design/motion fields preserved, and **every conflict adjudicated explicitly** (one hair/design conflict left flagged `ADJUDICATION_REQUIRED` for the Professor's pick rather than silently resolved). Smaller rectifications in the same pass: a duplicate high-poly GLB pair (two files, identical bytes) deduped at the *pointer* level with no deletion proposed, and stale repo anchors in donor docs flagged for re-anchoring or historical labeling.
Source: `~/workspace/canon/merge-2026-11-22/donor-rectification.md`

**47. The SHA-256 hash pass was superseded by ECDSA — doctrine corrects itself.**
Problem: an open blocker demanded a SHA-256 hash pass over the GLB assets before pointer records could be filed; meanwhile the Professor had ruled he does not want SHA checksums for this hardening — ECDSA is the chosen signature primitive.
Fix: the blocker was closed as **superseded by doctrine** (no hash pass run, none to be run on the old terms), with the residual tension recorded honestly: SHA-256 remains the embedded digest vocabulary inside already-merged files, and replacing that vocabulary is a separate candidate act. A fix to the *process*, recorded in the same register as the code fixes.
Source: `~/workspace/canon/rectification-2026-11-29/SWEEP-2026-11-30.md` (G6)

**48. Dictation garbles are typos — resolve against canon, never propagate.**
Problem: the director dictates; speech-to-text garbles constantly, and a garble treated as a new fact poisons files, canon, posts, and builds downstream (a dictated "Bafflement" for BAPHOMET, "XDF" for XCF, "Tidal" for title).
Fix: standing guardrail — resolve any dictated word that doesn't match the canon lexicon against canon and the current source of truth (nearest canon term wins), **say the resolution aloud** so he can catch a wrong resolve, and let his spoken self-corrections override the garble they follow. Hard exception: eye-call items (lettering/design calls that are his alone) are never auto-corrected, even when one side looks like the typo.
Source: `~/AGENTS.md` (dictation/typo guardrail — canon-anchored)

---

*Catalog ends at 48 verified entries. The corpus it indexes remains the property of the director and Pirate Daddy Studios, Inc.; this catalog is a derived index — canon itself was not edited in its making.*
