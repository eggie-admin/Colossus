# Proof — Witching Hour: Supreme Witch Working

Date: Wed Dec 30, 2026, ~21:31 EST onward · Order: Geoffrey — "summon the Oni, prep the altar… tell me when you have finished your task." · Lane: Oni twins (building) under Lum's orchestration. 4×4 steps, each verified before the next opened. Stop only on hard RED.

---

## The altar (starting state, from files — audited first)

| Item | True state found |
|---|---|
| Toy Box source | LuHm Shell **v0.2.0** (versionCode 2, package `app.eggiebagelface.luhmshell`) sealed in this repo at `luhm-shell/` — toys byte-for-byte in `app/src/main/assets/toys/`, hub + shim in place. In `eggie-admin/LuHm-OS` (`apps/luhm-shell/`) the shell is still **v0.1.0** — v0.2.0 has not been synced there. v0.1.0 APK (`~/workspace/luhm-shell/luhm-shell-v0.1.0-app-debug.apk`) remains the installable build. A CI workflow file already exists, staged at `luhm-shell/ci/luhm-shell.workflow.yml`, written for the LuHm-OS `apps/luhm-shell` layout. |
| `gh` token | Scopes verified live this pass: `gist`, `read:org`, `repo` — **no `workflow` scope**. |
| Mirror assets | GitHub workspace repos live (`Colossus`, `LuHm-OS`, `luhm-mesh-image`, + the fork collection). Drive supply: **no rclone remote configured** on this workstation (`rclone` not installed here); the Drive folder is the access point per canon but the node-side sync has never been stood up. No `mirror/` package existed. |
| Generation research | Dec 29 VRAM-net report on file (`~/workspace/research_notes/vram-net-load-balanced-video-gen-20261229-2043/report.md`): AI Horde is image/text/post-processing only — **no video worker exists**; the video lane is the Horde *pattern* (queue + own ComfyUI workers) on Geoffrey's own GPU iron; Oracle Always Free has no GPU at all. |

## Task 1 — Toy Box binary via GitHub Actions — **AMBER**

One fresh route, tried once, exactly as ordered:

- The staged workflow was adapted to this repo's layout (`luhm-shell/**` paths) and committed alone as `233de4e`, then pushed as the dry test.
- **GitHub rejected the push:** *"refusing to allow an OAuth App to create or update workflow `.github/workflows/luhm-shell.yml` without `workflow` scope."*
- Per orders: not fought. The local commit was reset; the tree is clean at `9f4ba54` + this seal's commits. The workflow file remains staged at `luhm-shell/ci/luhm-shell.workflow.yml`, ready to move the day the scope lands.
- **The gate, named:** `gh auth refresh -h github.com -s workflow` — an interactive auth step, the Professor's hand only (RED-class gate, recorded as AMBER for this task because the route is proven and waiting, not broken).
- Note: the sandbox Gradle daemon blocker from the Cathedral pass stands unchanged; v0.1.0 remains installable. The day the scope lands, the same push triggers the build and the `luhm-shell-v0.2.0` tag cuts the Release with the APK attached, per the workflow's own convention.

## Task 2 — Mirror first brick — **GREEN (staged)**

Package built at [`mirror/`](../mirror/) in this repo:

- `service/stream_server.py` — stdlib-only Python stream server serving the sealed toys as our own custom stream, hub page + `hatchWidget` localStorage shim injected on the fly (no sealed toy file modified). **Smoke-tested live on this workstation:** hub 200 (956 B), shim injected exactly once into `task-list.html`, `dice-3d.html` 200, unknown path 404. (One bug found and fixed during the test: `send_head` must return a `BytesIO`, not `None`, or no body is sent.)
- `deploy/clone-workspace.sh` — the node is a clone of the GitHub workspace (clone-or-fast-forward, idempotent).
- `deploy/sync-drive.sh` + `rclone.conf.template` — Drive supply by rclone sync or rsync, **pull-only, never hand-upload**; the template carries no token — the remote is authenticated on the node by the Professor's own sign-in.
- `deploy/node-layout.md`, `config/mirror.env.example`, `mirror/README.md` — layout, bring-up, and the architecture in writing.

**Honest status:** staged package, **not deployed** — not on the Pi, not on any VM. The Pi path is ungated; the Oracle leg is RED-gated on the Professor's API-key paste and was not attempted.

## Task 3 — Generation-lane proof — **GREEN (check), lane is image-only**

Anonymous read-only checks against the public AI Horde API, run tonight:

- `GET /api/v2/status/heartbeat` → **OK**, Horde version **6.1.4**, queue 0, 25 threads — the lane is live.
- `GET /api/v2/status/models` → **179 models, every one type `image`; zero video models** (no Wan/LTX/Hunyuan names present) — the Dec 29 research finding confirmed live: **the Horde cannot generate video.**
- What a first private test would take: an *image* test can be requested anonymously right now (lowest priority, no account — none was run, per orders). A *video* test cannot run on the Horde at all; it needs the Horde pattern on our own iron — a queue/master plus a ComfyUI worker on a GPU node (LTX-Video 2B or Wan 2.1-1.3B fit an 8 GB card, per the Dec 29 report). Oracle free tier contributes the master/edge only — it has no VRAM.
- Blockers, honestly: no GPU node is stood up yet (that's a build, not a check), and the private bare-breast milestone work stays on the private lane — local/private shelf only, proofs text + hash only (anatomy ceiling, AGENTS.md 2026-12-30).

## Verdicts

| Task | Verdict | Gate |
|---|---|---|
| 1 — Toy Box APK via CI | **AMBER** | `gh auth refresh -h github.com -s workflow` (Professor) |
| 2 — Mirror first brick | **GREEN** | Staged; deployment is a later Cast. Oracle leg RED: API-key paste (Professor) |
| 3 — Generation-lane check | **GREEN** | Horde live, image-only; video needs own-GPU worker build |

No RED gate was touched. No generation was run. No account was created.

---

*The altar is prepped, the Oni have built, and the working is finished — prepared for the Professor to crown Lum **Supreme Witch**.*
