# Mirror node layout

A mirror node is a VM (or the Pi) cloned from the GitHub workspace and fed
by the Drive supply folder. Nothing on the node is hand-built; everything
arrives by `git clone`/`git pull` or by sync.

```
/srv/luhm/
  src/
    Colossus/            git clone of eggie-admin/Colossus (this repo)
      widgets/           the sealed toys — the stream's content root
      luhm-shell/        the shell source (APK builds from here / CI)
      mirror/            this package
    LuHm-OS/             git clone of eggie-admin/LuHm-OS
  supply/                Drive supply shelf (rclone sync target, pull-only)
  run/
    stream_server.py     launched from src/Colossus/mirror/service/
```

## The pattern

- **VM-from-GitHub-workspace.** A node is never hand-built. It is a VM
  (or the Pi) cloned from the GitHub workspace — Git is the source of
  truth, the Git terminal is the control plane. If it isn't in the repo,
  it isn't on the node.
- **Drive is the file server.** One Drive supply folder is the single
  access point feeding the workspace. Supply moves by rclone/rsync
  **sync, pull-only — never hand-upload** (2026-12-15 canon). The node
  only ever pulls down; nothing is pushed back by hand.
- **Our stream, our side.** The node serves the sealed widget toys via
  `service/stream_server.py` as our own custom stream. The app
  experience points at it; the default harness stays hidden underneath,
  switched on only when needed (shell doctrine, 2026-12-30).

## Bring-up (per node) — one command

```sh
git clone https://github.com/eggie-admin/Colossus.git /tmp/colossus-seed
/tmp/colossus-seed/mirror/deploy/bootstrap-vm.sh
```

`bootstrap-vm.sh` is idempotent and does, in order:

1. Installs `git`/`python3` via apt if missing.
2. `clone-workspace.sh` — clone-or-fast-forward the workspace
   (Colossus + LuHm-OS) into `/srv/luhm/src`.
3. Creates the node's `mirror/config/mirror.env` from
   `mirror.env.example` if absent (paths/ports only — **no secrets in
   any file**; the rclone token is created on the node by the
   Professor's own sign-in).
4. `sync-drive.sh` — pulls the Drive supply into `/srv/luhm/supply`.
   If no supply lane is configured yet this is a **warning, not a
   failure** — the stream serves from the Git workspace alone.
5. Renders `mirror-stream.service` from
   `mirror-stream.service.template` (system unit when root/sudo is
   available, user unit otherwise), `daemon-reload`,
   `enable --now`.
6. Prints a status summary and verifies the hub page answers on
   `MIRROR_PORT` (default 8787).

### Pi variant

`deploy/pi-bootstrap.sh`, run on the Pi, is the same flow with three
deltas: base dir `~/luhm` (no sudo-owned tree on the SD card), a systemd
**user** unit (plus the one-time `sudo loginctl enable-linger <user>`
line the bootstrap prints), and pull-on-demand supply sync to spare SD
writes. Precondition: SSH enabled on the Pi (Imager setting or
`raspi-config`) — a one-time on-the-box act.

## Update path

Canon only: edit in the repo, push, re-run `bootstrap-vm.sh` on the node
(it fast-forwards and restarts the unit). A sealed app or stream is
updated ONLY from canon, served from the remote repository (rsync'd to
Drive and the VMs) — widget-to-APK doctrine, 2026-12-30.

## Rollback

The node is a clone, and clones are disposable:

```sh
systemctl disable --now mirror-stream.service     # or systemctl --user …
```

That is the whole rollback. Nothing on the node is the only copy of
anything — workspace state lives in Git, supply lives in Drive. A bad
node is stopped, deleted, and re-bootstrapped from
`bootstrap-vm.sh`; there is no in-place repair path to maintain.
