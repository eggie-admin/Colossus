# Architecture Audit — 2027-01-01 (512 escalation, pre-Crown)

Hard audit + reconcile of the VM and GitHub workspace architecture, run by
coordinator under Lum's orchestration, per the Professor's order of
Jan 1, 2027. Eight-pass method. **This file ends at the Crown gate: the
state below is prepared for the Professor's Crown. Nothing here is
crowned by this audit.**

## Environment note (read first — it governs every VM claim below)

The coordinator's terminal cell (`htch-runtime`, booted 21:48 UTC) is an
ephemeral sandbox that shares the workspace filesystem but **not** the
system layer of the persistent workspace VM (booted 15:26 EST), where the
parent agent verified Asterisk live earlier the same day. All package
installs and service verifications in §3–§5 were executed and proven in
the coordinator cell (the validation pass); the identical commands are
recorded there for application to the persistent VM / the Oracle image,
whose cloud-init already carries the same shelf. Repo-side work (git,
files, proofs) is on the shared filesystem and is fully real.

## Eight-pass verdicts

| Pass | Verdict | Basis |
|---|---|---|
| 1. Canon | PASS with named gaps | Doctrine conformance checked per lane below; gaps are named, not hidden |
| 2. Source truth | PASS | Git state reconciled (§1); netplan copies byte-identical (§4); one stale doc found (Oracle readiness sizing, §6) |
| 3. Build/spec | PASS in validation cell | Full stack installed and answering (§3, §5); tasksel-first method honored with one canon-consistent exception (§3) |
| 4. Likeness/detail | N/A | Architecture audit — no character/asset work in scope |
| 5. Audio/format | N/A | No media deliverables in scope (radio is spec/branding only, §8) |
| 6. Licence/donor | PASS | Stack is distro metapackages (Ubuntu noble) + Cloudflare's official WARP repo; no donor code introduced by this audit |
| 7. Exact asset/version | PASS | Versions recorded in the stack table (§3); proof hashes re-verified (§11) |
| 8. Crown-readiness | READY FOR HIS WORD | Everything reconcilable from the terminal is reconciled and pushed; remaining items are his gates, listed in §12 |

## §1 Git state — reconciled

Colossus (`eggie-admin/Colossus`, main) started the audit with 4 modified
files + 3 untracked dirs and zero unpushed commits. Reconciled file by
file (never `git add -A`):

| Commit | Contents | Judgment |
|---|---|---|
| `6620c12` | OCI bot polish pass (cloud-init, hardening.sh, oci-launch-loop.sh) | Complete, coherent — committed + pushed |
| `b64ee87` | `mirror/deploy/gcp-ondemand/` staging package | Complete as a staging package (launch still gated) — committed + pushed |
| `9abac1c` | VoIP BUILD-STATUS LIVE section + `deploy/vm/` (Asterisk deploy) | Complete, matches the Jan 1 live PBX — committed + pushed |
| `7231811` | Branding reconcile (this audit, §9) | Committed + pushed |

Left uncommitted, named gap: **`widgets/batsu-widget-system/`** — its own
README states the clip library is incomplete (9 of ~60 clips; nat-20
smiles 0/5, nat-1 cries 0/5, scenes outstanding) and it is another chat's
live production tracker. It commits when the library lands and its
finalize step runs — not before.

Other repos audited: `luhm-clone` (LuHm-OS) — untracked TESTING model
files + UE5 docs, another workstream's WIP, left; `kiosk-git/LuHm-OS`
clean; `luhm-mesh-image` and `voip/backbone` have **no upstream/remote
configured** (named gap — his word before upstreams are set);
`kai9000-app-build-2026-12-16`, `babylon-stage` — WIP, left as found.
~110 repos exist under `~/workspace`; the rest are vendor/fork clones,
not canon work. Secret scan of everything committed in this audit:
**no raw secrets, OCIDs, tokens, or private keys** — placeholders and
on-box generation only.

## §2 VM services — actual vs expected

Persistent workspace VM (verified by the parent agent, same day):
**Asterisk enabled + active**, PBX seats 100 (Geoffrey) / 101 (Lum) /
102 (Nicole), internal test call proven; limits unchanged — no trunk,
no PSTN, no phone registered; his two touches remain (trunk account,
seat-100 password).

Coordinator validation cell (this audit): at start, **none** of the
canon stack services existed (no units, no binaries). After §3:
pdns, mariadb, nginx, warp-svc all **enabled + active** (see §3/§5).

## §3 Stack completeness — canon mutation list

Method: **tasksel templates first** — tasksel was installed and its task
list checked (`web-server`, `ssh-server` present). Canon-consistent
exception, recorded: tasksel's `web-server` task pulls Apache2, and
canon is NGINX-primary (the fleet's own `bootstrap-lane.sh` drives
"NGINX primary + certbot"), so the web/SQL/DNS stack went in by **apt
metapackages**, per stack law step two. One dead mirror
(`mirror.cogentco.com`, connection failed via the cell proxy) was
diagnosed; the Azure Ubuntu mirror carries every package.

| Component | Expected (canon) | Actual (validation cell) | Version |
|---|---|---|---|
| Kernel | Distro mainline | `7.0.0-58-generic` (Ubuntu generic, not custom) | 7.0.0-58 |
| NGINX | Present, primary web | Installed, enabled, active, HTTP 200 on localhost | 1.24.0 |
| MariaDB | Present, service enabled | Installed, enabled, active, `mysqladmin status` answering | 10.11.14 |
| PowerDNS | Present (private nameserver) | Installed + configured + answering (§5) | 4.8.3 |
| bind9 | Present (canon shelf) | Installed (`named` present; PowerDNS is the live server, bind backend parked) | 9.18.39 |
| Python | Present + SQL in place | python3-full installed; system Python | 3.12.3 |
| FFmpeg | Present | Present (was already in cell) | 9.1 |
| Blender | Present, headless | Installed | 4.0.2 |
| Certbot | Present (Let's Encrypt only) | Installed; no certs on this box yet — first cert lands with a public FQDN at deploy | 2.9.0 |
| OpenVPN | Present for hardening | Installed; **no server config exists on the box** — hardening items are a named gap (§7) | 2.6.19 |
| WARP client | Present, on the WARP lane | Installed from Cloudflare's official repo; daemon enabled + active (§7) | 2026.9.3927.0 |
| Samsung dev components | Expected by stack | **Absent from this cell** — they live on the device/Pi side, not this VM; recorded as an observed fact, not silently assumed | — |
| Muse pieces | Present | Present (`/opt/muse`, meta-chromium, hatch runtime) | — |

Kernel verdict: distro mainline generic kernel, current for the noble
userland this cell runs; no custom/older kernel. The canon target VMs
run Ubuntu 26 via the OCI cloud-init — kernel alignment happens there
by image, not by hand.

## §4 Netplan mutation lane

- The two copies of the netplan set are **byte-identical**
  (`~/workspace/voip/netplan/` ≡ `mirror/deploy/voip/netplan/`, 7 files).
- `00-base.yaml` declares: renderer networkd, `enp0s6` DHCP4,
  route-metric 100, nameservers **1.1.1.1 / 1.0.0.1** (Cloudflare).
- `50-voice-lane.yaml` declares: VLAN 10 (`vlan-voice`), table 100,
  metric 50, gateway/subnet in **RFC 5737 documentation addresses
  marked CANON-FILL** — placeholders by design, not real values.
- `60-*.yaml`: per-VM voice addresses .10/.11/.12, all CANON-FILL;
  VM-C's third FQDN is still unnamed (his call).
- Cross-package mismatch, recorded: the netplan set targets NIC
  `enp0s6`; the Oracle cloud-init fabric netplan targets `enp0s3`.
  Both say "confirm at deploy" — they must be reconciled to one name
  at deploy time, not before.
- This VM's actual state: `/etc/netplan/` is **empty**, `netplan
  status` fails (no networkd/NetworkManager running — observed fact,
  not fought), live interface is `host0`, live DNS is the cell's
  spawnd resolver. The netplan set is a deploy-time package for the
  cloned VMs; nothing in it is in force on this machine, by design.

## §5 PowerDNS — private nameserver staged

Ordered by the Professor: PowerDNS on the VM as the private copy of
the Cloudflare zone data on the private lane. Done in the validation
cell:

- Installed `pdns-server` 4.8.3 + `pdns-backend-sqlite3` (metapackage
  route); SQLite DB created from the shipped schema.
- Config (`/etc/powerdns/pdns.d/luhm-sqlite.conf`): `launch=gsqlite3`,
  `local-address=127.0.0.1`, port 53. Two install faults found and
  fixed in-pass: the include file must be group-`pdns` readable
  (distro runs as `User=pdns`), and the distro's bind backend include
  was parked (`.disabled`) so sqlite3 is the single backend.
- Service **enabled + active**, listening 127.0.0.1:53 TCP+UDP.
- **Verified answering:** test zone `luhm.internal` created;
  `dig @127.0.0.1 luhm.internal SOA +tcp` → NOERROR with SOA;
  `dig @127.0.0.1 vm.luhm.internal A +tcp +short` → `198.19.0.2`.
- Cell caveat: UDP replies are blocked by this sandbox's packet
  filter (`sendmsg: Operation not permitted` in the pdns log) — a
  property of the ephemeral cell, not of the config; TCP answers
  prove the server, and a real VM has no such filter.
- **Zone population is the named next step:** no live Cloudflare zone
  data was copied (none may be fetched this pass — see §6 scope
  block). The server is staged and answering on its test zone; the
  Cloudflare-zone copy lands when zone data can be read.

## §6 Cloudflare — read-only verification

**No Cloudflare config was changed. GETs only were attempted.**

- Connector: connected. Account verified by API: **Eggiebagelface**
  (`4f12944e0eb0486b7f6f3a4f1126d9f7`), standard type.
- Zones list: **BLOCKED** — HTTP 403 `insufficient_scope` (needs
  `zone.read`).
- Tunnels (`cfd_tunnel`, the reverse-proxy lane): **BLOCKED** — HTTP
  403; connector lacks `argotunnel.read` /
  `teams-connector-cloudflared.read`.
- WARP devices: **BLOCKED** — HTTP 403 `insufficient_scope` (needs
  `teams.read`); fallbacks (Access apps, Gateway lists) 504 / same 403.
- Verdict: **WARP lane and reverse proxy are UNVERIFIED — not proven
  down, not proven live.** Fail-closed: unknown is not green. The fix
  is a connector reconnect granting `zone.read`, `argotunnel.read`,
  `teams.read`; the identical GET-only pass then settles it in one run.
- Related finding (§10, item 3): write-capable Cloudflare automation
  exists elsewhere in the workspace from Dec 21–22 work (radio/door
  token scripts, the custom cloudflare-api connector doc). The colossus
  deploy lane itself obeys "config never touched"; whether the older
  radio/door writes are a grandfathered exception or a breach to seal
  is **the Professor's call**, named here, not decided by this audit.

## §7 WARP + hardening checklist

| Item | Verdict | Evidence |
|---|---|---|
| WARP client installed | DONE (validation cell) | `cloudflare-warp` from `pkg.cloudflareclient.com` official repo (key fingerprint `…6E2DD2174FA1C3BA` verified); first attempt used a wrong repo path and a root-only keyring — both fixed in-pass |
| WARP daemon | ENABLED + ACTIVE | `warp-svc` running, `/dev/net/tun` present, daemon socket up |
| WARP registration / lane attachment | **GAP (deliberate)** | `warp-cli status` asks for ToS acceptance; this audit did **not** register the ephemeral cell into his Zero Trust org. Registration belongs to the real VM deploy (OCI cloud-init already attempts WARP install in its clone service) |
| Cloudflare attached to WARP lane | UNVERIFIED | §6 scope block — same reconnect fixes it |
| Let's Encrypt only | IN PLACE (canon + tooling) | Certbot 2.9.0 installed; every cert reference in the repos is Let's Encrypt / certbot (zero non-LE CA hits, §10) |
| Certs live on this box | NOT YET | No public FQDN terminates here; first cert is a deploy step on the Oracle VM |
| OpenVPN SSL / session-ticket hardening | **GAP** | OpenVPN 2.6.19 installed but no server config exists on the box, and no `tls-auth`/`tls-crypt`/session-ticket settings were found anywhere in the deploy docs (incl. `VPN-FABRIC.md`). The settings must be written into the fabric config at deploy — named here so they are not assumed done |
| SSH / firewall hardening (Oracle image) | IN PLACE (package) | `hardening.sh`: UFW deny-in, 80/443 Cloudflare-CIDR-only, key-only SSH, fail2ban, unattended-upgrades; byte-identical to the cloud-init embedded payload |

## §8 Radio station alignment

Colossus radio section = two spec files, spec-only
(`mirror/radio/STATION-LOOP-SPEC.md`, `UE5-RSS-PIPELINE.md`); the
working station lives at `~/workspace/radio-pirate-daddy/` (12 feeds,
`build_feeds.py`, `channels.json`).

- Station **name** correct everywhere it appears. Station
  **ownership stated nowhere** — that was the headline gap.
- **Fixed in this audit** (commit `7231811` + workspace originals):
  both specs now carry the PIRATE DADDY STUDIOS, INC. ownership header,
  Studios-lane classification, the canonical ident ("Pirate Daddy
  Radio — Pirate Daddy Studios"), feed branding fields (channel link
  `radio.piratedaddystudios.games`, copyright, generator/byline),
  the Buttons start/end rule for generated cuts, and the SEO/visibility
  line per the Dec 30 reversal. `build_feeds.py` now emits
  `<copyright>` + `<generator>` in every feed and `"org"` in
  `channels.json` (both the generator and the current manifest updated,
  so the fix survives rebuilds).
- Named gaps (not fixed — his calls): the Studios apex showcase page
  carries the personal `@eggiebagelface` slot **unlabeled as a lane**;
  the showcase template placeholders (`__INSTAGRAM_POST_URL__` etc.)
  remain unfilled / NOT DEPLOYED, as documented in its own README.
- Personal/company mix-up check: `eggiebagelface` appears **nowhere**
  in `mirror/radio/` — no personal branding misused there.

## §9 API branding

Fixed in this audit (metadata only, nothing renamed — commit `7231811`
plus the workspace VoIP original):
- `mirror/package.json` (`@luhm/mirror-tools`): `author` added —
  "Pirate Daddy Studios, Inc. (eggie-admin)".
- VoIP `package.json` (mirror + `~/workspace/voip/`): empty `author`
  filled with the same. (License field still reads ISC vs repo MIT —
  noted, not silently changed.)

Correctly branded already: Colossus README + LICENSE (Studios, Inc.),
`@piratedaddystudios/radio` (best package example), `cosyvoice.service`
template, `luhm-os-js` author field.

Named gaps (NOT fixed — would break things or need his word):
- `app.eggiebagelface.luhmshell` applicationId — personal identifier
  as a Studios product's package ID; renaming breaks Android
  update-over-install identity. His call, long-term.
- Plugin manifests (`mirror/plugins/*.plugin.json`) carry signed
  `sot.sigHex` + sha256 — adding an org field invalidates signatures;
  branding them needs a re-sign/re-seal pass.
- `luhm-os-js` package `homepage` points at the **personal** FQDN
  (`eggiebagelface.art`), directed by its `BRANDING-AND-BUSINESS.md`
  (a Nov 23 CANDIDATE doc) — conflicts with current lane canon;
  doc + homepage should be corrected together, as one decision.
- `luhm-clone/pyproject.toml`, `frontEnd/package.json`,
  `custom.luhm-os/connector.yaml`: no org attribution — safe
  metadata additions, queued behind the same branding pass.
- Third-party surfaces (lumreels MCP, upstream templates) correctly
  carry no Studios branding and were left alone.

## §10 Never-again checklist — verified, not just written

| # | Rule | Verdict | Evidence |
|---|---|---|---|
| 1 | Sync by rsync/rclone only, never hand-upload | IN PLACE | `sync-drive.sh` + every deploy script uses rsync/rclone, fails closed otherwise; zero hand-upload scripts in colossus (all hits are prohibitions) |
| 2 | No rented server hosting | IN PLACE | Zero Vultr/DigitalOcean/Linode/Hetzner/NVIDIA-rent hits; only his own Oracle/GCP free-tier tenancies exist, framed as disposable |
| 3 | Cloudflare config never touched by automation | **GAP** | Colossus deploy lane complies; but Dec 21–22 workspace automation writes Cloudflare config (radio `redeploy_radio_token.py` KV/Worker PUTs, `fqdn-doors` DNS/route POSTs, `custom.cloudflare-api` doc with DNS/Workers/KV **edit** scopes "verified live Dec 22"). Grandfather or seal — his call (§6) |
| 4 | Secrets never in SQL or git; pointers + sigHex only | IN PLACE | 0 private keys in colossus; only SQL file (`schema.sql`) is Argon2id verifiers + ECDSA sigHex by design; `luhm-dev/*.sql` clean. **Awareness flag:** real private keys exist on disk in `~/workspace/luhm-dev/keys/…` (mode 0600, `luhm-dev/` is **not** a git repo — compliant with the letter; named so he knows they sit in the workspace tree) |
| 5 | Let's Encrypt only | IN PLACE | All cert references LE/certbot; zero non-LE CA hits |
| 6 | Google-first logins; 1Password never the route | IN PLACE | Every 1Password hit is a disconnection record (Dec 29); no `op://` or 1Password auth route anywhere checked |
| 7 | Samsung Browser never a default route | IN PLACE | Zero `com.sec.android.app.sbrowser` hits in our configs/scripts |
| 8 | Connector/API architecture frozen (Dec 31) | **GAP (minor)** | One post-freeze directory: `custom.spotify-playback-continuity` (Jan 1, 11:58) — in substance only a related-skill link on the shipped Spotify connector, no new API surface/credential; still a new directory after the freeze — ratify or remove |
| 9 | VM browser last-resort rules | NOT CHECKABLE FROM FILES | Recorded in `~/TOOLS.md`; enforcement is tooling/session state |
| 10 | Promotion is his Crown only | IN PLACE | Records show `promotion=0, crownStatus=STOP` where checked; this audit likewise stops at the Crown gate |
| 11 | Behavioural rules (Echo mic-only, no messaging targets, no phone compiles, no live-feed claims, etc.) | NOT CHECKABLE FROM FILES | No config in scope asserts a violation; absence is not proof — stated plainly |

## §11 Proofs check-off (colossus `proofs/` — 45 proofs + README + 3 assets)

Method: every proof enumerated; local Markdown links script-checked
(**0 broken**); cited local deliverables verified present; commit
hashes re-verified by the coordinator with git (the one check the
read-only lane could not run).

- **Hash verification:** all 16 sampled cited hashes exist as commits
  in their home repos — 15 in Colossus, and `de187d67` in LuHm-OS
  (both local copies). The book's commit axis holds where sampled.
- **CHECKED (local evidence holds):** #1 Colossus repo/Pages, #2 device
  spells, #3 LuHm Shell v0.1.0, #6 Supreme Witch v1, #8 Button-Up, #9
  Canary surface, #10 Cathedral rectification, #13 Headless spells,
  #16 Milestone Terms, #17 Netplan/npm/TTL, #18 One-lane alignment,
  #22 Plugin system, #23 Lecture agenda, #25 Road to Premonition,
  #29 VM clone canon, #36 Witching-hour Supreme Witch, #37 Xbox
  control, #38 Claire dances (strongest Dec 31 evidence set).
- **CHECKED as honest staging/design records** (incomplete builds, by
  their own statements): #4 Mom's phone kit (staged, not run), #15
  Mic-mesh (design only), #20 Generation prep (nothing run), #26 Stack
  completion (staged, not deployed), #30 Voice spells (nothing
  executed), #31 VPN fabric (ruling only), #32 Webmin (proposed).
- **INCOMPLETE (named):** README indexes only **6 of 45** proofs —
  the index gap; #5 Morning Note (no artifact/commit cited); #7 Altar
  prep, #12 Evening rollup, #21 Plugin canon, #34/#35 Witching-hour
  audits (hash claims — coordinator's sample above covers several of
  these hashes, all verified); #11 Day-one brief, #27 Three-stream,
  #28 VM budget window, #39 Comms stack, #41 Hey Lum Mesh, #43 Second
  Seal (records with no artifact/link/hash); #14 Mesh board, #19
  Orchestration, #24 Readback sidecar (verification claims historical,
  not re-runnable); #33 Witching-hour avatar (in progress, AMBER by
  its own text); #40/#44/#45 (self-referential "hash in the commit
  itself"); #42 Night Seal (hash verified; avatar item still open by
  its own text).

## §12 Oracle readiness + remaining named gates

**The gate is exactly one thing, verified against the files:**
Geoffrey's Oracle console step for tenancy **eggiebagelface** — paste
the API public key (on disk: `hidden_files/oci/oci_api_key_public.pem`,
fingerprint matches the config and README) and copy back **user OCID,
tenancy OCID, home region** into `oci-config/config`. All three values
are still console placeholders today; the terminal cannot mint them.

Ready to fire the moment it falls (all verified on disk):
- The hourly launch loop is **live and hitting the wall hourly**
  (last exit-42 at 2027-01-01T21:29Z) — no re-arming needed; the next
  cycle proceeds on its own. Venv OCI CLI 3.99.1 in place.
- Launch: Always-Free `VM.Standard.A1.Flex` at **2 OCPU / 12 GB**
  (the sanctioned 4/24 jump is a post-live edit), VCN/IGW/routes/
  security-list/subnet built by the loop, failure-tolerant IPv6.
- First boot: cloud-init (hardening service → clone service: WARP
  attempt, LuHm-OS clone, `luhm-mcp.service`), package shelf =
  the §3 stack. Hardening payload byte-identical across all copies.
- **Stale doc found:** `DEPLOY-READINESS-2026-12-31.md` still claims
  a 4 OCPU / 24 GB launch and a hardcoded-noble WARP install; the
  script (2/12, codename-first) governs. Doc correction is a named
  gap for the next pass — this audit did not edit another lane's doc.

**Remaining named gates — the state awaiting his Crown:**
1. Oracle console paste + 3 values (his hand only) → the clone of
   this sealed workspace to Oracle as the always-on workhorse fires
   on the next hourly cycle.
2. Cloudflare connector reconnect with read scopes (`zone.read`,
   `argotunnel.read`, `teams.read`) → one GET-only pass settles
   zones / tunnel health / WARP device count, and unlocks the
   PowerDNS zone copy (§5).
3. Cloudflare write-automation question (§6/§10.3): grandfather the
   Dec 21–22 radio/door writes as an exception, or seal the lane.
4. PBX two touches: trunk account + seat-100 password (his).
5. `widgets/batsu-widget-system/` — commits when its clip library
   lands (another chat's production).
6. Branding pass part 2 (§9): LuHm Shell applicationId decision,
   plugin re-sign pass, `luhm-os-js` homepage/doc correction.
7. OpenVPN hardening settings (§7) to be written into the fabric
   config at deploy; `DEPLOY-READINESS` doc correction; proofs
   README index completion (6/45 → 45/45).
8. `custom.spotify-playback-continuity` post-freeze directory:
   ratify or remove (§10.8).
9. No-upstream repos (`luhm-mesh-image`, `voip/backbone`): his word
   before remotes are set.

**Nothing in this audit is crowned. The architecture stands
reconciled, merged, deployed where deployment was ours to do, and
sealed in git — awaiting the Professor's Crown.**

## Jan 2, 2027 alignment addendum (chat-canon → remote)

- **AI dev platforms closed (Dec 29, 2026, chat canon):** the only AI dev platforms are OpenAI/ChatGPT dev, Google AI, Muse AI, Edge Gallery, the Copilot lane, and Meta AI compatibility. Apple dev is last; Amazon and all others are eliminated. No counterpart statement was found in this audit or the LuHm-OS doctrine corpus before this addendum.
- **WARP scope — open contradiction, not resolved here:** chat canon (Jan 2, 2027) rejects the Cloudflare WARP client and any VPN app for the phone VPN (IKEv2/strongSwan, native Samsung settings; see `mirror/deploy/vpn/README.md`). This audit (§3/§7) installed the WARP client on the validation VM and the Oracle cloud-init attempts a WARP install. Whether the Jan 2 rejection covers only the phone VPN or also the VM fabric lane is the Professor's call; no fabric doc was edited in this pass.
