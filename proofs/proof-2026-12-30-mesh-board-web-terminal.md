# Proof — Mesh status board data + the watch terminal

*Wed Dec 30, 2026, ~22:27 EST. Geoffrey's order under final-form
authority, with his same-night correction on the terminal's purpose.
Two builds: (1) the true state of every background service and AI
platform, assembled as data a graphical board can render from;
(2) a browser terminal for the private lane — reframed by his
correction before it was built.*

## Build 1 — Mesh status board data

**Deliverable:** `~/workspace/mesh-status/mesh-status.json` +
`README.md` (data model + render contract). Assembled from live
sources only: `cron.list`, `process.list`, the bot-fleet roster, the
one-lane inventory, and connector catalog status — no content reads.

**Contents:** 17 platforms · 75 services · 57 alignment edges.

| Services by state | Count |
|---|---|
| LIVE | 33 |
| STAGED | 11 |
| PARKED | 27 |
| RED-GATED | 4 |

(Platforms: LIVE 11 · STAGED 2 · PARKED 1 · RED-GATED 3. Services by
kind: 9 cron, 1 VM-truth entry, 9 bots, 44 connectors, 3 wallets,
9 lane services.) The honesty law held throughout: staged is written
STAGED, never live; every RED-GATED note names its exact gate.

**Not-real things the sources claimed, called out in the data:**

- The fleet roster's older Oracle lines describe an hourly
  launch-loop cron "running now." That cron was **removed** in the
  Dec 30 scheduler scorched earth (the roster's own §3 correction
  says so); the bot is RED-GATED on the OCI credential placeholders,
  and zero VMs stand.
- This VM runs **no** agent-tracked background processes
  (`process.list` empty) and has **no user systemd bus**
  (`systemctl --user`: no medium found). The board's VM entry says so
  plainly: this VM's background machinery is the Muse scheduler,
  not local daemons.
- `custom.luhm-os` is broken in the catalog (doc missing) — recorded
  PARKED/broken, not smoothed over. Meta AI is not connected — the
  always-on four is running at three, and the data says that too.

## Build 2 — The watch terminal (`term.`)

**Purpose, per the Professor's correction (Dec 30, 2026):** he does
not want to use a terminal himself — he wants to SEE that Lum is
using it. **The terminal is how the Professor watches Lum work — not
a tool handed to him.** The surface is view-first by construction:

- `ttyd` on the node, loopback `127.0.0.1:7681` only, run
  `--readonly`, serving exactly one command:
  `tmux attach-session -r -t lum` — a read-only attach to Lum's
  working tmux session. Two independent read-only layers; no
  keystroke path exists through the vhost.
- Interactive capability stays Lum-side, on her own routes, and is
  never exposed through this surface.
- Gates identical to `genapi.`: source range (tailnet + home) +
  basic auth, `no-store` headers.
- **Session TTL:** 1 h viewer bound (default, his to overrule) —
  shorter than the TTL law's 8 h lane session-token ceiling. ttyd
  has no native idle timeout, so `ttyd-watch-ttl.timer` restarts the
  glass hourly; Lum's tmux session is separate and survives.

**Staged in `mirror/deploy/`:** `ttyd-watch.service.template`,
`ttyd-watch-ttl.service.template`, `ttyd-watch-ttl.timer.template`,
the `term.` vhost in `Caddyfile.template`, the watch-terminal
section of `ONE-LANE-RUNBOOK.md` (purpose, posture, bring-up, and
the five on-node validation steps), and the `term.` row in the
`ONE-LANE-INVENTORY.md` FQDN map.

**Static checks — what ran and what did not:** the Caddyfile
template was rendered with its own documented `sed` line and
structurally validated (vhosts complete, braces balanced, `term.`
present with its gates); the unit templates were structurally
checked (sections, placeholders, ExecStart shape); the mesh JSON
parses and every edge cross-reference resolves. **Not run, stated
plainly:** `caddy validate` and any live ttyd check — neither binary
exists in this sandbox. Both are written into the runbook as on-node
bring-up validation steps, not claimed here.

## RED gates (unchanged, untouched)

Oracle VM provisioning (his API-key console step) · Cloudflare DNS
records for `term.` (his hand, wherever DNS lives) · `gh auth
refresh -s workflow` · Linphone password · Telnyx upgrade/eSIM ·
Tailscale join approval · Meta AI connect. Nothing deployed; the
lane still waits on the same single key as everything else tonight.
