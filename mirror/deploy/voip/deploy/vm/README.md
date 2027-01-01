# VM variant — the PBX live on the workspace VM

Stood up **Jan 1, 2027** on the Professor's Cast from his car:
rung 1 of the Pirate Daddy Studios phone system runs on the
workspace VM, not the Pi. (The Pi-first staging in `../pi/` is
superseded for this rung by his direct order; the package still
moves Pi ↔ VM by rsync whenever he calls it.)

## Run it

```sh
sudo deploy/vm/deploy-vm.sh
```

One command, idempotent. It installs Asterisk (apt, headless),
syncs this package to `/opt/pds-voip`, installs the rung-1
configs to `/etc/asterisk`, generates the seat SIP secrets **on
the box** into `/etc/asterisk/pjsip.local.conf` (mode 600,
asterisk-owned — never printed, never synced, never committed),
converts the Studios greeting to the 8 kHz wav the dialplan
expects, installs the Rung 1 worker stub, and enables + restarts
the `asterisk` systemd service. A replacement VM re-runs the
same script and converges to the same state (fresh seat secrets
— phones re-register with the new seat-100 hand-off).

## Scope — what this variant deliberately does NOT do

- **No trunk.** The Linphone password is Geoffrey's secure-card
  gate (HARD-BLOCK #2). `pjsip.local.conf` carries seat secrets
  only; the trunk sections keep the `CANON-FILL-USERNAME`
  placeholder and cannot register. Number alignment (Google
  Voice forward / eSIM port) waits on his trunk-account step.
- **No MariaDB.** Rung 1's dialplan never touches the login
  store — message pointers are the real Rung 1 worker's job, and
  that worker hasn't shipped (the stub leaves a
  `*.TRANSCRIPTION-PENDING.txt` marker beside each recording).
  The store stays staged, per `BUILD-STATUS.md`.
- **No netplan rung.** This VM's network belongs to the
  workspace, not the phone system.

## Remaining touches, in order

1. **Trunk account + Linphone password** (his hands — secure
   card / provider signup). Lands the `[linphone-auth]` password
   and username in `pjsip.local.conf` / `pjsip.conf`; only then
   can a real call arrive from the outside line.
2. **Seat-100 hand-off** (his hands): the seat-100 SIP secret
   lives only in `/etc/asterisk/pjsip.local.conf` on this box;
   it reaches his phone through the secure flow when he
   registers Linphone as extension 100.
3. Film greeting (cast-voice job) — the Film door stays unrouted
   until it exists. Named gap, not faked.
