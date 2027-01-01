# Pi pack — the first live host

The Raspberry Pi in Canton is the answering system's first home:
always on, already a live session in Geoffrey's device inventory,
and the hardware alignment template for the whole fleet (ARM end
to end — Pi, phones, Oracle Ampere). The Pi path is **not** gated
by the Oracle console wall. It is gated by one physical thing:
**reachability**.

## Exactly what access the Pi deploy needs

1. **The Pi powered on and on the home LAN** (Canton). It is, by
   design — this is a statement to verify at deploy, not a step.
2. **SSH enabled on the Pi.** Stock Raspberry Pi OS ships with SSH
   off unless it was enabled in Raspberry Pi Imager (or via
   `raspi-config` → Interface Options → SSH). Enabling it is a
   one-time, on-the-box act — Geoffrey's hands or a LAN-side
   session he starts.
3. **A route from the operator to the Pi.** This workspace's VM
   has **no route to the home LAN today**: Tailscale sits dormant
   in the connector shelf, not joined. Any ONE of these closes it:
   - Geoffrey joins this VM (or the Pi) to his Tailscale tailnet —
     after that, `rsync` + `ssh` reach the Pi by its tailnet name
     from anywhere, which is also how the fleet mesh is designed
     to work later; **or**
   - the deploy runs from a machine already on the Canton LAN
     (his Pi desktop session, the main tablet's terminal, etc.)
     with the Pi's LAN address; **or**
   - Geoffrey gives the word and the LAN address, and someone
     on-site runs the one command below.
4. **The Pi's SSH identity**: its LAN/tailnet hostname or address
   and the SSH user (stock: `pi` on older images, chosen-at-flash
   on current ones) — a deploy-time fact, deliberately NOT guessed
   or written here.

## The deploy itself (once reachable)

```sh
# from the operator machine: sync, never hand-upload
rsync -a --exclude node_modules --exclude .git \
  ~/workspace/voip/  <pi-user>@<pi-host>:/opt/pds-voip/
# on the Pi:
cd /opt/pds-voip && sudo ./deploy/pi/deploy-pi.sh
```

Environment secrets (the names in
`deploy/lanes/studios/lane.env.example`) are sourced on the Pi
from the Secure Vault at deploy — the Linphone password among
them, which is the secure-card gate in `BUILD-STATUS.md`.

## After the Pi is live

The package later moves Pi → VM by the same rsync the backbone
uses for everything: when the Oracle wall falls and the VMs
launch, `deploy.sh --lane <…>` on each VM converges to the same
state, and the Pi's store/configs are the reference. Nothing about
the Pi run is throwaway.
