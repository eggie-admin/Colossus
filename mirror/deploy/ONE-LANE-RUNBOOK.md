# One-Lane Runbook — onboarding a service to the private lane

*Wed Dec 30, 2026. Companion to [`ONE-LANE-INVENTORY.md`](ONE-LANE-INVENTORY.md)
(the map) and [`Caddyfile.template`](Caddyfile.template) (the door).
Proof: [`proof-2026-12-30-one-lane-alignment.md`](../../proofs/proof-2026-12-30-one-lane-alignment.md).*

## What the lane is

One Oracle VM (the Professor's own free-tier iron — the standing
exception to no-rented-hosting) cloned from the GitHub workspace, fed
pull-only by the Drive supply folder, fronted by one reverse proxy
under one FQDN (`piratedaddystudios.games`, the verified FQDN in
canon). Everything private — character design, internal tooling, the
mirror stream, the generation lane — lives behind that proxy. Everything
public leaves through the class-C surfaces, sanitized.

The lane is a **client**, not a warehouse: it *calls* services with the
Professor's own keys. It does not mirror other platforms' data, does
not hold wallet material, and does not become a second copy of anything
that already has a home.

## Onboarding a class-A service (one at a time, on his word)

1. **Confirm the class.** Check the service against the inventory map.
   Class B stays put, class C stays public, class D stays parked — the
   runbook never overrides the map. If the service isn't in the map,
   class it first (API/OAuth surface? device-bound? publishing surface?
   parked by doctrine?) and add the row in the same commit as the
   onboarding.
2. **Key custody.** The Professor creates (or already holds) the API key
   / OAuth grant **in the provider's own console** — a new signup or a
   new OAuth grant is a RED gate and never part of a lane task. The key
   is placed in the VM's secret store (step 3) by hand or by the
   secure-card flow. A key is never typed into chat, a commit, a proof,
   or the SQL state file.
3. **Secret store on the VM.** One root-only directory:
   `/srv/luhm/secrets/` (mode 0700, owned by the lane service user).
   One file per service, named for the service (`github.token`,
   `openai.key`, …), mode 0600. Services read keys from these files or
   from environment injected by their systemd unit's
   `EnvironmentFile=`. Nothing else on the node reads this directory.
4. **Register the pointer, never the value.** In the SoT
   (`luhm_admin.py register-hex`, pointers + sigHex only): service
   name, key *location* (`vm:/srv/luhm/secrets/<service>`), scope
   granted, date onboarded. The SQL row proves the key exists and where
   it lives; it can never leak what it is.
5. **Egress through the façade.** Lane code calls the provider's API
   directly over HTTPS, outbound only. If the service needs a callback
   or webhook, it gets exactly one route added under
   `api.<lane-domain>` in the Caddyfile — path-scoped to that service,
   source-gated, and reviewed like a new door, because it is one.
   No inbound route exists by default; the façade ships dark.
6. **Verify, then log.** One read-only call through the lane (list,
   status, whoami — never a write) proves the key and the path. Record
   the verification in the next proof: service, scope, pointer, date.
7. **Failure handling.** A rejected key is a fact to report, not a
   puzzle to retry around. Stop, name it, and leave re-issue to the
   Professor's hand in the provider console.

## Egress rules (standing)

- Outbound HTTPS only, to the provider's documented API hosts.
- Rate and volume stay at human scale — what his own use would look
  like. A 429 from any provider is a hard stop for that provider in
  that task; the lane never routes around a rate limit through another
  endpoint, tool, or key.
- The proxy's access logs stay on the node. They are operational data,
  not content, and never sync to Drive or git.

## Time-to-live law (TTL)

*Added Dec 30, 2026 (netplan/npm/TTL close-out). One TTL doctrine for
the whole lane — not invented here: it extends the standing canon in
`luhm-dev/ECDSA-TIER-SYSTEM-2026-12-24.md` ("Swap + temp + cron TTL —
TTL discipline: the same longest-sane-TTL thinking that sets the
Cloudflare records, applied to temp lifetime") and its WAN→LAN
amendment (an ISP address is dynamic *because* the provider puts a TTL
on its logins and IPs). The lane's rule, fail-closed: **anything that
carries credentials or private state gets the shortest sane TTL;
anything sealed, versioned, and public-safe gets the longest sane TTL.**
Every value below is a default — the Professor can overrule any of
them, and an overrule lands here, not in a side file.*

| Surface | TTL (default) | Why |
|---|---|---|
| Stream — sealed toy assets (`widgets/*.html` + static files) | `Cache-Control: public, max-age=86400` (24 h) | Toys are sealed and versioned in git; a cached copy can never be a stale secret. Longest-sane per canon. Enforced in `Caddyfile.template` (`stream.` vhost). |
| Stream — hub page and any dynamic response | `no-cache` (revalidate every load) | The hub reflects live lane state; a cached hub is a wrong hub. |
| Generation surfaces (`gen.`, `genapi.`) | `no-store` | Private-lane only, forever. Nothing from the generation lane is ever cacheable. Enforced in `Caddyfile.template`. |
| Lane session tokens (any session a lane service issues — SwarmUI, dispatcher, future façade logins) | **8 h** maximum life, no silent renewal | Token-based authority is canon (ECDSA tier doc); a token with no clock on it is a standing credential. Basic-auth vhosts are stateless and issue no session — this row binds the first service that does. |
| Dispatcher job / upload tokens (`genapi.` uploads, job handles) | **1 h** | A job handle is a capability; it should die with the job's working window. |
| Signed / presigned links to Drive-fed **private** assets | **15 min** | Credential-bearing by construction — shortest sane TTL on the lane. (Public static assets need no signature and get none.) |
| Lane temp + job scratch on the node | **24 h**, emptied by schedule | Inherits the ECDSA swap+temp+cron TTL discipline verbatim: temp is a place with a clock on it, emptied by a timer, never left to sprawl. |
| API local cache on the node (the SoT `apiLocalCache` pattern, `ttlSeconds`) | Per-service, set at onboarding; **≤ 24 h** unless the service's data is public-static | Canon already treats cache TTL as a first-class field; the lane caps it rather than leaving it open. |
| **DNS records** | **His hand only — never set by the lane.** Guidance: stable proxied records at the canon example **3600** (ECDSA tier doc, record TTL 3600); the DDNS host record at **300**, because the ISP address behind it is dynamic by the WAN→LAN amendment. The node's DDNS timer already refreshes every 15 min (oracle-vm cloud-init), which pairs with the 300 s record TTL as the sane default. | Cloudflare configuration is never touched (standing law). This row is a note for the hand that does touch it, nothing more. |

## What stays off-lane, and why

| Thing | Why |
|---|---|
| Wallet material (Shop Pay / Link / PayPal cards, tokens, credentials) | **Absolute boundary.** Wallets live in provider secure pages; approvals are the Professor's hand. The lane routes calls, never payment data. |
| Health stores (Apple Health, Health Connect) | Data originates in device-synced stores on his hardware; there is nothing for a VM to drive. |
| Muse Mail | The harness's own mailbox, not a service of his to relocate. |
| Tailscale | It is the road into the lane, not cargo. The VM joins as a client; joining is his approval. |
| Class-C publishing surfaces | Public by definition. Private work exits through them only after sanitization (below). |
| Class-D services | Parked by his ruling (Ryze, 1Password, Plaid) or not connected (Meta AI) — the lane confirms them, never resurrects them. |
| Cloudflare configuration | **Never touched.** DNS records the lane needs are added by the Professor wherever DNS lives; the lane's configs assume they exist and fail safe when they don't. |

## The private / public split

- **Private lane (on-lane):** character design and anatomy work at the
  sealed ceiling, unpublished drafts, internal tooling, the mirror
  stream, generation working files. Bare-ceiling work is private-lane
  only, forever: local/private shelf, never public posts or public
  repos, proofs referencing it are text + hash only.
- **Public lanes (class C):** finished, sanitized releases — the studio
  painting after it's been prepared for the gallery. A piece crosses
  from private to public only as a finished release, through the normal
  draft → review → Crown → publish order. Nothing crosses by sync,
  accident, or convenience: the Drive supply lane is pull-only *into*
  the node, and no lane process publishes.

## Bring-up order (when the RED gates clear)

1. Oracle VM stands (his API-key paste — RED).
2. `bootstrap-vm.sh` clones the workspace and starts the stream.
3. Caddy installed; `Caddyfile.template` rendered with the lane domain,
   ranges, and a node-generated auth hash; DNS confirmed pointing at
   the VM (his hand); `caddy validate` passes on the node before the
   service starts.
4. Stream answers at `stream.<domain>` from a tailnet address.
5. Generation stack follows its own package
   ([`../generation/`](../generation/)) behind `gen.` / `genapi.`.
6. Class-A services onboard one at a time per the steps above.
7. The watch terminal (below) comes up last — after the work it
   watches exists.

## The watch terminal (`term.`)

**The terminal is how the Professor watches Lum work — not a tool
handed to him.** (His correction, Dec 30, 2026.) He does not want to
type in a terminal; he wants to *see* Lum's terminal — commands and
output, live — the way he watches the crew seats work. The default
and only posture he gets through this surface is **VIEW**.

- **Mechanism:** `ttyd` on the node (loopback `127.0.0.1:7681` only),
  run `--readonly`, serving exactly one command:
  `tmux attach-session -r -t lum` — a read-only attach to Lum's
  working tmux session. Two independent read-only layers (ttyd's flag
  and tmux's `-r`): the glass passes no keystrokes even if one layer
  is misconfigured.
- **Interactive capability stays Lum-side.** Lum's own terminal routes
  (her SSH/terminal access to the node) are how commands are typed.
  Nothing interactive is ever exposed through the `term.` vhost, and
  no "temporary writable mode" gets added to it — a writable need is
  served by Lum's side, not by widening the window.
- **Gates:** identical to `genapi.` — source range (tailnet + home)
  first, basic auth on top, `no-store` headers. ttyd itself holds no
  credential and binds loopback only.
- **Session TTL:** the TTL law caps lane session tokens at 8 h;
  terminal viewer sessions are shorter — **1 h default** (his to
  overrule). ttyd has no native idle-timeout flag, so the bound is
  enforced mechanically: `ttyd-watch-ttl.timer` restarts the
  `ttyd-watch` glass hourly, dropping every viewer connection. Lum's
  tmux session is a separate process and survives glass restarts —
  her work is never interrupted by the bound.
- **Templates:** `ttyd-watch.service.template`,
  `ttyd-watch-ttl.service.template`, `ttyd-watch-ttl.timer.template`
  in this folder; the `term.` vhost in `Caddyfile.template`.

Bring-up (on the node, after step 3 of the bring-up order):

1. Install ttyd on the node (distro package or the upstream release
   binary); confirm `ttyd --version`.
2. Lum starts her working session: `tmux new -s lum`. (If the glass
   ever reports the session missing, Lum simply isn't in a terminal
   session at that moment — the window shows nothing because there is
   nothing to watch yet.)
3. Render the three unit templates (system or user scope, matching
   the other lane units), install, `systemctl daemon-reload`,
   `systemctl enable --now ttyd-watch.service ttyd-watch-ttl.timer`.
4. Render the Caddyfile including the `term.` vhost; `caddy validate`
   before reload.

On-node validation (all five, in order):

1. `curl -s http://127.0.0.1:7681/` on the node returns the ttyd page;
   the same port is unreachable from any other interface.
2. From a tailnet address, `https://term.<domain>` prompts for basic
   auth and then shows Lum's live session.
3. **Read-only proof:** type and click in the browser — the session
   does not react; run `tmux list-clients` on the node and confirm
   the watch client is flagged read-only.
4. From a non-allowed source range, the vhost answers 403.
5. `systemctl list-timers ttyd-watch-ttl.timer` shows the hourly
   bound armed; force one glass restart
   (`systemctl start ttyd-watch-ttl.service`) and confirm viewers
   drop while `tmux ls` shows Lum's session untouched.
