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

## Bring-up (per node)

1. `mirror/deploy/clone-workspace.sh` — clone/update the workspace.
2. `mirror/deploy/sync-drive.sh` — pull the Drive supply (after the node's
   one-time rclone sign-in, done by the Professor on the node).
3. `python3 mirror/service/stream_server.py --port 8787` — the custom
   stream is live on the node's LAN/tailnet address. The LuHm Shell (or a
   browser) points at it; the harness default stays hidden underneath,
   switched on only when needed (shell doctrine, 2026-12-30).

## Update path

Canon only: edit in the repo, push, `git pull` on the node. A sealed app or
stream is updated ONLY from canon, served from the remote repository
(rsync'd to Drive and the VMs) — widget-to-APK doctrine, 2026-12-30.
