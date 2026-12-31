# Proof — Evening Rollup, Wed Dec 30, 2026

Consolidates tonight's post-Cathedral seals into one index: what landed, where it
lives, and what is still RED. All Colossus commits pushed under
`eggie-admin@users.noreply.github.com` and verified via `git ls-remote` at the
time each landed.

## Sealed in Colossus (commit hashes)

| Seal | Commit | Contents |
|------|--------|----------|
| Cathedral rectification + orchestration alignment | `9f4ba54` | Canon reconciliation (3 fixes + addendum), LuHm Shell v0.2.0 Toy Box source + APK design announcement, orchestration alignment proof (`proof-2026-12-30-orchestration-alignment.md`: 3 PASS · 2 AMBER · 0 FAIL — seats, connectors, GitHub lane live-checked), cathedral proof. |
| Witching hour — mirror first brick | `78ee4fa` (+ cleanup `38023a4`) | Mirror stream server smoke-tested live; Toy Box CI blocked on `workflow` scope (see RED list). |
| Generation-lane prep | `6fac279` | Own-worker Horde runbook, self-host ComfyUI + SwarmUI skeleton, model manifest with licence traps flagged, dry-run-only PoC script (syntax-checked, unrun — zero generation performed). Proof: `proof-2026-12-30-own-lane-generation-prep.md`. |
| Button-up program | `9eda402` | Mirror VM deploy package (bootstrap + systemd + Pi variant), SoT seal (6 entries via `luhm_admin.py`, audit PASS before/after), crew-tuning deltas. Proof: `proof-2026-12-30-button-up.md`. |
| One-lane alignment | `e06a962` | Full service inventory + lane map (A21 / B9 / C11 / D6), Caddy + nginx reverse-proxy templates for the private FQDN lane, one-lane runbook. Proof: `proof-2026-12-30-one-lane-alignment.md`. |
| Netplan / npm / TTL close-out | `4f52a60` | Netplan verified zero-drift (canon ≡ cloud-init, VRAM stubs agree), TTL law landed in the runbook + both proxy templates (cited to the ECDSA tier-doc discipline), npm manifest + offline lockfile in the mirror package. Proof: `proof-2026-12-30-netplan-npm-ttl.md`. |
| VM clone-canon | `2b9d1f0` | HAProxy + keepalived balancer staged (VIP 10.77.0.100), JSON + Base64 manifest-pass module with 6/6 self-test, clone = canon manifest + checker passing 65/65. Proof: `proof-2026-12-30-vm-clone-canon.md`. |

## Sealed in the workspace (no repo — files written, not committed)

- **3D / widget / avatar hunt** — report at
  `~/workspace/research_notes/github-3d-widget-avatar-hunt-2026-12-30/report.md`.
  8 forks verified `isFork=true` under eggie-admin (Epic BlenderTools,
  Blender-For-UnrealEngine-Addons, cats-blender-plugin, mpfb2, VRM4U,
  VRM-Addon-for-Blender, BodySlide-and-Outfit-Studio, pixi-live2d-display).
  Honest gaps recorded: production texture-baking is paid Blender Market, not
  GitHub; no open UE5-native BodySlide; licence reads owed on MPFB2 and VRM4U.
- **Oracle terminal-route findings** —
  `~/workspace/goals/oracle-vm-web-and-file-server/hidden_files/TERMINAL-ROUTE-FINDINGS-2026-12-30.md`.
  OCI CLI + locally generated API keypair exist; the config still carries
  placeholder OCIDs and the login fails local validation before any request
  leaves the machine. Zero VMs exist. The remaining step is the console key
  registration (RED list).
- **Fleet roster touch-up** — `~/workspace/bot-fleet/FLEET-ROSTER.md` (bot-fleet
  is not a git repo). Dated 2026-12-30 corrections: §3 Oracle entry and the
  Dec 25 cron-audit row for `oracle-bot-launch-loop` now marked **SUPERSEDED** —
  that cron was removed in tonight's scheduler scorched earth; the launch-loop
  script and the BLOCKED-CREDENTIAL unblock are unchanged, and history was
  annotated, not rewritten.
- **custom.luhm-os connector repaired** —
  `~/workspace/custom-connectors/custom.luhm-os/connector.yaml` was missing
  (CONNECTOR.md and `bin/client.py` were present); the catalog's "No such file
  or directory" was the absent descriptor. Restored in the sibling format
  (`id: custom.luhm-os`, `require_auth: false` — the harness is unauthenticated
  by design, per its CONNECTOR.md) and verified: `muse.connector_search` now
  resolves the doc under both "luhm-os" and "LuHm OS MCP harness".
  custom-connectors is not a git repo; the file is written, not committed.

## Doctrine sealed in chat tonight (canon files)

- **Masking + body-variation doctrine** (AGENTS.md): outside rooms get the
  clinical/artistic framing; the work does not change. Body variation is a
  standing rule — full human range at the realistic pole, deliberate anime
  extremes at the other; genitalia stays LoversLab territory, off-limits.
- **Org hierarchy + posting/register routing** (MEMORY.md): Pirate Daddy
  Studios, Inc. is the parent corporation; Pirate Daddy Film is the
  film/media-only arm; eggiebagelface.art is Geoffrey's personal
  human-centered documentation. Posting classifies by lane (human-centered →
  .art lane; copyright/money → Studios; art/music video → Film), and the lane
  resolves from register — "I have madness" in film context = a Film project;
  company register = Studios branded; personal register = .art.

## Standing RED list (human-only gates, untouched)

- **Oracle key registration** — his 3 steps: sign in at cloud.oracle.com as
  eggiebagelface (Google) → Profile → API Keys → paste the staged public key →
  return user OCID / tenancy OCID / home region. Gates VM provisioning and
  everything downstream of a live node.
- **`gh auth refresh -s workflow`** — gates the Toy Box CI build.
- **Linphone password** — secure-card step; gates VoIP go-live.
- **Telnyx upgrade/payment + eSIM install** — his QR/thumb; gates the hotspot
  lane.
- **Tailscale join approval** — gates the Pi staging route.
- **Meta AI connect** — confirmed still `not_connected`; the always-on four is
  running at three.

Nothing on the RED list was attempted tonight. Everything else above is built,
staged, verified, and sealed.
