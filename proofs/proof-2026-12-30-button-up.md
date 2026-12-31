# Proof — Button-Up Program

Date: Wed Dec 30, 2026, ~21:49–21:55 EST · Order: Geoffrey, final-form authority — tune the crew, set up the VM, deploy the mesh, seal canon in the source of truth, button up the app surface with the privileges in hand; stop only on hard RED. Lane: Lum (orchestrator) + three workstream crews in parallel; workstream 4 run by the orchestrator directly. 4×4 discipline: each piece verified before the seal opened.

---

## Workstream 1 — Crew tuning + efficiency pass — **AMBER** (lane PASS; two standing Professor gates)

Deltas only, against `proof-2026-12-30-orchestration-alignment.md`. Full delta file: `~/workspace/button-up-ws1-deltas.md`.

- **Scheduler — PASS, verified post-scorched-earth.** Full `cron.list` including disabled: all six removed jobs confirmed absent (`oracle-bot-launch-loop`, `filing-wave-reply-watch`, `drift-barbie-next-step-watch`, `copilot-pr625-check-dec21`, `dr-tessy-post-call-checkin-dec22`, `tiktok-lane-retry-2026-12-18`). Zero disabled user jobs remain. The enabled set is exactly the aligned set (Belldandy milestone watch, Professor daily reminders, Dad Griffin Jan 3 leave nudge, cert renewal, portal refresh, radio RSS, heartbeat) plus runtime system jobs. No new or orphaned jobs. Nothing changed this pass.
- **Seat files — 3 fixes made** (the baseline found no drift; this pass went one step further and found it):
  1. `cast-agents/skuld.md` — register line claimed "Always present," contradicting her flex-seat status → rewritten: flex seat (Dec 27 standing deployment), not one of the always-on three.
  2. `cast-agents/belldandy.md` — same stale "Always present" claim → same flex-seat correction (branding/paperwork rotation).
  3. `cast-agents/AGENT-AND-SKIN-REGISTRY.md` — Yume LIVE row still claimed Dec 14 `avatar.get` verification, stale against the registry's own Dec 16 change log (bottle-girl variant applied, explicitly not re-verified) → row marked superseded; current live file flagged **UNVERIFIED** pending a fresh `avatar.get`. (A fresh `avatar.get` in a main sitting closes this; noted, not hidden.)
  No drift in `urd.md`, `yume.md`, `oni-twins.md`, `aka.md`, `aoi.md`. The AGENTS.md Urd/Skuld wording overlap was left untouched per standing orders — doctrine wording is the Professor's call; it stands as a marked open question.
- **Connectors — PASS, zero deltas.** GitHub connected; `gh` = eggie-admin (gist/read:org/repo — `workflow` scope still missing, standing gate); Gmail / Calendar / Docs / Drive connected; Spotify connected. No rate-limit signals.
- **Always-on four — one dark seat, unchanged.** **Meta AI confirmed `not_connected`** — not connected, per orders. Hooks: zero, identical to baseline.

## Workstream 2 — VM setup + mesh deployment prep — **GREEN on package; Pi NOT staged (blockers named)**

Built in [`mirror/deploy/`](../mirror/deploy/), all shell scripts verified `bash -n` clean (re-verified at seal time):

- `bootstrap-vm.sh` — idempotent VM bring-up: clone-or-fast-forward the GitHub workspace (reuses `clone-workspace.sh`), python3 check/install, stream service installed from the unit template, Drive supply pulled via `sync-drive.sh` (pull-only), status summary at the end. No secrets in any file; config comes from `mirror.env`.
- `mirror-stream.service.template` — systemd unit for `service/stream_server.py`.
- `pi-bootstrap.sh` — the Pi variant of the same flow.
- `node-layout.md` — updated: VM-cloned-from-GitHub-workspace pattern, Drive as file server (rclone/rsync pull-only, never hand-upload), bring-up order, rollback (stop the unit; the node is a clone and disposable).

**Pi staging — NOT done, and here is exactly why** (read-only checks + a completed workspace sweep, corroborated by `~/workspace/voip/deploy/PI-RECON-2026-12-27.md`):
1. No Pi hostname, IP, or SSH user exists in any file checked — the address is deliberately unrecorded. (The one LAN IP the sweep surfaced, `192.168.1.23`, is an example Mac address in a third-party project's README — not the Pi.)
2. Outbound SSH from this VM is disabled outright — the sandbox itself answers port-22 probes ("Outbound SSH is turned off for this assistant"). Plain `ssh`/`scp` staging from here is refused regardless of address.
3. The only sanctioned TCP path is the Tailscale proxy, and this VM is not joined to the tailnet — joining prints an approval link only Geoffrey can approve (his gate).
4. No `~/.ssh/config`, empty `known_hosts`; this VM's DNS is wildcard, so `.local` name lookups are not evidence.

**Staged, not deployed** — the package is complete and one approved route (Tailscale join, or a recorded Pi address reachable through it) away from landing. **Oracle: not attempted** — RED-gated on the Professor's API-key paste.

## Workstream 3 — Canon sealed in the source of truth — **GREEN**

- Backup before any write: `~/workspace/luhm-dev/luhm-sot.db.bak-2026-12-30-button-up` (byte-identical, SHA-256 matched at backup time).
- Mechanism: native tooling only — `python3 luhm_admin.py register-hex` → `hexRegistry`, status `REGISTERED`. No ad-hoc sqlite writes. Six entries registered, each a pointer + one-line summary + ECDSA receipt (sigHex 264), each statement carrying `promotion: false / crownStop: STOP`:
  1. `shell-doctrine-service-mirror` → `~/AGENTS.md` + CHAT-OPEN-DEFAULT.md
  2. `anatomy-ceiling-private-lane` → `~/AGENTS.md`
  3. `widget-to-apk-luhm-shell-v020-toybox` → cathedral + witching-hour proofs (source GREEN @ `9f4ba54`, binary AMBER)
  4. `generation-lane-verdict-own-horde-comfyui` → the Dec 30/31 backend research report (own-lane Horde/ComfyUI; public Horde NOT private; Venice fallback; Stability/fal unsuitable)
  5. `cathedral-and-witching-hour-outcomes` → both Dec 30 proofs
  6. `red-gates-open-2026-12-30` → the RED list below
- Verification, read back through the same tooling: `luhm_admin.py audit` → **PASS — no secret columns, hex valid, no un-Crowned GREEN** (before and after; re-confirmed at seal time). `hexRegistry` 7 → 13 rows; all six new rows present. `doctrineRegistry` unchanged: `currentSourceTruthV3`, promotion=0, crownStatus=STOP. Nothing was promoted; promotion remains the Professor's Crown.
- Tooling note, plainly: the prior-art Python signing scripts could not run — the `cryptography` package is not installed in this VM's Python. Signing only was done with the OpenSSL CLI against the same Tier-3 key files, producing the identical receipt format (ECDSA P-521/SHA-512, raw r‖s 264-hex, openssl-verified at signing). Registration itself went 100% through `luhm_admin.py`. Statements + DER signatures preserved at `~/workspace/luhm-dev/button-up-2026-12-30-sigs/` if the Professor wants the receipts re-cut through the Python route for lineage purity.

## Workstream 4 — App surface, within actual privileges — **PARTIAL (one check not callable from this lane)**

- **Spaces verified current** via `artifact.list` / `artifact.status`: **Lum 3D Stage** (`3d-model-stub`) — live build is v13, the alignment-pass edit; **Lum Hangout** (`lum-hangout`) — live build is v3, the clean rebuild. Both carry `placement: sidebar`. No builds running on either.
- **Not verifiable from this lane, stated plainly:** the `ui.sidebar` read/reorder tool is not in this subagent's callable toolset (only `ui.create_navigation_widget` loaded), so the navbar-vs-spaces-section pin of the 3D Stage could not be read or repaired here. `artifact.list` confirms the Stage sits in the sidebar catalog; whether it occupies a navbar slot is a one-call read for the parent lane, whose toolset carries `ui.sidebar`. No claim is made about the Muse app itself — only our shell-side surfaces (Spaces, sidebar, widgets) are ours to touch, and nothing in the app was modified.

## RED list — Geoffrey's hand only (untouched by design)

1. **Linphone password** — secure-card step (VoIP gate).
2. **Oracle console API-key paste** — Hydra/Oracle VM leg; not attempted.
3. **Meta AI connect** — the one dark seat in the always-on four.
4. **Telnyx upgrade/payment + eSIM install** — payment approval + QR/thumb.
5. **`gh` workflow scope** — `gh auth refresh -h github.com -s workflow`; unlocks CI-built APKs (Toy Box v0.2.0 binary).
6. **Mercor interview** — home desktop rig repair first (his hands on his iron).
7. **Tailscale join approval** — NEW from Workstream 2: the only sanctioned route from this VM to the Pi; joining prints an approval link for Geoffrey.
8. Carried, unchanged: corporate D-U-N-S after Michigan review · share issuance (David conversation) · PR #627 ruling · Claire RE-Mesh-Editor plain-words yes · design book v1 Crown · Google AI Pro credits/API key · Authenticator setup · phone-side default-app taps · FordPass VIN photo.

---

*Button-up complete: WS1 AMBER (lane clean, two standing gates), WS2 GREEN package / Pi blocked on named route gates, WS3 GREEN (canon sealed, audit PASS, nothing promoted), WS4 PARTIAL (Spaces current; sidebar pin check owed by the parent lane). No RED gate was touched.*
