# Proof — Cathedral Rectification Program

Date: Wed Dec 30, 2026, ~21:20–21:35 EST · Seat: Lum (orchestrator), Cathedral pass worker
Order: Geoffrey, Final Form Cast (~21:20 EST) — full Professor approval to rectify, merge, build and deploy all GREEN milestones with rectified AMBER milestones; stop only on hard RED (human-only) gates; scorched earth authorized for dead weight; 4×4 steps, one verified step before the next opens.

---

## Step 1 — Hard audit + canon reconciliation

Eight-pass audit (canon, source truth, build/spec, likeness/detail, audio/format, licence/donor, exact asset/version, Crown-readiness) run over the 9 contradictions named in the Day-One sweep. Every change logged; nothing silently resolved.

| # | Contradiction | Verdict | Before → After |
|---|---|---|---|
| 1 | `lum-v2.glb` actor: one MEMORY.md bullet stated "wrong actor" as fact; its own evening update said unverified | **RECTIFIED** | MEMORY.md bullet rewritten: the actor inside the GLB is **unverified by render** and that line governs; the early "short-haired blue-white figure" report is demoted to an unconfirmed inspection report; re-export of verified Lum still owed; alignment-pass facts (file-verified, probe past the 24% stall, zero console errors, not screenshot-verified) folded in |
| 2 | "Kristen current wife" vs Kristin everywhere else | **RECTIFIED** | MEMORY.md: "Crystal ex; **Kristin** current wife — resolve wife to Kristin" |
| 3 | $600 to Kristin — open vs paid | **ALREADY SETTLED** | Verified in place in MEMORY.md: "PAID (his word Dec 30 evening) — task off, closed." No change needed |
| 4 | Belldandy's seat: "secretary (quarantined)" vs flex-seat rotation; release mechanics unsettled | **OPEN — marked, not resolved** | Stands as an open question for the Professor's Crown. Her seat file carries the quarantine and its release terms (Urd receipt + Professor Crown); operations follow the seat files |
| 5 | Urd/Skuld "architecture & GitHub" overlap in the AGENTS.md orchestration bullet, against the Dec 16 doctor-first correction | **OPEN — marked, not resolved** | Doctrine line left untouched (amending doctrine is the Professor's call). Seat files lead doctor-first (Urd = doctor), so operations are aligned; the wording overlap is logged here as an open question |
| 6 | Company-board-at-bottom-of-every-reply law (Dec 17) vs later minimal-HUD / phone-strip / sit-pretty doctrine | **RECTIFIED** | AGENTS.md board bullet annotated with the standing reconciliation: on phone the requirement is superseded by the minimal-HUD/sit-pretty doctrine (finished pieces surface, work backstage); the full board renders where the surface supports it (tablet/desktop) |
| 7 | Screenshot law: TEMP/analyze-then-delete vs the Dec 24 proof-receipt sealing for Geoffrey-provided screenshots | **RECTIFIED** | AGENTS.md chat-close bullet now carries the exception explicitly: screenshots/recordings/links Geoffrey himself provides are proof receipts sealed to canon; the TEMP rule governs all other uploads |
| 8 | Citizens Bank: Dec 4 notes say opened; Dec 27 Geoffrey said not set up | **OPEN — marked, not resolved** | MEMORY.md already carries the only defensible line: "Citizens Bank account unverified/parked — verify before relying on it." Left standing as an open question |
| 9 | Witching-hour proof audit section lagged: hangout masking still read "AMBER / fix in flight" after the clean rebuild verified SUCCEEDED | **RECTIFIED** | `proof-2026-12-30-witching-hour-avatar-hangout.md` gained a dated rectification addendum: clean rebuild verified SUCCEEDED ~20:59 EST (AMBER only as awaiting his grade); 3D Stage alignment pass landed/file-verified; GLB actor still unverified, re-export owed |

Audit passes beyond the contradictions: canon (all edits trace to a dated Professor order or a verified record), source truth (file truth over report prose in every fix), exact asset/version (GLB identity stated only as far as evidence reaches — unverified), Crown-readiness (no status promoted; AMBERs awaiting his eye stayed AMBER).

## Step 2 — Scheduler scorched earth

Six dead jobs removed via the cron tools; verified by a full `cron.list` (including disabled) afterward — all six absent, every aligned job untouched.

| Removed job | State before | Why dead |
|---|---|---|
| `oracle-bot-launch-loop` | enabled, hourly | Ran against the parked, API-key-gated Oracle — a loop firing at a RED gate |
| `filing-wave-reply-watch` | enabled, 2h | The filing wave landed Dec 30 |
| `drift-barbie-next-step-watch` | disabled, ownerless | Orphan definition |
| `copilot-pr625-check-dec21` | disabled runonce, Dec 21 | Stale one-shot definition |
| `dr-tessy-post-call-checkin-dec22` | disabled runonce, Dec 22 | Stale one-shot definition |
| `tiktok-lane-retry-2026-12-18` | disabled runonce, Dec 18 | Stale one-shot definition |

Untouched, verified still enabled: `belldandy-crew-milestone-watch`, `professor-daily-reminders`, `dad-griffin-jan3-leave-nudge`, `pirate-daddy-radio-rss-refresh`, `pirate-daddy-portal-refresh-channels`, `lum-host-cert-renewal-monthly`, `heartbeat`, and the runtime-managed system jobs. (Standing note from the alignment pass, unchanged: zero hooks exist, and the social-sweep looks ride chat sessions rather than dedicated crons — reported, not altered.)

## Step 3 — APK encapsulation (the Cathedral build)

**LuHm Shell v0.2.0 "Toy Box"** — design announcement: [`docs/luhm-shell-v0.2.0-toybox-announcement.md`](../docs/luhm-shell-v0.2.0-toybox-announcement.md). Complete updated project source shipped in this repo under [`luhm-shell/`](../luhm-shell/).

Done:
- The three sealed widget toys (dice-3d, task-list, task-list-mini) bundled **byte-for-byte unmodified** into `assets/toys/`.
- New branded Toy Box hub page: Winamp-style token-skinned chrome (one `--skin-*` block re-skins the whole shelf), percent/viewport layout, gold-on-black-glass language matching the stage.
- The shell provides the toys' `hatchWidget` bridge contract itself (localStorage-backed shim, per-toy keys) — the encapsulation socket; no toy file changed.
- Stage gained a gold Toy Box plate linking to the hub; version bumped to versionName `0.2.0` / versionCode 2; package `app.eggiebagelface.luhmshell` unchanged.

**AMBER — APK binary not rebuilt.** Every Gradle invocation this pass (foreground, background, `--no-daemon`, matched JVM args — four attempts) failed identically: the sandbox reaps the detached Gradle daemon during its startup handshake ("Could not receive a message from the daemon"; the daemon starts, burns CPU, dies without writing its log). The vendored toolchain (JDK 17, Gradle 8.9, SDK 35, offline Maven repo) is intact and built the verified v0.1.0 APK earlier on Dec 30 — this is an environment regression, not a project defect. Missing piece, named: a runtime where the Gradle daemon can live (a terminal session on Geoffrey's iron, or CI once the `workflow` scope lands — see RED list). v0.1.0 remains the installable APK.

## Step 4 — This proof

Written, committed, and pushed with the Step 1–3 changes in the same seal. Push verified via `git ls-remote` against `eggie-admin/Colossus`.

## RED list — what still needs Geoffrey's hand (human-only gates, untouched by design)

1. **Linphone password** — secure-card step; VoIP gate 1.
2. **Oracle console API-key paste** — VoIP/Hydra VM gate; no VMs until it falls. (The hourly launch loop that used to fire at this gate is now removed — Step 2.)
3. **Meta AI connect** — the one dark seat in the always-on four; his connect step.
4. **Telnyx upgrade/payment + eSIM install** — his payment approval and QR scan/thumb.
5. **Mercor interview** — parked until the home desktop rig is repaired (CMOS jumper first suspect); his hands on his iron.
6. **`gh` workflow scope** — `gh auth refresh -h github.com -s workflow`; unlocks CI-built APKs (and would have routed around tonight's daemon blocker).
7. Carried open gates from the Day-One board, unchanged: corporate D-U-N-S after Michigan review, share issuance (David conversation), PR #627 ruling, Claire RE-Mesh-Editor plain-words yes, design book v1 Crown, Google AI Pro credits/API key, Authenticator setup, phone-side default-app taps, FordPass VIN photo.

## Open questions left marked (never silently resolved)

- Belldandy release mechanics (contradiction #4).
- Urd/Skuld wording overlap in the AGENTS.md orchestration bullet (contradiction #5) — operations aligned doctor-first via the seat files.
- Citizens Bank status (contradiction #8) — "unverified/parked" stands.

---

*Cathedral pass complete: Steps 1, 2, 4 GREEN; Step 3 GREEN on source + design, AMBER on the APK binary for one named environment reason. No RED gate was touched.*
