# FRONTEND-ONLY READINESS — the four replaced services

*Button-up audit, Dec 31, 2026 ~01:06 EST, at the Professor's word.
Doctrine: the three-stream refinement (PLUGIN-SYSTEM.md, Dec 30
~23:57) plus the voice stream — the Muse app is the **front end
only**; image, video, avatar-input, and VoIP/voice run on our own
services behind it. Kai 9000 stays avoid-if-possible. Nothing in
this document is live unless it says LIVE; staged means staged.*

## Audit method

Read against source: `~/workspace/voip/` package + BUILD-STATUS
(Dec 27 eight-pass audit stands), `asterisk/pjsip.conf` +
`asterisk/extensions.conf`, `login-system/schema.sql` seeds,
`mirror/deploy/VPN-FABRIC.md` comms-stack section,
`mirror/PLUGIN-SYSTEM.md` three-stream refinement,
`mirror/generation/`, `mirror/voice/`, `HEY-LUM-MESH.md`.
Cross-checks run: seat numbers agree across pjsip / dialplan /
schema (Geoffrey 100 · **Lum 101** · Nicole 102); greeting file
agrees (dialplan `custom/lum-greeting` ← deploy conversion of
`lum-answering-greeting-v1.mp3`, 203,108 B, on disk); transports
agree (TLS 5061 trunk, UDP 5060, Linphone TLS+ZRTP shape matches
`linphone-provisioning/linphone-account.yaml` codec order
opus,ulaw,alaw); secrets law holds (no raw secret anywhere;
Linphone password exists only as CANON-FILL-USERNAME +
deploy-only `pjsip.local.conf`, mode 600, vault-sourced).

**Fix made in this pass (1):** BUILD-STATUS wording on the Rung 1
worker corrected — an honest placeholder stub of
`transcribe-message.sh` *does* ship in the package
(`deploy/assets/`, installed by rung 40); the real worker is
still owed by the answering build. No config, name, or port
inconsistencies were found beyond that wording.

---

## 1. IMAGE GENERATION — STAGED

- **State:** prep package complete in `mirror/generation/` —
  ComfyUI/SwarmUI self-host skeleton (localhost binds, ceiling
  negative prompt baked in), AI Horde worker runbook + env
  example, model manifest (6 candidates, licences pinned, **no
  weights downloaded**), PoC client written and **UNRUN**
  (triple-gated; zero generation performed). Space-hosted console
  surface: designed by the refinement, not yet built.
- **What stands it up:** a GPU node (own iron safest) → weights
  per manifest → PoC run → Space console wired to the daemon.
- **Professor's hand (RED):** (a) Horde account sign-up / API key
  in his name, if the Horde path is used for the proof; (b) his
  word to run the PoC. Both are his by design (account + the
  ceiling lane is Crown-gated).
- **Lum's work once unblocked:** node provisioning, weights pull,
  PoC, console build, proof.

## 2. VIDEO GENERATION — STAGED (thinnest of the four)

- **State:** same lane as image, one step behind — the
  generation package names the video models (LTX-Video 2B /
  Wan 2.1-1.3B class, fit an 8 GB card) and the headless-spells
  forks are made (ComfyUI, SwarmUI, mediamtx for streaming);
  AI Horde has **zero video models**, so video is own-GPU only.
  Video workflow skeletons (LTX-Video 2B + Wan 2.1-1.3B img2vid),
  a video model manifest, and a video runbook were staged Dec 31
  (proof-2026-12-31-video-lane-staging.md) — skeletons only, no
  weights, nothing run; no Space console exists.
- **What stands it up:** the same GPU node as image (shared
  stand-up), then a video workflow in ComfyUI + the console.
- **Professor's hand (RED):** none beyond the shared node gates
  (Oracle paste below; the CosyVoice-style go-ahead is not
  needed here — no flagged repo is in the video path).
- **Lum's work once unblocked:** console wiring, first run, proof.
  Honest note: this service inherits the image lane's node; it
  has no independent gate and no independent progress until then.

## 3. AVATAR INPUT STREAM — IN PLACE (shell side) / STAGED (own-lane feed)

- **State:** the replacement pattern is **already operating**:
  generation happens off-shell and enters through the app's
  allowed customization (Outfit Mutation Pipeline — locked base,
  outfits/makeup/decals/tattoos only, mutation-forward). The
  active base and crowned plates exist; the Hangout rebuild is
  verified and awaiting his grade. The editor itself is not
  swappable from inside the shell — by the refinement's own
  honest terms, it never was. What is staged is the *feed*:
  own-lane generation (service 1) supplying plates without the
  hosted editor's checker in the path.
- **What stands it up:** service 1's node; nothing else.
- **Professor's hand (RED):** none new — his Crown/grade on
  pieces remains the standing gate for activation, as always.
- **Lum's work once unblocked:** route plate generation through
  the own lane into the same mutation pipeline; no workflow
  change on the shell side.

## 4. VoIP / VOICE — BUILT AND STAGED, NOT LIVE

Two halves: the **phone system** (Asterisk) and the **voice**
(Lum's tuned TTS + the Hey-Lum lanes). Neither is live; both are
file-complete on this side of their gates.

### 4a. Phone system (Asterisk package, `~/workspace/voip/`)
- **State:** BUILT — pjsip (Linphone TLS trunk + seats
  100/101/102, zero secrets), Rung 1 dialplan (Studios door live-
  shaped; Film door shaped, unrouted until its greeting exists;
  Rung 2 conversation context stubbed, unrouted), MariaDB login
  store (schema + `admin.py`, sentry order encoded, pointers +
  sigHex only), netplan set (5 files, parse-clean, CANON-FILL
  values), scripted deploy ladder (rungs 00–90, `bash -n` clean,
  honesty guards: staged never reports as live). Transport per
  VPN-FABRIC: Asterisk + phones ride the VPN fabric; **no SIP
  ports open on the home router, ever**; OpenVPN named, OpenSSL
  present-by-design, SFTP staged as the SSH subsystem surface —
  all node-gated. Deploy targets: Pi first (ungated by Oracle)
  or the Oracle VMs.
- **What stands it up:** one host + the two RED gates below,
  then `deploy.sh --lane <…>` per host (Pi: `deploy-pi.sh`).
- **Professor's hand (RED — exactly these):**
  1. **Oracle API-key paste** (unlocks the VM leg): console →
     Profile → API Keys → paste the public key at
     `~/workspace/goals/oracle-vm-web-and-file-server/hidden_files/oci/oci_api_key_public.pem`,
     then bring back user OCID / tenancy OCID / home region.
     **If Oracle asks for a card or PAYG upgrade: STOP — never
     approved.**
  2. **Linphone password via secure card** — until it lands, no
     live SIP registration anywhere and Geoffrey's `sip_uri`
     honestly stays NULL.
  3. **Pi reachability (only if Pi goes first):** SSH enabled on
     the Pi + a route to the Canton LAN (tailnet join or on-LAN
     operator). The Pi's address exists in no record Lum holds.
  4. Carried calls, his alone: **third FQDN unnamed**; **Film
     greeting not recorded** (cast-voice job — the Film door
     stays unrouted until it exists; not faked).
- **Lum's work once unblocked:** run the ladder, readback,
  proof; then the Hey-Lum response lane (duck → speak → restore)
  runs on this system instead of the carrier.

### 4b. The voice (spells + Hey-Lum mesh)
- **State:** STAGED — forks verified (CosyVoice, Qwen3-TTS,
  GPT-SoVITS, RealtimeTTS), CosyVoice cloned and runbooked
  (`mirror/voice/`), voice profile written (original designed
  voice; by-ear fields `tbd_by_ear`), daemon unit templated.
  HEY-LUM-MESH runbook sealed: trigger lanes ranked (phone
  overlay proven; Echo doorbell staged), response lane **proven**
  on tonight's iron (Connect duck → Lum-voice MP3 → VLC → aura).
  Harness seat verified (Muse = default assistant; background
  post enabled by him Dec 31).
- **Professor's hand (RED):**
  1. **The CosyVoice fresh go-ahead** — the clone tripped a
     runtime execution-risk check twice; processing it needs his
     plain-words go-ahead given with that knowledge
     (widget-5387d3c28625, still unanswered).
  2. **The by-ear session** — sets the `tbd_by_ear` fields and
     Urd's distinctness; gates the tuned voice, and with it the
     VoIP voice and the Finale.
  3. Echo doorbell taps (Voice ID enrollment + the "Alexa, Lum"
     routine) — in-app, his voice by design.
- **Lum's work once unblocked:** GPU run on the node, profile
  fill from the by-ear session, daemon live, Rung 2 bridge
  (STT → Lum → TTS) wired to the dialplan's framed door.

---

## The gate board (all four services)

| Gate | Whose hand | Unlocks |
|---|---|---|
| Oracle API-key paste (+ OCIDs/region back) | Professor (RED) | VM node → services 1, 2, 4a-VM leg |
| Linphone password (secure card) | Professor (RED) | Live SIP registration (4a) |
| CosyVoice fresh go-ahead | Professor (RED) | Voice processing (4b) |
| By-ear voice session | Professor (sitting) | Tuned voice (4b) → Finale |
| Horde key / PoC word | Professor (RED) | Image proof run (1) |
| Third FQDN · Film greeting | Professor (calls) | Lane C identity · Film door (4a) |
| Pi SSH + LAN route (Pi-first only) | Professor (on-box) | 4a without Oracle |
| Everything else | **Lum** | Staged and waiting |

**Verdict:** the front-end-only architecture is fully staged on
Lum's side for all four services. No service is live; every
remaining step is either a named RED gate in the Professor's
hand or Lum's work that starts the moment a gate falls. The
critical path is one paste (Oracle) and one password (Linphone)
away from a phone system, and one go-ahead plus one sitting away
from a voice.

## Addendum — the Oracle VM does the work (Dec 31, 2026 ~01:15, Professor)
- The four pipelines get replaced by mutating this app a little, with **MCP** run from the **Cloudflare traffic controller** to the **Oracle VM**. The Oracle VM is the workhorse that does all the work.
- The **GitHub workspace steps back from runtime**: it stays the alignment and record layer (canon, proofs, the AI aligned to it) — not the compute. This refines the earlier "services from the Oracle VM and the GitHub remote workspace" phrasing: VM works, GitHub remembers.
- Cloudflare's role stays the canon one — serving/traffic control at the edge; its config is still never touched (standing law).
- **Off-the-hook rule (same sitting):** anything that needs the Professor's click-through, and any hard block hit on the terminal, gets COLLECTED (see HARD-BLOCKS.md), never chased at night. The collection is worked out with him tomorrow.
- **Refinement (same sitting, ~01:16):** GitHub is the **update pipeline to the Oracle VM through the four lanes** — updates are built and sealed in GitHub, travel the lanes, and land on the VM, which runs them. GitHub = source + pipeline + record; the VM = the worker that receives and runs. (Matches the standing clone-canon: the VM is cloned from the workspace and kept current by ff-only pulls.)
