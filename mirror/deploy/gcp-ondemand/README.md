# GCP on-demand twin — staged, not launched

The Google-side fallback for the Oracle VM stack, staged in the GitHub
workspace on the Professor's order (Dec 31 2026): Oracle provisioning
keeps hitting the console wall, so the same work must be able to run on
Google **on demand** — the design assumption is that this service is
*not* always running.

**Nothing here has been launched.** No cloud resources were created, no
Google account was touched. This folder is staging: a package, a
lifecycle, and the gates.

## Split of duties

| | Oracle VM | Google on-demand twin (this package) |
|---|---|---|
| Role | The service — roomy, always on | The twin — runs when called |
| Shape | A1.Flex, 2 OCPU / 12 GB (testing lane; 4/24 sanctioned once live) | e2-micro, ~1 GB RAM, 30 GB disk (Always Free) |
| State | Standing service | Stopped between calls; start → work → sync → stop |
| Bulk storage | Local block volume + Drive supply lane | **Drive is the bulk store**, mounted via rclone over the small local disk |
| Front door | Cloudflare tunnel, WARP fabric | Same doctrine: WARP fabric, Cloudflare in front, SSH the only direct door |

Same shelf on both: nginx, MariaDB, bind9 (PowerDNS installed, parked —
the nameserver pick is the Professor's eye-call), ffmpeg, Blender,
python3, the LuHm-OS clone + MCP service, WARP, a GPG signing key born
on the iron. The twin rehearses and overflows; it does not replace the
Oracle box. Full sizing honesty in `LIFECYCLE.md`.

## Storage doctrine

The VMs mount Google Drive via rclone: Drive is the bulk store over the
small local disk. The Drive folder of record is **LuHm-Supply** — the
single access point the workspace syncs through (2026-12-15 doctrine) —
mounted at `/srv/luhm/supply` by `rclone-gdrive-mount.service`, config
seeded from `rclone.conf.template`. All movement is **rclone sync /
rsync only — never hand-upload**, and tokens live only on the node,
never in this repo.

## Files

- `startup-script.sh` — the GCP metadata startup-script twin of
  `../oci-bot/cloud-init-ubuntu26.yaml`. Paste as the instance's
  `startup-script` metadata (or upload as startup-script-url). Runs as
  root every boot; idempotent; first boot dresses the box.
- `rclone.conf.template` — the gdrive remote, token placeholder marked.
- `rclone-gdrive-mount.service` — the Drive bulk-store mount unit.
- `LIFECYCLE.md` — the on-demand cycle and the free-tier sizing truth.

## What access exists today (verified Dec 31 2026)

- **No `gcloud` CLI on the Lum VM** — not installed, no
  `~/.config/gcloud`, no SDK anywhere on the box.
- **No GCP project, service account, or key anywhere in the workspace.**
  A full search found no project ID and no credentials — only the OCI
  Python SDK's own internal "gcp" module names, which are Oracle's code,
  not access.
- **The Google Cloud Console app is on the Professor's phone** — that
  and the web console are the control surfaces until someone installs
  gcloud somewhere.
- **rclone is not installed on the Lum VM and has zero remotes** — the
  Drive OAuth has never been done on any node. (The fleet template in
  `../rclone.conf.template` has been waiting for the same gate.)

So: nothing about Google is live. Everything below is a gate, not a
formality.

## Activation gates — the owner's one-time steps

Plain steps, in order. Gates 1–2 are the Professor's, once, in the
Google Cloud Console (web or the phone app), signed in with the
Google-first login as always:

1. **Create the GCP project.** Console → project picker → New Project.
   Name it for the studio lane (e.g. `pirate-daddy-studios`). Record the
   project ID it assigns — that ID goes in the runbook, not from memory.
2. **Billing state.** Always Free still needs a billing account attached
   to the project — no billing account, no Compute Engine at all. Attach
   the existing Google billing account (the $300 trial credit, if the
   account is eligible, is fine but not required), and set a budget
   alert at a low number in the same sitting, so the on-demand lane can
   never surprise anyone.
3. **Enable the Compute Engine API** on the project (Console → APIs &
   Services → Enable). First use may take a few minutes to provision.
4. **Create the twin.** Compute Engine → Create instance:
   - Machine type **e2-micro**, region **us-central1** (or us-east1 /
     us-west1 — Always Free only counts in those three),
   - Boot disk: Ubuntu LTS, **30 GB standard persistent disk**,
   - Metadata: add key `startup-script` with the contents of
     `startup-script.sh` (with the eggie-admin SSH public key pasted
     into its placeholder first),
   - Create it, let first boot dress it, then **stop it** — the
     on-demand cycle (LIFECYCLE.md) runs from there.
5. **One-time Drive OAuth, on the node.** SSH in as eggie-admin and run
   `rclone config reconnect gdrive:` signed in as the Professor. This
   fills the token in `~/.config/rclone/rclone.conf` on the node only.
   The startup script enables the Drive mount automatically on the next
   boot once this check passes. **This step is the owner's** — OAuth is
   a sign-in; it cannot be staged or delegated.
6. *(Optional, later)* Install `gcloud` on whichever machine should be
   able to start/stop the twin from a terminal. Until then, start/stop
   is the Console app — which fits the design: the Professor calls, the
   twin runs.

**IPv6 note:** the Oracle spec calls IPv6 mandatory. On GCP that needs
a dual-stack subnet, chosen at VPC/subnet level during gate 4 — it
cannot be granted by the startup script. If it matters for a given job,
make the subnet dual-stack when creating the instance; otherwise the
twin runs v4 underlay with the WARP fabric over it, same as the rest of
the mesh reaches it.

## Hard lines held while staging

- No resources created; no account touched; no billing anything.
- No tokens, keys, or project IDs invented or stored here — the SSH key
  and the rclone token are placeholders with the owner steps named.
- Cloudflare config untouched (canon). The twin joins the WARP fabric;
  nothing is re-pointed.
