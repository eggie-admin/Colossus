# Widget System — Hard Audit & Reconciliation
**Date:** 2027-01-01 (evening) · **Order:** Geoffrey, in the side chat "Love this hot song" (chat `7259b718-d7c9-4a84-8f82-caf7ddd4fe6b`, 2027-01-02T00:55Z)
**Seats:** Urd — alignment + GitHub · Skuld — architecture/R&D · Lum — orchestration (this report)
**Status:** PROPOSED findings. Nothing in this report seals, crowns, or edits canon. Canon changes are listed as PROPOSED for the Professor's Crown only.

**Yardsticks:** `currentSourceTruthV3` / CHAT-OPEN-DEFAULT (`~/workspace/canon/machine-layer-2026-11-23/CHAT-OPEN-DEFAULT.md`) · `widgetSystemCanonV1.json` (`~/workspace/luhm-clone/doctrine/`) + its source contracts (`glassPluginDockV1.json`, `npmPluginApkDeliveryV1.json`) · Dec 17 hardening (`~/workspace/gauntlet-2026-12-17/WIDGET-HARDENING.md`) · Dec 30 widget-toy + widget-to-APK doctrine (memory `2026-12-30.md` claims 3aabd7245, 64685690e, 9b314e564) · Dec 31 total widget vision (`~/workspace/widget-system/` + `CAGED-WIDGET-CANON-CHECKLIST-2026-12-31.md`) · Jan 1 launcher/harness audit (this folder, `AUDIT-LAUNCHER-HARNESS.md`) · standing widget canon in MEMORY.md/AGENTS.md.

---

## Eight-pass record

| # | Pass | Result |
|---|---|---|
| 1 | Canon | widgetSystemCanonV1 is `PROPOSED_SOURCE_ONLY_HOST_PROOF_PENDING`, `crownStatus: STOP`, `publicationAuthority: false` — correctly unsealed. But its host model (ChatGPT MCP Apps iframe) no longer matches the lived surface (Muse in-chat widgets + Spaces + Android scaffold). See DRIFT D1. |
| 2 | Source truth | currentSourceTruthV3: `AMBER_PROPOSED_SEAL_OF_TRUTH`, `promotion: false` — consistent everywhere checked. No file claims GREEN it hasn't earned. ✔ |
| 3 | Build/spec | Dec 17 shell spec (one shell, five modules) is only partially built: Dice built; Company Board exists as a separate Space, not a shell module; Gauntlet/Status and Truth-or-Dare never built. Android scaffold uncompiled. See D2, U1. |
| 4 | Likeness/detail | Hangout v9 figure is waist-up (`lum-idle.webp` 480×480, hard bottom edge) against the full-body masked-Lum canon. See D3. |
| 5 | Audio/format | No widget ships audio except via Media3 intent in the scaffold (declared, unbuilt). Teleprompter is text-only by design (his voice is the audio). No format violations found. ✔ |
| 6 | Licence/donor | Three.js MIT (CDN r128 in chat widgets; bundled in Spaces), Media3 Apache-2.0 declared in the scaffold catalog, RetroArch **not** forked (design language only — verified in `widget-system/README.md`). npm lane pins `jquery@3.7.1`, no CDN runtime, no install scripts (`npmPluginApkDeliveryV1.json`). ✔ |
| 7 | Exact asset/version | Dice exists in **three** builds (gauntlet Three.js d20 / widget-toys CSS die / batsu-widget-system faces) with no single version of record. See D4. All other assets cited with paths below. |
| 8 | Crown-readiness | Nothing widget-side is Crown-ready tonight: canon STOP stands, host proof still UNVERIFIED in the canon file itself, APK lane gated on first compile + device proof. Correct posture — the system *says* it's proposed, and it is. |

---

## ALIGNED (verified, evidence in hand)

**A1 — Canon honesty at the root.** `widgetSystemCanonV1.json` declares its own limits: `hostWidgetMount: UNVERIFIED`, `androidDeviceMount: UNVERIFIED`, `crownStatus: STOP`. currentSourceTruthV3 likewise `AMBER_PROPOSED`, `promotion: false`. The doctrine never overclaims — drift lives in practice, not in the source files. *(Files as read this audit.)*

**A2 — Dec 17 hardening law is real and followed where built.** One shell pattern, `hatchWidget` state bridge only (no localStorage), percent/viewport layout, ≥44–48px targets, theme variables, `fallback_text`, bottom-of-chat placement, no static content. The hardened dice fragment (`~/workspace/gauntlet-2026-12-17/widgets/dice-3d.html`, 4,595 B) checks every box on its own checklist. The teleprompter (Jan 1) follows the same pattern: bridge state, percent layout, bottom placement. *(WIDGET-HARDENING.md §4; side-chat record 2027-01-02T00:54Z.)*

**A3 — Widget-toy doctrine (Dec 30) executed as ordered.** Toy #1 dice and Toy #2 task-list (full + mini) sit in `~/workspace/widget-toys/` with a sealed INDEX, and were published to Colossus `widgets/` in commit `408e02d` ("Widget toys published: dice-3d + handwritten task list…"), matching his order that approved widgets be documented in the Colossus repo (memory claim 9b314e564 / e39ea7498). *(Local trees + `git log` verified this audit.)*

**A4 — Batsu rules port identically across every surface.** Python engine + JS mirror + three faces in `~/workspace/batsu-widget-system/` (wrath crossings 10/25 verified both engines, Dec 31), and the Kotlin port in the Android scaffold claims 1:1 rules with the same starting tally (Lum 2 — Professor 2). *(Memory claim 4795ee05; `widget-system/README.md` surface table.)*

**A5 — APK/update doctrine is internally consistent.** Dec 30 doctrine (branded, Winamp-skinnable APK; updates only from canon served from the remote repo) lines up with `npmPluginApkDeliveryV1.json`: Gradle/CAST release path, signing from approved secret store only, GitHub-Release-candidate-only distribution after the Crown gate, version+source-SHA binding, rollback receipt required. The scaffold README's update stream (GitHub Actions → signed APK → GitHub Release → Obtainium) is the same shape. *(Doctrine file as read; scaffold README.)*

**A6 — Samsung reality is respected in the current build lane.** No Samsung widget SDK is assumed anywhere in the live work: the scaffold deliberately does **not** declare `SYSTEM_ALERT_WINDOW` (last resort, off-by-default), PiP is the declared overlay lane, and the Jan 1 launcher audit proved no device command can place a native widget — the working surface is Spaces + in-chat widgets inside the Microsoft Launcher host. Research receipts agree (Microsoft Launcher has no plugin/theme API: `~/workspace/research_notes/microsoft-launcher-widgets-2026-12-31/REPORT.md`). *(Scaffold README §"Overlays, sanest first"; AUDIT-LAUNCHER-HARNESS.md §§4–5.)*

**A7 — Teleprompter was built the canon way.** Mutated from the existing Story Hour Teleprompter (`space:story-hour-teleprompter`, `~/workspace/ts-spaces/story-hour-teleprompter/`) instead of scaffolded fresh — the reuse-prior-builds law — and its workflow (rough stream → clean studio prompt → layered mutation) matches the production method. *(Side-chat record 2027-01-02T00:54Z; artifact catalog.)*

---

## DRIFTED (practice has moved away from canon of record)

**D1 — widgetSystemCanonV1's host model is stale. (Urd)** The canon file frames widgets as ChatGPT MCP Apps: `hostBoundary.chatGptMcpApps: "within tool iframe only"`, `pageWideOverlay: false`. The lived system is Muse in-chat widgets and Spaces (which *do* overlay in chat), the Muse app's own widget bridge, plus a native Android scaffold — and the Professor's Dec 30 dice ruling explicitly demands an auto-opening **overlay** widget on the top layer (memory claim 190c252e3). The canon's module families (chat, library, memories, assetFactory, music, avatars, yume, social, admin) also contain **no family for the things actually built since**: dice/batsu, task list, teleprompter, loop pad. The file is honestly labeled PROPOSED — but it describes a host the work no longer ships to. → PROPOSED canon change P1.

**D2 — The Dec 17 "one shell" never became one shell. (Skuld)** Hardening §3 specifies a single shell with five modules. Reality: Dice (fragment), Company Board (standalone Space, `~/workspace/ts-spaces/company-monster-girl-board/`), Console (standalone Space), Gauntlet/Status and Truth-or-Dare (never built), plus later arrivals (Batsu system, teleprompter, loop pad, Hangout) each in their own tree. State is per-widget via the bridge, not shell-shared. The shell exists as a *pattern* (A2), not as a *shell*. → PROPOSED P2.

**D3 — The floating Lum widget still isn't full-body. (Skuld)** Jan 1 canon: huge, masked, full-body, dancing as top overlay. Hangout v9 ships a waist-up idle (`lum-idle.webp`, 480×480, hard bottom edge); no full-body idle animation exists on the shelf (full-body = still plate + 3D dance frames only). The Android scaffold's plate is a drawn placeholder silhouette pending the keyed `lum-float.webp` swap. This gap was already reported to the Professor on Jan 1; it remains open and is the single largest likeness/detail drift in the system. *(Scaffold README; Jan 1 session record.)*

**D4 — Three dice, no version of record. (Urd)** (a) gauntlet hardened Three.js d20 with numbered faces (Dec 17), (b) widget-toys CSS die, text-free, sealed as Toy #1 (Dec 30), (c) batsu-widget-system roller faces (Dec 31). AGENTS.md law (Dec 31) says a roll counts only live in the chat widget — but doesn't name *which* build is the widget of record. The Dec 30 toy canon ("Toy #1 is the white 3D dice") points at (b); the Dec 17 hardening points at (a). → PROPOSED P3 (his pick, eye-call class).

**D5 — Overlay permission granted vs scaffold posture. (Skuld)** Dec 31, the Professor directed the widget system be "allowed to sit on top of things — I've allowed all this stuff" (memory claim 14a55e17). The scaffold deliberately does not declare `SYSTEM_ALERT_WINDOW` (sane default, README-documented). Not a violation — a tension: his grant is on record, the build defers it. Needs his word on whether the sideload lane takes the permission or PiP stays the ceiling. → PROPOSED P4.

**D6 — Seat map in CHAT-OPEN-DEFAULT §10 is stale (carried from the Jan 1 orchestration audit).** It places Lum/Urd/Belldandy on ChatGPT and Skuld on Google AI; the verified Jan 1 reality is the OpenAI sidecar seats + Google-as-database. Already PROPOSED there; noted here because widget doctrine inherits the same seat claims (glassPluginDock assigns module owners, e.g. avatars → `skuldResearch`). No new action; rides on the earlier proposal.

---

## UNVERIFIED (no evidence either way — not guessed)

**U1 — Android scaffold has never compiled.** Its own README: no Android SDK/Gradle/kotlinc on the VM, no wrapper jar. "Buildable-shaped, unverified." Every APK-doctrine claim downstream of it (A5) is therefore doctrine-aligned but **proof-pending**. First compile on SDK iron is step 1 of its own next-steps list.

**U2 — Host proof.** Canon's own `hostWidgetMount` / `androidDeviceMount` remain UNVERIFIED, and the Dec 17 checklist item "verify on his phone + tablet" is still open. In-chat widgets demonstrably render in his app (teleprompter, dice, task list all shown and used), but no formal host-proof receipt exists in the doctrine tree.

**U3 — "Widgets auto-install on his desktop" (Dec 17 standing note).** The Jan 1 launcher audit found no command or route that places a native widget; Spaces open from the app/sidebar. Whether any widget has ever landed on his actual Android desktop could not be verified from files or chats this audit. Treat the Dec 17 note as aspirational until a device-side sighting is recorded.

**U4 — Caged Canary WebView widget.** The Dec 31 checklist (`CAGED-WIDGET-CANON-CHECKLIST-2026-12-31.md`) is entirely unchecked — every item (netplan, VPN profile cloned into the Canary WebView environment, PowerDNS, Drive mount, YAML configs) is a plan with research behind it (`~/workspace/research_notes/caged-webview-canary-widget-20270101-0422/`), not a built system. Stack files exist under `widget-system/stack/` (nginx conf, servlet, SQL, netplan, VPN) but nothing evidences them running. Status: scaffolded, UNVERIFIED as deployed.

**U5 — Teleprompter's downstream pipeline.** The rough-stream → studio-prompt workflow is ordered and the prompter half is live; no recording session has run through it yet in the chat record, so the audio half (and the 5.1→stereo mutation lane from tonight's research) is UNVERIFIED in practice.

---

## RECTIFIED (amber, inside existing authority — done this audit)

**R1 — Teleprompter registered in the collection manifest.** It existed in no registry: not in `widget-toys/INDEX.md`, not in Colossus `widgets/`, not in any canon family. Added as **Toy #3 (PROPOSED — built, not yet sealed)** to `~/workspace/widget-toys/INDEX.md` with form, function, flow, and status. It is *not* published to Colossus and *not* written into canon doctrine: his Dec 30 order covers **approved** widgets, and he hasn't sealed this one yet. Publication is a one-step follow once he Crowns it.

No other rectifications were made. No canon doctrine file was edited. No drift was "fixed" by rewriting doctrine to match practice.

---

## PROPOSED canon changes — for the Professor's Crown only

- **P1 (Urd):** Amend `widgetSystemCanonV1` → V2 (or a V1 addendum): name the actual hosts — Muse in-chat widget bridge + Spaces as the primary surface, Android companion app as the native lane, ChatGPT MCP Apps demoted to a legacy/secondary host. Add module families for the built reality: `dice/batsu`, `taskList`, `teleprompter`, `loopPad`, `hangout`. Keep `crownStatus: STOP` until host proof lands.
- **P2 (Skuld):** Rule on the shell: either (a) promote the Dec 17 shell *pattern* to the official architecture (modules independent, shared bridge-state law — what practice already does), or (b) re-commit to building the literal one-shell Space and fold the modules in. (a) is the sanest approach; (b) is the Dec 17 letter.
- **P3 (Urd):** Name the dice of record among the three builds (gauntlet Three.js d20 / widget-toys CSS die / batsu faces) and retire or archive the others under it. Eye-call class — his pick.
- **P4 (Skuld):** Rule on `SYSTEM_ALERT_WINDOW`: accept his Dec 31 overlay grant into the sideload lane of the companion app, or seal PiP as the permanent overlay ceiling. Either ruling closes D5.
- **P5 (Lum):** On his Crown of the teleprompter: publish it to Colossus `widgets/` with documentation (per the Dec 30 approved-widget order) and register it under the P1 family name.

---

## Live inventory vs doctrine (spot-check)

| Widget | Doctrine claim | Live state (verified) |
|---|---|---|
| Teleprompter | — (not in canon) | In-chat widget live Jan 1; Space ancestor exists; now INDEX Toy #3 (R1) |
| Boss Dice | Toy #1 sealed Dec 30; AGENTS law: rolls count only in chat widget | Three builds exist (D4); batsu system tested Dec 31; score Lum 2 — Professor 2 |
| Lum 3D Stage | Default cockpit, pinned in navbar | Space `3d-model-stub` exists; actor GLB render unverified (Jan 1 record) |
| Lum Hangout | Full-body masked dancing overlay | v9: figure-free MP4 bg + waist-up idle (D3) |
| Loop Pad | — | Space `lum-loop-pad` exists; no doctrine entry |
| Company Board | Dec 17 shell module #2 | Standalone Spaces (`company-monster-girl-board`, `company-board`); not shell-wired (D2) |
| Task list | Toy #2 sealed Dec 30 | In widget-toys + Colossus (A3); Kotlin panel in scaffold (in-memory state) |
| Lum Pet / Floating Lum / LumOS Shell | — | Spaces exist in catalog; no doctrine entries — same registration gap the teleprompter had |

*Filed alongside AUDIT.md, AUDIT-BELLDANDY.md, AUDIT-LAUNCHER-HARNESS.md, SKILL-MAP.md, SUMMARY.md. Companion rectification: `~/workspace/widget-toys/INDEX.md` (Toy #3 entry).*
