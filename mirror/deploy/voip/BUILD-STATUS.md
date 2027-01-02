# Phone-system package — BUILD STATUS

Pirate Daddy Studios phone system · cast build, Dec 27, 2026
Design of record: `ANSWERING-LUM.md` (sealed). Method: vendor
example first, fill to canon, numbered ladder (standing method).

## BUILT — files on disk, verified Dec 27, 2026

### This cast (the phone-system package)

| File | Bytes | What it is |
|---|---|---|
| `netplan/README.md` | 2,640 | The ladder + TTL ordering, deploy rule, CANON-FILL discipline |
| `netplan/00-base.yaml` | 1,082 | Every clone: networkd, OCI DHCP, Cloudflare DNS, data metric 100 |
| `netplan/50-voice-lane.yaml` | 1,806 | VoIP tuning: voice VLAN lane, table 100, metric 50, policy routing, no second default route |
| `netplan/60-vm-a-studios.yaml` | 1,131 | VM-A identity addressing (CANON-FILL placeholders) |
| `netplan/60-vm-b-film.yaml` | 1,043 | VM-B identity addressing (CANON-FILL placeholders) |
| `netplan/60-vm-c-third.yaml` | 1,127 | VM-C identity addressing (CANON-FILL placeholders) |
| `login-system/schema.sql` | 9,690 | MariaDB store: lanes, users, identities (sentry), extensions, sessions, call_messages. Pointers + sigHex only; seeds: Geoffrey 100, Lum 101, Nicole 102 |
| `login-system/admin.py` | 8,432 | Python admin CLI: add-user, assign-extension, link-identity, list. No phpMyAdmin, no raw passwords (verifier-only) |
| `asterisk/pjsip.conf` | 3,389 | Linphone trunk (TLS) + seats 100/101/102. Zero secrets — vault-sourced `pjsip.local.conf` at deploy |
| `asterisk/extensions.conf` | 5,387 | Rung 1 dialplan: Studios door (Lum greeting), Film door, shared message-taking; Rung 2 context stubbed, unrouted |

All five netplan YAMLs parse clean; `admin.py` byte-compiles clean.

### Already built before this cast (same workspace)

- `lum-answering-greeting-v1.mp3` — the Studios greeting the
  dialplan plays (conversion to 8 kHz wav is a deploy step, noted
  in `extensions.conf`).
- Cast voice pool: 25 tracks in `pool/` + the bar singles in this
  folder; busy-bar bed `pool/bar-bed-busy-v1.mp3`.
- The game Space "Numb — Call the Bar" (`numb-call-the-bar`).
- `linphone-provisioning/linphone-account.yaml` — SIP provisioning
  shape (username/password placeholders; password = vault only).
- `backbone/` — `bootstrap-ubuntu26.sh` (clone toolchain),
  `cloud-init.yaml` (first boot), `netplan-99-luhm.yaml` (the
  workhorse's own rung-99 file — this package aligns with it and
  does not replace it).

## STAGED — designed and file-shaped, not yet live anywhere

- **MariaDB store**: schema + admin CLI are built; no database has
  been created on any box yet. First live home is the Pi (design:
  "first home"), then the VMs.
- **Asterisk PBX**: **LIVE on the workspace VM** (Jan 1, 2027 —
  see the LIVE section below): rung 1 internal only, verified
  end-to-end on an internal test call. On every other box the
  configs remain staged skeletons; nothing answers a real
  (PSTN) call yet — no trunk exists anywhere.
- **Rung 1 worker**: `transcribe-message.sh` is referenced by the
  dialplan and specified in its comments. **Audit note (Dec 31,
  2026):** an honest placeholder STUB does ship in this package at
  `deploy/assets/transcribe-message.sh` and rung 40 installs it —
  the *real* worker (transcribe + summarize + register pointers)
  still ships with the answering build. Earlier wording here ("not
  this package") referred to the real worker; the stub's presence
  is the staged state, and the readback reports it as such.
- **Net Plan set**: correct-shaped and canon-filled, but every
  deploy value is a marked CANON-FILL placeholder (RFC 5737
  documentation addresses). No VM runs these files yet.
- **Rung 2** (full-conversation Lum): design only; a labeled,
  unrouted placeholder context in the dialplan.
- **5.1 masters, two-widget/two-call vision, Net Plan balancing
  across three live VMs**: design sections in `ANSWERING-LUM.md`,
  no build.

## LIVE — workspace VM stand-up (Jan 1, 2027, the Professor's Cast)

He overruled the Pi-first staging from his car: rung 1 stands up
on the workspace VM now. Deploy variant: `deploy/vm/` —
`deploy-vm.sh` (one command, idempotent; a replacement VM
re-runs it and converges) + `deploy/vm/README.md`.

- **Asterisk 20.6.0** (apt, headless, `--no-install-recommends`)
  under systemd: **active + enabled**. Transports bound: UDP
  5060, TLS 5061. `chan_sip` noload'ed — PJSIP only.
- **Seats live**: endpoints 100 / 101 / 102 loaded with digest
  auth; seat secrets were **generated on the box** into
  `/etc/asterisk/pjsip.local.conf` (mode 600, asterisk-owned;
  values never printed, never synced, never committed). No
  phone has registered yet (endpoints show Unavailable — the
  truth until a handset registers).
- **Dialplan verified**: all six package contexts load via
  pbx_config with zero errors (from-linphone, studios-frontdoor,
  film-frontdoor, lum-takemessage, internal, lum-converse).
  Greeting converted to `/usr/share/asterisk/sounds/custom/
  lum-greeting.wav` (8 kHz mono).
- **Internal test call — PASSED**: originated Local 101
  (dialing Lum) → Studios door answered → greeting played →
  message step ran → worker stub wrote its
  TRANSCRIPTION-PENDING marker → goodbye → clean hangup; zero
  warnings/errors logged for the call. Test artifacts removed
  after verification; the message box starts empty. Honest
  limits: the synthetic Echo leg produces no audio frames, so
  the test recording was header-only and Record ended on its
  120 s cap rather than silence detection — real audio capture
  is unproven until a real phone registers; and no PSTN call
  is possible (no trunk).
- **Trunk: staged, honestly.** The Linphone registration object
  exists and retries against a `CANON-FILL-USERNAME` identity
  with no password — `pjsip show registrations` reads
  **Unregistered**. It cannot register until Geoffrey's
  trunk-account / Linphone-password step lands (remaining
  touches, in order: (1) trunk account + Linphone password —
  his; (2) seat-100 secret hand-off to his phone — his; then
  number alignment: Google Voice forward / eSIM port).
- **MariaDB login store: still staged, by design.** Rung 1's
  dialplan never touches it (message pointers belong to the
  real Rung 1 worker, which has not shipped). Not improvised
  around; the VM variant simply doesn't install it.
- **Findings for the main ladder** (proved by this run; rung 40
  has not been patched — flagged here for its next audit):
  (a) Debian/Ubuntu sound lookup root is `astdatadir/sounds`
  (`/usr/share/asterisk/sounds`), not `/var/lib/asterisk/
  sounds` — rung 40's greeting lands where Playback cannot
  find it. (b) A `noload` appended to stock `modules.conf`
  lands in its trailing `[global]` section and does nothing;
  it must be inserted inside `[modules]`. (c) The rsync'd
  `/opt/pds-voip` tree (root:root 2770) locks the asterisk
  daemon out of its own `messages/` dir — Record() fails
  until the home is group-traversable by the asterisk user.
  The VM variant handles all three.

## UPDATE — Jan 2, 2027 (eSIM alignment pass, Geoffrey's order)

- **PBX found down, reconverged.** This VM incarnation had
  stock Asterisk config and the service inactive. Re-ran
  `deploy/vm/deploy-vm.sh` (the documented convergence path):
  **Asterisk 20.6.0 active + enabled**, seats 100/101/102
  loaded with digest auth (fresh on-box secrets), all six
  contexts loaded, UDP 5060 / TLS 5061 bound. Trunk object
  present, Rejected against the CANON-FILL placeholder —
  staged as designed. VM service law honored: the service
  stays on.
- **eSIM alignment written**: `ESIM-ALIGNMENT-2027-01-02.md`
  is the alignment of record — call-in route of record is
  the Visible eSIM line (trial number now, ported
  734-339-2421 when the port lands) → the stack's DID path →
  Studios front door / Lum 101. Activation and port remain
  Geoffrey's in-app steps (tabled by him Jan 1); nothing was
  activated, submitted, or spent from this side.

## UPDATE — Jan 2, 2027 (cast layer, Final Boss / Final Form)

- **Whole cast seated on the workspace VM PBX.** Endpoints
  103 Urd / 104 Skuld / 105 Belldandy / 106 Yume / 107 Aka /
  108 Aoi are live alongside 100/101/102 + linphone (10 objects,
  `pjsip show endpoints` verified). Digest auth for all nine
  seats; cast seat secrets were generated on-box and appended
  into `/etc/asterisk/pjsip.local.conf` (mode 600) — existing
  100–102 secrets preserved, no values printed or committed.
- **Roleplay dialplan live.** `[cast-urd]`, `[cast-skuld]`,
  `[cast-belldandy]`, `[cast-yume]`, `[cast-aka]`, `[cast-aoi]`:
  Answer → Playback(her 8 kHz mono wav line) →
  Goto(lum-takemessage). Cast lines converted at deploy into
  `/usr/share/asterisk/sounds/custom/` (urd/skuld/belldandy/
  yume/oni-twins lines + goddesses-table, all 8000 Hz mono,
  ffprobe-verified). Aka/Aoi share the Oni twins line — the only
  twins recording on file. **Belldandy 105 is quarantined-desk:
  roleplay/message seat only, no live-AI runtime.**
- **910 bar table + 920 roll-call.** `[cast-bar-table]` runs
  ConfBridge (profiles in the new `asterisk/confbridge.conf`);
  `[cast-rollcall]` plays the goddesses' table line. All six
  pre-existing contexts still load clean beside the new ones.
- **Test call — PASSED.** Originated Local 103 (Urd) with an
  Echo leg: channel observed live in Playback(custom/urd-line),
  then in Record in lum-takemessage; the worker stub wrote its
  TRANSCRIPTION-PENDING marker; call hung up clean (0 channels),
  no warnings/errors tied to the call in the log (the only
  warnings in the window are the stock module-decline set at
  restart and the placeholder trunk's retries). Same honest
  limit as rung 1: the synthetic leg sends no audio, so the
  recording was header-only and Record ended on its 120 s cap.
  Test artifacts removed; message box empty again.
- **Deploy convergence.** `deploy/vm/deploy-vm.sh` now carries
  the cast (seats 100–108 secret generation/append,
  confbridge.conf install, all cast sound conversions), so a
  re-run — on this VM or on Oracle — converges WITH the cast.
  One defect found and fixed in the pass: the secret-preserve
  path used `cp -a`, which handed the temp file asterisk
  ownership and blocked the appends; it now streams via `cat`.
- **Oracle drop-in staged.** `CAST-DEPLOY.md` documents that
  the same deploy-vm.sh + ladder runs on Oracle unchanged
  (always-on iron) once the console gate falls.
- **Unchanged, honestly:** no PSTN; the Linphone trunk object
  still retries against the CANON-FILL placeholder and cannot
  register; HARD-BLOCK #1/#2 untouched; no Cloudflare changes.
  Asterisk 20.6.0 remains **active + enabled**.

## GATED — waiting on Geoffrey, by design

1. **Linphone password** — his secure-card step (Femme Fatale
   chat). Until it lands: no live SIP registration, and Geoffrey's
   `sip_uri` in the seed data honestly stays NULL.
2. **Oracle console paste** — the API-key paste that unblocks the
   Oracle lane (the bot's exit-42 wall). Until it falls: no VMs,
   so the Net Plan set and the VM-A/VM-B/VM-C identities stay
   staged. The Pi path is NOT gated — the answering build can
   start there on his word.
3. **Third FQDN unnamed** — which FQDN is VM-C's identity is his
   call; `60-vm-c-third.yaml` and the `third` lane row are shaped
   placeholders until he names it. (Film's FQDN attach is likewise
   his pending call — the design's open point.)
4. **Film greeting not recorded** — the Film door's context is
   deliberately unrouted from the public line until its own
   greeting exists. Named gap, not faked.
5. **Glass-clank foley** — no source exists in the workspace; the
   bar bed ships without it (from the pool build's named gaps).

## How this package reaches the three VMs (when the wall falls)

Per the backbone, unchanged by this package:

1. Oracle console paste lands → free-tier VMs launch from the
   cloned base (Ubuntu 26 LTS, strict free tier only).
2. First boot: `backbone/cloud-init.yaml`; toolchain:
   `backbone/bootstrap-ubuntu26.sh` (apt base + npm channel law).
3. `rsync` this workspace folder (`~/workspace/voip/`) to
   `/opt/pds-voip/` on each VM — sync, never hand-upload.
4. Per VM: copy `netplan/00-base.yaml` + `netplan/50-voice-lane.yaml`
   + that VM's ONE `60-` identity file to `/etc/netplan/`, fill the
   CANON-FILL values for that identity, `netplan try` (SSH-safe
   rollback), confirm, done. Declarative — no cron babysitting.
5. MariaDB: apply `login-system/schema.sql`, administer thereafter
   only through `login-system/admin.py`.
6. Asterisk: configs to `/etc/asterisk/`, greeting converted with
   ffmpeg, secrets written to `pjsip.local.conf` (mode 600) from
   the Secure Vault — never through this workspace.
7. The JSON + Base64 manifest pass (coordination layer) carries
   each box's seat/skin/state from then on.

Pi-first variant: steps 3–6 run against the Pi today; the whole
package later rsyncs Pi → VM, same as everything else he owns.

## Deployment staging — Dec 27, 2026 (CAST: "put it in place")

The manual path above is now a scripted ladder. **Nothing is
live**: no host has run it yet. What is staged is everything
terminal work can stage — the deploy itself is now one command
per host once the gates below fall.

### Staged in `deploy/` (all scripts `bash -n` verified, Dec 27)

- **The ladder** (`deploy/deploy.sh` + rungs 00–90): preflight
  (read-only) → rsync sync to `/opt/pds-voip` → apt packages
  (asterisk, mariadb-server, python3 + pymysql, netplan.io,
  iproute2, ffmpeg, rsync; installed then asserted via `dpkg -s`)
  → Net Plan ladder per lane (**validate-only by default**; apply
  is a separate deliberate act) → MariaDB store from
  `schema.sql` (app user + DSN from environment only, written to
  deploy-only `/etc/pds-voip/admin.env`, mode 600) → Asterisk
  configs + deploy-only `pjsip.local.conf` (mode 600, environment
  secrets only) + greeting mp3→8 kHz wav + Rung 1 worker stub →
  services enable/start → **readback rung** (read-only; prints
  services, tables, endpoints, and the Linphone registration
  state — staged never reports as live). Every rung idempotent;
  re-running the ladder is the convergence path. No cron
  babysitting anywhere.
- **Lane packs** (`deploy/lanes/{studios,film,third}/`): per-VM
  overlays on the existing 60- netplan identity files — lane.conf
  (identity values), lane.env.example (secret NAMES only, never
  values), README (fills + gates per lane). Studios: FQDN named,
  greeting on disk. Film: FQDN attach + greeting still
  CANON-FILL (his calls). Third: identity unnamed, all
  CANON-FILL on purpose.
- **Pi pack** (`deploy/pi/`): `deploy-pi.sh` runs the same ladder
  as the Studios seat with the netplan rung skipped (the Pi's
  network is the home LAN's business); `deploy/pi/README.md`
  states exactly what physical access it needs (below).
- **Honesty guards in the ladder**: active placeholder values
  (RFC 5737 documentation addresses, CANON-FILL-USERNAME) stop
  their rung unless `PDS_ALLOW_PLACEHOLDERS=1` is set on purpose;
  missing secrets stage incomplete (comment-only secrets file,
  unrouted Film door) and the readback shows it.

### The remaining gates — human-only, exactly these

**(a) Oracle console paste.** In the Oracle console: Profile →
API Keys → Add API Key → paste the public key from
`~/workspace/goals/oracle-vm-web-and-file-server/hidden_files/oci/oci_api_key_public.pem`,
then copy the **user OCID**, **tenancy OCID**, and **home
region** back into
`~/workspace/goals/oracle-vm-web-and-file-server/hidden_files/oci-config/config`.
The terminal cannot mint OCIDs. The moment the config is real,
the hourly launch bot proceeds on its own — no further terminal
work is needed to get VMs, and `deploy.sh --lane <…>` is then
the whole deploy on each VM.

**(b) Linphone password, via the secure card.** The account
password lands only through Geoffrey's secure-card step (Femme
Fatale chat). Until it lands: no live SIP registration on any
host, Geoffrey's `sip_uri` stays NULL in the store, and every
readback will say so. The ladder stages everything around it.

**(c) Pi SSH reachability (only if the Pi goes first).** The Pi
is powered and on the Canton LAN by design; what deployment
needs is (1) SSH enabled on the Pi (Imager setting or
`raspi-config` — a one-time on-the-box act), and (2) a route
from the operator to it: this VM currently has **no route to
the home LAN** (Tailscale is in the connector shelf, dormant,
not joined). Any one of: join this VM or the Pi to his tailnet;
run the deploy from a machine already on the Canton LAN; or
on-site hands for the one command in `deploy/pi/README.md`.
The Pi's SSH user/hostname are deploy-time facts, deliberately
not guessed here.

Carried gates, unchanged from the GATED list above: **third
FQDN unnamed** (his call — lane pack C is shaped and waiting)
and **Film greeting not recorded** (a cast-voice job; the Film
door stays unrouted until it exists).

## Eight-pass deploy audit — Dec 27, 2026

Geoffrey's order: "make sure that VOIP is all set up on all the
Oracle VMs and it's all done to Canon." The VMs still sit behind
the console-paste gate (bot exit 42) — this audit covers
everything on this side of the gate: the full deploy package
(`deploy/`, 23 files, confirmed by count) plus the source
packages it deploys (`netplan/`, `login-system/`, `asterisk/`,
`linphone-provisioning/`), read against `ANSWERING-LUM.md`.
Verdict per pass; six fixes were made in the package itself
(listed in Pass 3/4/8 and the fix list). Nothing was invented:
no canon values, FQDNs, or credentials were created.

**Pass 1 — Canon (doctrine conformance): PASS.** Numbered
ladder with later numbers winning (the TTL) throughout; no cron
anywhere in `deploy/` (grep-verified — declarative convergence
only, standing method step 4). MariaDB login store + Python
admin (`admin.py`, DSN from environment only, verifier-only —
it never accepts or prints a raw password), no phpMyAdmin.
Sentry order Google → GitHub → Meta → Apple is encoded in both
`schema.sql` (identities ENUM + sentry_rank) and `admin.py`
(SENTRY_RANK). Pointers + sigHex only in the schema (sig_hex
CHAR(96), vault_pointer, file pointers in call_messages; seeds
carry NULL verifiers/sigs — the truth, not fake hashes).
Apache Friends sits where canon puts it: production VMs
install mariadb-server properly via apt (rung 10); XAMPP is
the local/dev + Pi seat, not used here. Three-lane/three-VM
structure complete (see Pass 5). Net Plan balancing is present
in its static form (00-base data metric 100; 50-voice-lane
table 100, metric 50, policy routing pinning voice egress) —
the dynamic QoS hub layer is design-stage in
`ANSWERING-LUM.md`, not a deploy-rung item. Netplan→NPM
alignment honored by scope: rung 10 is apt-only at the OS
layer and says why; npm-first law stays with the tooling layer
above (backbone bootstrap). Second-eSIM doctrine is
carrier-side and correctly absent from the ladder.

**Pass 2 — Source truth (files match their claims): PASS.**
Every file the ladder references exists (preflight's list plus
lane packs). `deploy/` is exactly 23 files. The Studios
greeting on disk is what rung 40 and the dialplan expect:
`lum-answering-greeting-v1.mp3`, 203,108 bytes, MP3 24 kHz
mono, 11.36 s (ffprobe-verified). Schema seeds match canon
(Geoffrey 100 / Lum 101 / Nicole 102; Geoffrey's email is the
admin@ role address, personal email nowhere; his `sip_uri`
NULL; lanes film/third fqdn NULL).

**Pass 3 — Build/spec (the ladder actually runs): PASS after
fixes.** All 12 shell files `bash -n` clean (re-verified after
edits); all 5 netplan YAMLs + the Linphone YAML parse clean;
`admin.py` parses clean. Three defects found and fixed:
(a) rung 20's RFC 5737 value-guard also matched a COMMENT line
in `60-vm-a-studios.yaml` (the commented static sketch's
`via: 203.0.113.1`), so the Studios lane could never pass
rung 20 even after its real values were filled — the comment
sketch now uses DOC-RANGE tokens, and the guard now matches
only the active placeholder value in that file (verified);
(b) rung 40 died on the CANON-FILL-USERNAME guard when the
Linphone username wasn't in the environment — contradicting
the ladder's own honesty design (missing secrets stage
incomplete; the readback reports it) and making rung 90's
verdict block for that exact state unreachable — the guard is
now warn-only, with the readback as the reporter (see Pass 8);
(c) `deploy.sh` accepted a typo'd `--from`/`--only` rung and
silently ran zero rungs while reporting "ladder complete" —
rung selectors are now validated up front and die loudly.

**Pass 4 — Idempotence (safe re-run = convergence): PASS
after one fix.** Rung by rung: 00 read-only; 05 rsync
`-a --delete` (fixed: now skips cleanly when the ladder is run
from `/opt/pds-voip` itself, where source == destination);
10 apt install + `dpkg -s` assertion; 20 install-file
overwrite + `netplan generate` (apply stays a separate
deliberate act, `PDS_NETPLAN_APPLY=1`); 30 CREATE IF NOT
EXISTS + ALTER USER converge + schema IF NOT EXISTS / ON
DUPLICATE KEY; 40 one-time `.pre-pds` backups (only if absent),
secrets file and greeting rewritten each run (ffmpeg `-y`);
50 enable + restart-to-converge; 90 read-only. One more fix
landed here: rung 30 now percent-encodes the DB password into
the DSN in `admin.env` (read from the environment inside
python, never argv, never printed) — a vault password
containing `@ : / # %` would previously have silently
corrupted the DSN `admin.py` parses.

**Pass 5 — Exact asset/version (per-lane completeness):
PASS.** All three lane packs are complete and parallel
(lane.conf + lane.env.example + README each). Studios: FQDN
named (`piratedaddystudios.games`), greeting on disk, door
`studios-frontdoor`. Film: FQDN and greeting CANON-FILL by
design (see Pass 7), door shaped, unrouted. Third: every
identity value CANON-FILL by design — flagged, not invented;
the pack's job is to make Geoffrey's naming decision the only
missing step. Each VM gets exactly ONE 60- identity file
(.10/.11/.12) — rung 20 enforces the single-identity shape.
Pi pack: same ladder, Studios seat, netplan rung skipped,
reachability requirements stated honestly in its README.

**Pass 6 — Licence/donor: PASS (nothing to license).** The
package is entirely our own scripts and configs plus stock
Ubuntu/Debian packages (asterisk, mariadb-server) installed
from the distro at deploy; greeting audio is our own cast
asset. No donor code, no third-party assets in the tree.

**Pass 7 — Secrets discipline: PASS.** Grep of the deploy
tree + source packages for password/token/key-shaped values:
no raw secret anywhere. All three `lane.env.example` files
carry NAMES with empty values (length-verified). Secrets
arrive from the environment only and land only in deploy-only
mode-600 files on the target (`pjsip.local.conf`,
`/etc/pds-voip/admin.env`) that never enter this workspace or
git; `common.sh`'s `need_env` names missing variables without
ever printing values. `linphone-provisioning` carries
REPLACE_USERNAME and an explicit never-here password note.
Film greeting: confirmed still absent from the workspace and
honestly gated — lane.conf CANON-FILL, rung 40 warns instead
of converting, `[from-linphone]` routes only to the Studios
door, and the dialplan comment forbids pointing Film at the
Studios greeting. Not faked.

**Pass 8 — Crown-readiness (the day the wall falls): PASS
after one fix.** The remaining human gates are exactly four —
(a) Oracle console paste, (b) Linphone password, (c) Film
greeting, (d) Third FQDN — and the ladder needs nothing else:
when the VMs launch, `deploy.sh --lane <…>` per VM is the
whole job. Readback honesty verified: rung 90 prints
`pjsip show registrations` and a verdict block that names the
CANON-FILL-USERNAME state as not-registerable — staged never
reports as live. One readback defect fixed: its netplan
section flagged any file containing the string CANON-FILL
anywhere, including the comment guidance that legitimately
stays after values are filled — a fully filled deploy would
have read "STILL PLACEHOLDER" forever. It now checks values
only (comments stripped; active RFC 5737 addresses count as
placeholders) — verified both ways: a simulated filled 60-a
reads clean, the unfilled file still flags.

**Fixes made (6):** (1) `netplan/60-vm-a-studios.yaml` —
comment sketch IPs → DOC-RANGE tokens (rung-20 guard no
longer trips on comments). (2) `deploy/40-asterisk.sh` —
CANON-FILL-USERNAME guard demoted die → warn (staging
completes; readback reports). (3) `deploy/deploy.sh` —
`--from`/`--only` rung validation. (4) `deploy/05-sync.sh` —
skip when source == `/opt/pds-voip`. (5) `deploy/30-database.sh`
— DSN password percent-encoded. (6) `deploy/90-readback.sh` —
netplan placeholder check is value-only. All edited shell
files re-verified `bash -n` clean.

**Remaining gates (exactly these four):** Oracle console
paste · Linphone password · Film greeting · Third FQDN.
Everything terminal-side is staged, audited, and converged;
nothing is live and nothing in this audit claims otherwise.
