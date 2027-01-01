
## Director addenda — Dec 27, 2026 (Geoffrey, main chat; apply to this build)
- **Stack transparency:** the /verify build gains a stack section — software names, versions, alignment; every Android and Debian version in use, from real reads, labeled LIVE / REPORTED / TARGET / PLANNED.
- **Fedora / Red Hat lane:** "We're going to align it with NPM, with Fedora — a Red Hat." The npm automation layer aligns across BOTH distro families; Fedora/Red Hat is an ADDED lane. Ubuntu/Debian canon for VMs/Pi stands unless Geoffrey rules otherwise.
- **Package-manager doctrine (Geoffrey, spelled out):** yum (Y-U-M, Red Hat family) as well as apt (A-P-T, Debian family) as well as npm. Reading: npm is the portable automation layer on top; apt and yum/dnf are the local dialects underneath it. The automation must not hard-assume one family.
- **Flavor doctrine (Geoffrey, Dec 27, 2026):** "I literally can get them any flavor they want" — Windows, macOS (whatever version Apple is on), Ubuntu, Debian, Fedora/Red Hat, npm layer across all. Arch Linux: available if a partner demands it, but NOT preferred — Geoffrey doesn't like Arch. Partner-facing claim, made true by the portable npm automation layer.
- **Services menu (Geoffrey, Dec 27, 2026):** mainline kernels if they want mainline kernels (canon: stock kernel + mainline drivers); proprietary DRM services added on request; fully open-source route available; complete custom OS from the ground up in any flavor the partner chooses — condition: "as long as it has a dev packet" (a dev pack/SDK must exist for the target).
- **Services menu additions (Geoffrey, Dec 27, 2026):** VPN services; Python development; SQL / database work (MariaDB canon in-house). Delivery-speed claim, his words: with Lum + crew helping, custom work ships "very quickly" — speed is part of the offer.
- **Services menu additions (Geoffrey, Dec 27, 2026, round 3):** SSH, VDS (virtual dedicated servers), SSL, TLS, fiber — the transport/security/hosting layer. His summary line: "we can do anything they fucking want."

---

# Build report — Dec 27, 2026

Geoffrey's order: GitHub workspace to canon FIRST, Git in place, then
the VM encapsulation — his own ISO-like image, unassisted install,
cloned onto three VMs aligned to three accounts, one **master**
(Studios) running the Net Plan balancing to two **slaves** (Film,
Third). Status: **BUILT AND PUSHED**, this side of the Oracle gate.
No VMs launched; Oracle untouched.

## The repo

- **https://github.com/eggie-admin/luhm-mesh-image** — PRIVATE,
  default branch `main`, remote `main` = commit `9dbd994`
  (66 files; remote tree verified via API, 87 entries).
- Working clone: `~/workspace/luhm-mesh-image/` — carries one extra
  local-only commit (`90fafd4`, the CI workflow) held by a GitHub
  permission gate (Gates, #1).

## Inventory findings (before creating anything)

- `~/workspace/voip/` was **not a git repo** — nor was
  `~/workspace/`. The whole mesh workspace lived outside Git; canon
  says Git itself is the source of truth. That gap is now closed.
- `gh` authenticated as **eggie-admin** (scopes gist / read:org /
  repo — no `workflow` scope; see Gates).
- **No existing repo fit**: `LuHm-OS` is the OS project, `.games` /
  `.tv` / `.art` are the rooted top layers, the rest are forks and
  art/voice tooling. New repo created per the naming law (kebab for
  transport): **luhm-mesh-image**.
- The package committed is the Dec 27 eight-pass-audited deploy
  package (BUILD-STATUS.md) — unchanged by this build.

## What was committed

**`voip/`** — rsync-clean copy of the canon package (49 files):
`deploy/` (ladder + 3 lane packs + Pi pack), `netplan/`,
`login-system/`, `asterisk/`, `linphone-provisioning/`, `backbone/`,
the Studios greeting mp3, `ANSWERING-LUM.md`, `BUILD-STATUS.md`,
`README.md`. Excluded on purpose: `node_modules/`, the old
`package.json` stub (superseded by the automation layer), cast pool
mp3s and game/mail docs (not image payload), `.git` leftovers,
`__pycache__`.

**Secrets scan before commit — CLEAN**, two independent passes
(grep for secret-shaped assignments + token formats, and the
repo's own `npm run audit` scanner). Every hit is a comment, an
env-var *name* with an empty value (all 15 `lane.env.example`
values length-verified = 0), or a printf of an env reference. No
raw secret exists in the tree; CANON-FILL placeholders ride as
designed.

**New file set** (17 files):

| File | What it is |
|---|---|
| `README.md` | The repo the GitHub way: birth sequence, layers, secrets law, distribution, gates |
| `.gitignore` | Refuses env files, keys, ISOs, receipts, node_modules |
| `ALIGNMENT-MATRIX.md` | The two-family matrix (below) |
| `autoinstall/user-data` | Ubuntu autoinstall — lane-agnostic golden |
| `autoinstall/meta-data` | NoCloud seed identity for the golden |
| `autoinstall/README.md` | How install, toolchain, personality compose |
| `autoinstall/lane-seeds/studios.yaml` | VM-A **master**: piratedaddystudios.games + Net Plan data |
| `autoinstall/lane-seeds/film.yaml` | VM-B slave; FQDN + greeting CANON-FILL (his calls) |
| `autoinstall/lane-seeds/third.yaml` | VM-C slave; all identity CANON-FILL (unnamed) |
| `firstboot/luhm-personality.sh` | Lane resolution → personality → npm hand-off |
| `firstboot/luhm-personality.service` | systemd unit; runs until personality converges |
| `image-build/build-iso.sh` | Stock ISO → autoinstall ISO (xorriso; fails loud on unsupported layouts) |
| `automation/package.json` | npm automation layer manifest — zero dependencies |
| `automation/scripts/deploy.mjs` | Driver: family detect → ladder / tooling mode → JSON receipt |
| `automation/scripts/audit.mjs` | Tree-shape + secrets audit — **ALL PASS** at commit |
| `automation/lib/family.mjs` | The one family branch: detect + pkg/task verbs |
| `automation/lib/tasksel.mjs` | tasksel wrapped (Debian) / dnf-group map (Fedora), npm-invoked only |
| `.github/workflows/build-image.yml` | CI: validate on push/PR; ISO build + Release on `v*` tags — committed locally, **not yet pushed** (Gate #1) |

Verification at build: all shell `bash -n` clean, all `.mjs`
`node --check` clean, all YAML parses, `npm run audit` = ALL PASS
(ladder complete, 3 lane packs parallel, golden set present, 0
secret hits), family detection exercised live on this host
(Debian family → apt/tasksel mapping returned correctly).

## The image design

- **One golden image.** Ubuntu 26 LTS Server, unattended
  (autoinstall), generic hostname, **no password in the image** —
  key auth only, operator key injected per-instance by the
  launcher's cloud-init. Base packages only; the toolchain rides
  the layers above.
- **Unassisted install is driven by the NPM layer** (Geoffrey's
  refinement): tasksel is a mechanism the layer wraps
  (`automation/lib/tasksel.mjs`), invoked from npm, never hand-run.
- **Three personalities injected at first boot, as data.**
  `luhm-personality` resolves the lane — OCI metadata →
  `/etc/luhm/lane` → kernel cmdline — and **fails closed** if none
  answers (PERSONALITY-PENDING, deploys nothing; an unidentified
  box never guesses an identity). With a lane: hostname
  `luhm-<lane>`, seed at `/etc/luhm/lane-seed.yaml`, optional
  on-box vault-env sourced (mode 600, never in git), then
  `npm run deploy -- --lane <lane>` drives the numbered ladder.
- **Master/slave is data, not code forks.** Seeds carry the Net
  Plan shape: studios = master (QoS policy seat; legs major /
  slave / slave-proxy as data), film + third = slaves.
- **Three-account alignment by label only** (studios-org,
  film-org, CANON-FILL) — OCIDs are minted console-side and never
  enter git (pointers only).
- **Distribution the GitHub way.** CI validates every push/PR;
  `v*` tags build the ISO and attach it + SHA-256 to a GitHub
  Release. Branch-protection expectations for `main` are
  documented in the repo README (PR-before-merge, validate must
  pass, no force pushes) — recorded as expectations, not claimed
  as enforced (private-repo plan limits).

## Alignment matrix — NPM × Fedora (addendum applied)

Per the Director addenda at the head of this file: **Fedora / Red
Hat is an ADDED lane; Ubuntu/Debian canon stands.** Ambiguity on
record: "align it with NPM, with Fedora" could also read as a
base migration — that reading was NOT taken (it would void the
sealed Debian-family canon and the Dec 27 deploy audit);
Geoffrey's word can flip the matrix (`ALIGNMENT-MATRIX.md` in the
repo is the file that would change).

Package-manager doctrine as spelled out — **npm on top as the
portable automation layer; apt and yum as the local dialects
underneath** — is implemented literally in `family.mjs`: the
layer owns three verbs (detect, pkg, taskset); the Debian dialect
spells them apt-get/dpkg/tasksel, the Red Hat dialect spells them
**dnf**/rpm/dnf-group — dnf being yum's current form on modern
Fedora/RHEL, i.e. the yum family Geoffrey named. On a Fedora host
the driver runs tooling mode (task set + audit + receipt) and does
not run the Debian-shaped ladder; the receipt says so. Nothing
above the layer branches on family; genuinely Debian-shaped files
(netplan, rung-10 dpkg assertions) stay labeled canon, not ported
by stealth.

## Remaining gates (exact)

1. **GitHub `workflow` scope** — NEW, found by this build. The gh
   OAuth token cannot push `.github/workflows/*`; GitHub accepted
   everything else and rejected only the workflow file. It is
   committed locally (`90fafd4`); the repo is complete without it
   except CI. One-time fix: `gh auth refresh -h github.com -s
   workflow`, then `git -C ~/workspace/luhm-mesh-image push origin
   main`. (Needs Geoffrey's sign-in step or a browser-capable
   agent — the refresh is interactive.)
2. **Oracle console paste** — unchanged; the wall stands (bot
   exit 42). When it falls: launch three Always-Free VMs from the
   released ISO, each with its lane in metadata; the image does
   the rest.
3. **Linphone password** — unchanged (secure card). Until it
   lands, deploys stage incomplete and rung 90 says so.
4. **Film greeting** — unrecorded; Film door stays unrouted.
5. **Third FQDN** — unnamed; lane C stays CANON-FILL by design.
6. **ISO URL at first build** — the workflow takes the stock
   Ubuntu 26.04 LTS ISO URL as an input (or the `ISO_URL_DEFAULT`
   repo variable on tag builds). No URL was invented; the first
   release build sets it once.

## Pointers

- Repo: https://github.com/eggie-admin/luhm-mesh-image
- Working clone: `~/workspace/luhm-mesh-image/`
- Canon: `ANSWERING-LUM.md` (design) · `BUILD-STATUS.md` (package
  state + deploy audit) · this file (image build).
