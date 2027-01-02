# Studio clone package — GitHub → Oracle VM, unattended

**Purpose:** the moment Geoffrey's console paste lands (HARD-BLOCK #1),
the whole workshop — LuHm-OS, Colossus, and the Crown Cathedral studio
build inside it — clones itself onto the Oracle VM and comes up as
always-on services, with no hands on it after one command. Prepared by
Skuld's seat, Jan 1 2027, under Geoffrey's words as stated:
**"unassisted AI Ubuntu 26"** (Ubuntu 26.04 ARM image; the launch loop
already selects the newest Canonical Ubuntu 26.04 aarch64 image, falling
back to the newest ARM image and logging the substitution).

## The one remaining dependency (named plainly)

**HARD-BLOCK #1 — the Oracle console paste.** The OCI config must hold
the real user OCID, tenancy OCID, and home region, and the API key
(fingerprint `78:26:38:f8:92:fa:09:d3:9d:38:b9:03:ed:8e:c6:c8`) must be
registered in the Oracle console. No OCID values exist anywhere in the
workspace or the GitHub record; a terminal cannot mint them. Until the
paste, `oci-launch-loop.sh` stops at its wall check (exit 42) by design.
Everything below is downstream of that one paste.

## The fire sequence (one command)

1. Geoffrey pastes the console values → the real config is written to
   the goal workspace (`~/workspace/goals/oracle-vm-web-and-file-server/hidden_files/oci-config/config`,
   from `config.template` here). Real values and the private key never
   enter this repo.
2. One command: run `oci-launch-loop.sh` (the runtime copy in the goal
   workspace `hidden_files/bot/`; this directory is the version of
   record — the two are kept byte-identical, cloud-init verified so
   Jan 1 2027). The loop verifies the token pull (`oci os ns get`),
   builds the network (VCN `eggie-vcn`, IPv6-enabled, IGW, route,
   security list, public subnet), and launches **VM.Standard.A1.Flex,
   2 OCPU / 12 GB** — strict Always Free; any payment prompt or
   non-free shape stops the run cold. The sanctioned 4/24 jump happens
   only after the service is live, by Geoffrey's Dec 31 sizing law.
3. First boot (cloud-init, `cloud-init-ubuntu26.yaml`) does the rest,
   unassisted:
   - `eggie-hardening.service` (oneshot, marker `/var/lib/eggie-hardening.done`):
     UFW deny-in with web ports open only to Cloudflare edge ranges,
     key-only SSH, fail2ban, unattended upgrades, and a GPG signing key
     born on the iron.
   - `eggie-clone.service` (oneshot, marker `/var/lib/eggie-clone.done`):
     WARP first (Cloudflare client, suite follows the OS codename,
     non-fatal if registration needs a hand), then HTTPS clones of
     **LuHm-OS** and **Colossus** into `/home/eggie-admin/` — Colossus
     carries this deploy package and the studio build
     (`mirror/deploy/studio/`: slim Lum actor + Crown Cathedral set +
     proofs). Then the LuHm MCP venv is built from the clone.
4. Verify over SSH as `eggie-admin`: both `.done` markers present,
   `systemctl status luhm-mcp`, and `mirror/deploy/check-clone.py`
   against the cloned Colossus.

## Service set that lands always-on (VM service law: systemd-enabled)

| Service | Source | Notes |
|---|---|---|
| `luhm-mcp.service` | cloud-init unit, from the LuHm-OS clone | `Restart=on-failure`, runs as eggie-admin, loopback profile; Cloudflare is the public face when that step is ordered |
| `eggie-hardening.service` | cloud-init unit | oneshot at first boot, marker-gated |
| `eggie-clone.service` | cloud-init unit | oneshot at first boot, marker-gated |
| nginx | cloud-init package shelf | web face; lane config from `mirror/deploy/nginx-lane.conf.template` when the serving step is ordered |
| mariadb-server | cloud-init package shelf | database heart |
| bind9 | cloud-init package shelf | holds port 53; PowerDNS is installed but **parked** (disabled at first boot) — the nameserver pick is Geoffrey's eye-call |
| fail2ban, unattended-upgrades | cloud-init | enabled at first boot |
| warp-svc | eggie-clone | WARP overlay (10.77.0.0/24 fabric rides it, never statically bound) |
| ffmpeg, blender | cloud-init package shelf | the media bench, on the iron (not daemons) |

The studio assets themselves are files in the Colossus clone, served by
the stage/nginx lane when the serving step is ordered; the gated Space
deploy of the stage remains governed by `mirror/deploy/studio/DEPLOY-BRIEF.md`.

## Readiness

Skuld's clone-readiness judgment lives at
`mirror/deploy/studio/CLONE-READINESS-JUDGMENT.md`. Summary: the studio
and this package are ready; the workspace gate as a whole is **NOT
READY** (source-of-truth divergence, doctrine absent from GitHub,
duplicate clone, stragglers, and the Crown ruling on uncrowned law), and
HARD-BLOCK #1 blocks the fire regardless. This package is written so
that neither fact requires new engineering later — only landings, one
ruling, and one paste.
