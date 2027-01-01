# GCP on-demand twin — lifecycle

**Design assumption (Professor, Dec 31 2026): the service is NOT always
running.** Oracle is the always-on service; this Google twin starts when
called, works, and stops. Everything about this package is shaped by that.

## The cycle

1. **Start when needed.** The twin is created once (README gates) and then
   simply *stopped*, not deleted. A work session starts it:
   `gcloud compute instances start eggie-gcp` (or the Start button in the
   Cloud Console app on the Professor's phone).
2. **First boot dresses it; every boot re-asserts.** The startup script is
   idempotent — package shelf, hardening, clone, Drive mount — guarded by
   done-markers, so a plain start lands on a ready box in minutes.
3. **Work.** SSH in as eggie-admin (key only). Bulk material comes from
   the Drive mount at `/srv/luhm/supply`, not the local disk.
4. **Sync out before stopping.** Anything produced locally that must
   survive goes back by rclone sync / rsync (doctrine: sync only, never
   hand-upload). Work written through the Drive mount is already in Drive.
5. **Stop when done.** `gcloud compute instances stop eggie-gcp`. A stopped
   free-tier instance costs nothing but its disk, and the free-tier disk
   allowance covers it (below). No delete/recreate churn — the dressed
   disk is the asset.

## Free tier first — honest sizing

GCP Always Free for Compute Engine is **one e2-micro instance** in a
US region (us-west1 / us-central1 / us-east1), with a **30 GB standard
persistent disk**. That is the staged default, and it is *much* smaller
than the Oracle box:

| | GCP twin (staged default) | Oracle (live target) |
|---|---|---|
| Shape | e2-micro | A1.Flex |
| CPU | 2 shared vCPU (burstable, ~0.25 baseline) | 2 OCPU (dedicated ARM) |
| RAM | **1 GB** | **12 GB** |
| Disk | 30 GB standard PD | 200 GB Always Free block volume |
| Cost shape | $0 inside Always Free, if billing behaves | $0 inside Always Free allowance |
| Duty | On demand, stopped between calls | Always on |

**What honestly fits in 1 GB of RAM:** nginx, bind9, a light MariaDB,
the LuHm MCP service, the VoIP rehearsal lane, the clone/mirror job —
one or two of those at a time, tuned small. **What does not fit:**
Blender batch renders, the full stack all standing at once, anything
GPU-shaped (CosyVoice render stays GPU-gated everywhere). The twin is a
rehearsal and overflow lane, not a second workhorse. If a job needs the
roomy box, it waits for Oracle or runs while Oracle is down only in its
light form.

**Stepping up is a choice, not a drift:** a bigger GCP shape (e.g.
e2-small / e2-medium) leaves Always Free and bills by the hour *while
running* — still cheap under the on-demand cycle, but it is paid lane and
needs the Professor's word before the shape changes. The staged default
never bills for compute.

**Billing honesty:** Always Free still requires a billing account
attached to the project (README gate 2). Free-tier limits keep the
e2-micro + 30 GB at $0, but the account existing is what makes an
accidental paid resource *possible* — the lifecycle rule (stop when
done, free shapes only) is the guardrail, and budget alerts are gate 2's
companion step.

## Storage under the on-demand cycle

Local disk is 30 GB and most of it is the dressed system. Bulk lives in
Drive, mounted at `/srv/luhm/supply` (see `rclone-gdrive-mount.service`).
A stopped twin keeps nothing precious locally by design: if the disk
were ever lost, re-creation is gates 3–4 again plus the Drive OAuth —
annoying, not fatal. That is the point of the doctrine.
