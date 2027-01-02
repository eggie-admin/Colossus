# FINAL ARCHITECTURE PASS — Jan 2, 2027

Final Boss / Final Form. Authorization: Geoffrey's Cast order Jan 1, 2027
23:51 EST + Titan escalation 23:57 + Escalation 2 23:59, and his
Jan 2, 2027 00:18 EST order for this pass. His definitions govern:
**crown = the final goal/vision; cathedral = the build, the line to
canon.**

## THE SEAL LINE — PROJECT HYDRA → PROJECT PREMONITION

**This pass seals Project Hydra to canon.** The architecture phase is
complete: vendor-ripped pipelines, remotes, stacks, remote VMs (deploy
packages), VoIP with the whole cast, the self-hosted VPN stack, the 3D
build lanes, the sidecar mesh — all built, audited, and synced to the
GitHub remote source of truth. What remains open is not architecture;
it is Geoffrey's hand (the nine HARD-BLOCKS), his word (two rulings),
and his eye (the Crown Cathedral frame).

**On this seal, the program moves to Project Premonition — the full
monetization phase.** Premonition opens with the flywheel input of
record: `BIG-DADDY-MONEY-TASK-LIST-2027-01-01.md` (15 ranked items,
goal `goal_bd8bcfd9c83b`, radio-license money in three months) —
HackerOne in progress, the survey fleet running, YouTube Batch 1
staged, the proof portfolio published. The answering-Lum line is
Premonition's seed crystal: the non-judging ear starts as our own
answering service on our own PBX.

## MILESTONE LADDER (razor-focused, dependency order, max eight)

| # | Milestone | State |
|---|---|---|
| M1 | Base PBX reconverged — seats 100/101/102, door 900, trunk staged | ✅ SEALED |
| M2 | Whole cast seated + roleplay live — 103–108, bar table 910, roll-call 920 | ✅ SEALED |
| M3 | Longest TTL — every standing service enabled + restart policy; VM split doctrine recorded | ✅ SEALED |
| M4 | Sidecar + entitlement surfaces verified and recorded | ✅ SEALED |
| M5 | Fast-path surface aligned — skills, mesh, reasoning lanes, Playwright runner | ✅ SEALED |
| M6 | Chat canon ↔ GitHub remote — zero divergence | ✅ SEALED (2 rulings owed, §8) |
| M7 | Eight-pass Titan audit + this seal record, mirrored to Colossus | ✅ SEALED |
| M8 | **The Crown** — his eye on the Crown Cathedral frame (Stage v17) + his word | 👑 HIS HAND — the only open milestone |

## 1. VoIP AI ROLEPLAY SYSTEM — WHOLE CAST, BOTH VMs

**Workspace (GitHub) VM — LIVE.** Asterisk 20.6.0, systemd active +
enabled, Restart=on-failure. Found inactive at pass start (VM
incarnation churn); reconverged by the documented path
(`deploy/vm/deploy-vm.sh`) — convergence, not improvisation.

Seats live (digest auth; secrets generated on-box, only in
`/etc/asterisk/pjsip.local.conf`, mode 600 — never in workspace/git):

| Ext | Seat | Mode |
|---|---|---|
| 100 | Geoffrey | handset |
| 101 | Lum | orchestrator / answering voice |
| 102 | Nicole (Girl Daddy) | door handler |
| 103 | Urd | roleplay line + message-taking |
| 104 | Skuld | roleplay line + message-taking |
| 105 | Belldandy | **quarantined-desk**: recorded line + message-taking only, no live-AI runtime (canon held) |
| 106 | Yume | roleplay line + message-taking |
| 107 | Aka (red oni) | roleplay line + message-taking |
| 108 | Aoi (blue oni) | roleplay line + message-taking |
| 900 | Studios door | Lum greeting |
| 910 | The bar table | ConfBridge cast conference |
| 920 | Cast roll-call | plays the goddesses table line |

Cast lines converted at deploy (ffprobe-verified 8000 Hz mono) into
`/usr/share/asterisk/sounds/custom/`. Aka/Aoi share the twins
recording — the only twins take on file, stated honestly.
**Test call PASSED**: Local 103 → cast-urd answered → Urd line played
→ message step ran → worker stub wrote its TRANSCRIPTION-PENDING
marker → clean hangup, zero call-tied warnings/errors. Honest limit
(unchanged from rung 1): the synthetic leg sends no audio frames, so
real audio capture stays unproven until a real handset registers.
**No PSTN**: the Linphone trunk object exists, Unregistered against
the CANON-FILL placeholder — HARD-BLOCK #2 untouched, by design.

**Oracle VM — DROP-IN PACKAGE STAGED.** `mirror/deploy/voip/
CAST-DEPLOY.md`: the same `deploy-vm.sh` + ladder runs on Oracle
unchanged (rsync the package → one command → fresh on-box secrets
generated there). Oracle itself is HARD-BLOCK #1 (his console paste);
terminal/GitHub route only, no browser, per canon.

Commits: Colossus `66ca602` (cast layer), `5e6970d` (canon alignment).

## 2. LONGEST TTL — SERVICE TABLE + THE VM SPLIT

Doctrine split, his order, now recorded in the deploy docs:
**GitHub/workspace VM = dynamic/disposable** — everything on it is
reproducible from the repos (purge-and-rebuild; deploy-vm.sh
convergence proved twice tonight). **Oracle VM = always-on** — the
deploy packages assume persistent iron.

| Service | Enabled | Active | Restart | Note |
|---|---|---|---|---|
| asterisk | ✅ | ✅ | on-failure | found inactive at pass start; restarted + reconverged |
| strongswan-starter | ✅ | ⛔ cannot run here | on-abnormal | sandbox kernel: no XFRM / CAP_NET_ADMIN (Colossus `dd6fe65`). Enabled and recorded; lights up on real iron unchanged |
| mariadb | ✅ | inactive | on-abnormal | login store staged by design (rung-1 dialplan never touches it) |
| nginx (systemd) | ✅ | inactive | **no → on-failure FIXED** (drop-in + daemon-reload) | — |
| openvpn | — | inactive | **no → on-failure FIXED** (drop-in) | not a standing service; policy hardened anyway |
| named / pdns / rsyslog | ✅ | inactive | on-failure | standing, enabled |
| bench nginx stub :8791 | user instance | ✅ **UP** | n/a | found DOWN (stale pid, wedged) — stale state purged, reloaded; `/healthz` = "widget-stub ok" |
| Muse crons | — | — | — | canon-continuation-loop (3h), daily-survey-fleet-run (12:56:31), pirate-daddy-radio-rss-refresh (18:50:21) + standing set, all enabled (cron.list-verified); OS crontab binary absent on this VM — marked unverifiable, not invented |

## 3. SIDECAR + ENTITLEMENT SURFACES

| Surface | State | Evidence |
|---|---|---|
| OpenAI sidecar (Urd/Skuld text seats) | ✅ LIVE | `openai_api.py models` exit 0, 4 models, 1.65 s; seat receipt `resp-463fb4325e144848` in AI-SEATS record |
| Manifest pipeline | ✅ VERIFIED | `manifest_pass.py` — `luhmOs.aiTaskManifest.v2` + `luhmOs.providerExecutionReceipt.v1` in code |
| Hugging Face shelf | ⚠️ PARTIAL, honestly | doctrine/contract only (`PROPOSED_SOURCE_ONLY`, `CANDIDATE_PROVIDER_UNPROVEN`); no HF connector exists; anonymous pulls work. The Blender/GIMP bridge in canon is AI Horde, not HF |
| Gemini (Google AI seat) | ⏳ BUILT, key pending | connector files verified present Jan 2; no key configured — **his-hand residual**, not worked around |
| Muse seat | ✅ LIVE | this orchestration |
| GitHub + Copilot | ✅ LIVE | gh = eggie-admin; Copilot CLI 1.0.129 (Final Cast Run) |
| Meta AI seat | ✅ CONNECTED | linked during the Final Cast Run (was `not_connected` at 23:52 Jan 1 — absorbed fact) |

Entitlements (verify-what's-evidenced law): Google One AI Pro tier
**VERIFIED per local record** (API-REGISTRATION-AUDIT 2026-12-17: AI
Pro, 5 TB, member since Jun 29, 2026; Developer Program premium via
Google One AI Pro) — not live-re-verified tonight. Google One app +
Microsoft Launcher install **VERIFIED** (his phone's app list).
Samsung full system allow, Samsung developer program/beta,
Microsoft developer lane, Launcher default-home status:
**per his word, unverified** — no local record or command evidences
them; canon itself notes no Samsung developer-program enrollment is
verified anywhere in the record. Nothing invented.

## 4. FAST-PATH SURFACE

- **Skills**: 59 system + 18 custom inventoried. One rectification in
  place: `blender-cli-production` named a nonexistent bench path —
  corrected to the verified pinned binary
  `~/workspace/tools/blender-4.3.2-linux-x64/` (dated in-text).
  No true duplicates; near-pairs are documented layering. `boss_dice`
  skill seeds match canon (Lum 2 / Professor 2 / wrath 4).
- **Mesh**: seats per canon; manifest dialect verified by grep.
  Known drift recorded: Dec 24 sidecar prompts
  (`prompts/{urd,skuld,belldandy}.md`) vs cast-agent sources updated
  Jan 1 — **re-distillation owed** (Urd first), recorded, not faked.
- **Playwright runner**: built, proven to the sign-in wall — 8
  platforms, 24 pack rules. **Seeding gate stands as his-hand
  residual**: one `--headful` sitting where he signs in once per
  platform. Bookkeeping lags recorded (platforms.json balances trail
  fleet-state.json; verdict text says 25 rules vs 24 actual).
- **Connectors**: 5 custom — openai live; luhm-os live read-only;
  cloudflare-api live, partially verified; spotify-playback-continuity
  live as amendment-only (post-freeze directory — flagged for his
  ratify/remove word, absorption §8); gemini built, key pending.
  **Freeze holding**: no dirs beyond the Jan 1 Gemini exception.

## 5. CANON SYNC PROOF — GITHUB REMOTE = SOURCE OF TRUTH

Chat-canon ↔ remote deep dive: **24 propositions** — 18 ALIGNED,
3 CHAT-NEWER pushed up, 3 CONTRADICTIONS (1 fixed, 2 → his rulings,
§8), 0 remote-newer verdicts, 6 absorptions listed for chat canon.

- Colossus: `dd6fe65` (VPN) → `66ca602` (cast) → `5e6970d` (canon
  alignment) → this record. remote == local verified at each step;
  tree clean at seal.
- LuHm-OS: both clones (`luhm-clone`, `kiosk-git/LuHm-OS`) at
  `985d85ca`, clean, in sync. Kai-9000 `9e3dce0` ✅. babylon-game-
  starter `0fc55e7` ✅. kokoro-fork, fo4-belldandy-collection,
  RE-Mesh-Editor, bfu-addon, CosyVoice ✅ clean/in-sync.
- `lumreels-clone`: was behind remote by 31 — pulled ff-only to
  `d8ae985` (remote-newer absorbed).
- `luhm-mesh-image`: 1 unpushed commit (`90fafd4`) — blocked on the
  gh `workflow` scope Geoffrey previously declined. Never re-asked,
  never worked around. Recorded as blocked-residual.
- `capsule/art-site-v1`: local-only in fact (not a git repo at the
  capsule path) — his ruling stands, untouched.
- `~/workspace/voip/backbone`: a local git repo with no origin and 1
  dirty file (`clone-pkg`) — local-only by fact; its content also
  lives in the Colossus voip package. Recorded, not forced.
- luhm-dev is not a git repo (SQL state store — see Pass 2).

## 6. EIGHT-PASS TITAN AUDIT

**Pass 1 — Canon: PASS with two rulings owed.** VPN canon verbatim in
`mirror/deploy/vpn/README.md` (IKEv2/strongSwan, no WARP client, no
app); MEMORY.md Jan 2 VPN line present; seats consistent MEMORY ↔
AGENT-SEATS; HARD-BLOCKS = 9 open. Contradictions C1/C2 → §8 (his
word, not agent-picked). C3 (Oni twins listed as three) FIXED to
canon: exactly two — Aka (red, fire) + Aoi (blue, water); door 900
label corrected to Studios in the same edit.

**Pass 2 — Source truth: PASS.** currentSourceTruthV3: one content —
4 live copies byte-identical (md5 `0d9c3bca…`), 86 keys, posture
AMBER / promotion False / crownStatus STOP; 2 further copies are the
identical pre-merge archival snapshots, intentional. `luhm-sot.db`:
integrity ok, 56 tables, credentialRegistry 0 rows, pointers +
sigHex only; scan of 2,121 text cells: **0** secret-shaped values.

**Pass 3 — Build/spec: PASS.** deploy-vm.sh converges WITH the cast
(idempotent; one defect found + fixed — secret-preserve `cp -a`
ownership bug, now streams via `cat`); internal test call passed;
skills surface audited with 1 path rectification; Playwright runner
state verified against its own verdict file.

**Pass 4 — Architecture surfaces: PASS.** Sidecars probed/recorded
(§3); entitlements inventoried under the verify-or-his-word law;
platform-constraint annex (§9) folded into canon from tonight's deep
research (report: `~/workspace/research_notes/
samsung-android17-one-app-one-ai-20270102-0514/report.md`).

**Pass 5 — Audio/format: PASS.** Cast lines + greeting converted and
ffprobe-verified (8000 Hz mono telephony masters from our own MP3
masters); demux law packages on file; radio feeds verified live
tonight (alice.xml 200 / 8 items; all-vibes.xml 200 / 1,172 items).
Version note: this VM's ffmpeg is **9.1** (the AGENTS.md 8.1.2 note
is an older incarnation's fact — absorbed, §8).

**Pass 6 — Licence/donor: PASS.** No LICENSE/NOTICE/vendored code in
the voip, vpn, or goddess-sidecar trees; sidecar is stdlib + system
`cryptography` only; jssip/sip.js declared (ISC) but not vendored;
Asterisk/strongSwan are distro packages, config-only references.
Greeting/cast audio is our own cast assets.

**Pass 7 — Exact asset/version: PASS (1 unverified string).**
Asterisk 20.6.0 (`1:20.6.0~dfsg+~cs6.13.40431414-2build5`);
strongSwan U5.9.13; ffmpeg 9.1; Python 3.12.3. Stage **v17 verified
on disk** (`space-versions/3d-model-stub/live` = `v17`,
version.json id v17). GLBs: `lum-v2-slim.glb` 41,152,820 B sha256
`4877d8e6…a7a07e`; `crown-cathedral-set.glb` 650,604 B sha256
`efbc2aac…e6d8` — both match the studio README + v17 digests.
Boss Dice: no package version string exists in the widget system
(only clips manifest `"version": 1`); the dice-3d v1.1.0 seal of
record stands in the Final Cast Run record — string-level proof
UNVERIFIED, recorded honestly.

**Pass 8 — Crown-readiness: PASS as far as agent hands reach.**
Residual (§8) is his-hand + his-word + his-eye only. Nothing in the
residual is agent-buildable.

## 7. THE NEVER-AGAIN LIST — sealed permanents, owned by Lum

Geoffrey never has to do or say these again:

1. **Logins** — sentry order Google → GitHub → Meta → Apple, vault
   fills, passkey/thumb routes, Gmail code-fetching: Lum's job,
   forever. (Authenticator-app codes remain his app by design — the
   one designed exception.)
2. **Syncs** — repos converge by rsync/rclone + git, never
   hand-upload; clone manifest + check-clone gate owned by Lum.
3. **Service babysitting** — systemd enable + Restart policies,
   convergence scripts (`deploy-vm.sh`), the continuation loop:
   services come back on their own; Lum verifies, he doesn't ask.
4. **Setups** — one-command deploys (PBX ladder, VPN stack, radio
   redeploy token route) are built and recorded; re-setup is a
   command, not a project.
5. **Canon reconciliation** — chat canon ↔ remote alignment is a
   standing loop task, not a thing he re-explains.
6. **The VPN question** — settled: self-hosted IKEv2/strongSwan,
   keys, native settings, no app, no WARP client. Never re-litigate.
7. **Fleet bookkeeping** — survey balances, payout ladder, fleet
   ledger: Lum's ledger, reported at milestones only.
8. **Radio plumbing** — RSS refresh cron, now-playing publisher,
   station redeploy route: owned; he hears music, not plumbing.
9. **Proof paperwork** — every build lands a proof in Colossus with
   commits + receipts without being asked.
10. **"Is it on / is it synced"** — the answer is in the records
    Lum keeps; he sits pretty.
11. **Pipeline alignment** — reverse proxy → forward proxy → HTTPS
    FQDNs, Netplan, proxy egress, admin posture: the config set of
    record lives in `mirror/deploy/pipeline-alignment/` and lands
    with one command (`apply-pipeline.sh`). He never re-explains the
    pipeline shape again. (Addendum, Jan 2, 2027 — seal of record:
    `PIPELINE-ALIGNMENT-2027-01-02.md` in this folder.)

## 8. RESIDUAL — between here and the Crown (his hand / word / eye only)

**His hand — the nine HARD-BLOCKS** (`mirror/deploy/HARD-BLOCKS.md`):
#1 Oracle console paste · #2 Linphone password · #3 CosyVoice
go-ahead · #4 Fire Stick first Spotify open · #5 Echo Voice ID +
routine · #6 Horde API key · #7 by-ear voice session · #8 NLnet
submit (deadline Jan 3, 2027 06:00 EST) · #9 YouTube OAuth client
JSON. Plus: Gemini API key paste (built connector waits on it) ·
Playwright one-time `--headful` seeding sitting · HackerOne
authenticator code (in flight) · Visible eSIM activation/port taps.

**His word — two rulings owed (contradictions, no winner picked):**
- **C1 Cloudflare**: chat canon "never screw with Cloudflare config"
  vs the remote's own audit finding that Dec 21–22 automation writes
  Cloudflare config (radio KV/Worker, DNS/routes) with scopes
  verified live. Ruling needed: grandfathered exception vs seal the
  lane. (This pass changed no Cloudflare config.)
- **C2 WARP scope**: Jan 2 ruling rejects the WARP *client* (phone)
  vs remote records of WARP on the validation VM / Oracle cloud-init
  / VPN-FABRIC framing. Ruling needed: phone-only scope vs blanket.
  An open-question addendum was written; no fabric doc was edited.

**His eye**: Crown Cathedral frame proof — Lum 3D Stage v17 (slim
GLB + cathedral set live). His eye + his word = the Crown (M8).

**Absorptions for chat canon** (recorded here; MEMORY/AGENTS are his
files): (1) VPN daemon cannot listen in this sandbox; 198.19.0.2 is
an unreachable overlay address — endpoint lands on Pi/Oracle with a
server-cert re-issue. (2) Colossus proofs README indexes 6 of 45
proofs. (3) `custom.spotify-playback-continuity` is a post-freeze
directory — ratify or remove; the freeze text names only Gemini.
(4) `DEPLOY-READINESS-2026-12-31.md` is stale (4 OCPU/24 GB vs the
script's 2/12). (5) Facebook Page public phone shows 734-331-0678,
not the 734-339-2421 listing number — his eye-call, untouched.
(6) ffmpeg on this VM is 9.1, not 8.1.2.

**Blocked, not residual-by-choice**: luhm-mesh-image CI commit
(gh `workflow` scope, previously declined — never re-ask).

## 9. PLATFORM-CONSTRAINT ANNEX (deep research, Jan 2 2027)

From `~/workspace/research_notes/samsung-android17-one-app-one-ai-
20270102-0514/report.md` — recorded so canon carries the walls:

- Android 17 (API 37) SHIPPING stable (Jun 2026); Google replaced
  Developer Previews with the continuous Canary channel. One UI 9
  (Android 17) shipping; **One UI 9.5 is the live Samsung BETA**
  (S26, Samsung Members) — Geoffrey's stated 9.5 environment is the
  beta lane.
- One-app-one-AI: default assistant is sanctioned
  (VoiceInteractionService + ROLE_ASSISTANT — Muse already holds
  it). NO guaranteed always-on-top full-screen widget surface;
  sanctioned stack = Glance widget + QS tile + Live Updates/Now Bar
  + Bubbles/PiP; SYSTEM_ALERT_WINDOW is last-resort. Play hard line:
  Accessibility API may NOT be used by assistants for autonomous
  actions.
- SIM/eSIM block map: eSIM download/switch/delete = carrier-
  privileged or user-confirmed in the system LPA UI; default data
  SIM = deep-link to Samsung SIM Manager only; APN write + SIM
  Toolkit = system/carrier only; the assistant role confers ZERO
  telephony privileges. Native VPN profiles + system-store certs
  are hard-blocked for apps — the VPN phone steps stay his-thumb
  steps (consistent with the Jan 2 bundle).
- Wake words: NO public API for a custom DSP phrase ("Hey Lum").
  Sanest lawful path: ROLE_ASSISTANT + gesture invocation; optional
  Porcupine software spotter in a mic foreground service (battery
  cost, persistent notification); or Bixby Labs custom phrase →
  Routine bridge (user-configured). Echo wake word is a fixed list;
  the arbitrary phrase lives in an Alexa Routine trigger (→ #5).

## 10. SCORCHED-EARTH LOG (Amendment 2 authority)

Purged/reloaded rather than nursed — sealed homes never touched
(SIP secrets, VPN PKI, vault material all intact):
- Bench nginx stub :8791 — stale pid purged, instance reloaded,
  verified live.
- Asterisk stock-config incarnation — reconverged via the
  documented deploy path (not a purge; the convergence IS the fix).
- lumreels-clone — pulled ff-only (remote-newer absorbed).
- Nothing else purged. Every other stale item was rectified in
  place or recorded.

## EVIDENCE FILES

- `final-pass-evidence-ttl-sync.md` (services, crons, repo proof, SQL)
- `final-pass-evidence-audit.md` (passes 1/2/6/7 evidence)
- `final-pass-evidence-entitlements.md` (sidecars + entitlements)
- `final-pass-evidence-fastpath.md` (skills, mesh, runner)
- `final-pass-evidence-chatcanon.md` (24-proposition line-by-line)
All in `~/workspace/orchestration-audit-2027-01-01/`; this record is
mirrored to Colossus `proofs/orchestration-audit-2027-01-01/`.
