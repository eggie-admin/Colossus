# Proof — Netplan / npm / TTL Close-Out (bot-fleet lane)

Date: Wed Dec 30, 2026, ~22:07 EST · Order: Geoffrey, final-form authority — close the netplan, npm, and TTL gaps in the bot-fleet lane ("sinister approach to time-to-live" = TTL discipline, resolved aloud in the main chat). Cron alignment was verified earlier tonight and is **not** redone here. Lane: Lum (orchestrator) + this crew. Context: [`proof-2026-12-30-one-lane-alignment.md`](proof-2026-12-30-one-lane-alignment.md), [`proof-2026-12-30-button-up.md`](proof-2026-12-30-button-up.md).

---

## 1. Netplan — **VERIFIED, no drift, no edits needed**

Every file read and YAML-parsed (all four parse clean):

| File | Verdict |
|---|---|
| `oracle-vm/netplan-99-luhm.yaml` (canon) | networkd · `enp0s6` · DHCP4 on, DHCP6 off · Cloudflare DNS (1.1.1.1 / 1.0.0.1) · `use-dns: false` |
| Netplan block embedded in `oracle-vm/cloud-init.yaml` | **Identical** to the canon file, field for field — the auto-install cannot drift from canon |
| `oracle-vm/99-vram-master.yaml` | Additive stub by design: adds only `10.77.0.10/24` (master) on the cluster subnet `10.77.0.0/24`; keepalived VIP `10.77.0.100` correctly *not* set here |
| `oracle-vm/99-vram-worker.yaml` | Same subnet, per-node `10.77.0.2x/24` (worker-1 = .21, increment per node) — agrees with the master stub and its own header |

Agreement checks:

- **Addressing approach is uniform everywhere:** DHCP from the provider (OCI assigns), Cloudflare DNS, no static WAN addressing assumed. The SERVER-BUILD-SPEC §3 template (a *proposed* LuHm-OS `host/server/` layout, never built) uses the same approach — DHCP4, networkd.
- **Interface naming:** the VRAM stubs' `eth0` is a self-declared placeholder; both stubs name the canon `enp0s6` in their own headers. Not drift — documented deploy-time substitution.
- **Mirror node layout** (`mirror/deploy/node-layout.md`) declares no addressing of its own — nodes inherit host DHCP and are reached by name/tailnet. Silent, not contradictory: netplan governs the Oracle workhorse and the VRAM cluster; the mirror package rides on top.
- **One-lane inventory** declares no node addressing (FQDN map only) — no conflict.

**Naming note (recorded, not "fixed"):** the build spec's proposed template is numbered `50-luhm.yaml` where the shipped OCI canon is `99-luhm.yaml`. Different boxes (local host spec vs Oracle workhorse), same doctrine; renaming either would create more confusion than it removes.

**Roster divergences found (flagged, roster untouched — it is the reference, not the edit target):**

1. `FLEET-ROSTER.md` §3 still describes the Oracle bot as driven by the **hourly `oracle-bot-launch-loop` cron, "running now."** That cron was removed in tonight's scheduler scorched earth (verified aligned set). The roster's Oracle row and its Dec 25 cron-audit table are stale on this one point and want a dated touch-up.
2. The roster's Oracle seat describes the far side as one Ubuntu 26 VM for "VoIP + AI + file/web server," while `oracle-vm/cloud-init.yaml` is the Nov 30 snapshot scoped **web + file server only**. The roster's own netplan audit covers the newer goal template (`cloud-init-ubuntu26.yaml`), which is the current canon — the workspace snapshot is the older artifact. No file edited; the divergence is named here so it is never mistaken for agreement.

## 2. TTL law — **WRITTEN and landed**

No TTL policy existed in `bot-fleet/` or the mirror package. One **did** exist in canon — so the lane law *extends* it instead of inventing a second one:

> **Source:** `luhm-dev/ECDSA-TIER-SYSTEM-2026-12-24.md` — "Swap + temp + cron TTL — TTL discipline: the same longest-sane-TTL thinking that sets the Cloudflare records, applied to temp lifetime," plus its WAN→LAN amendment (an ISP address is dynamic *because* the provider puts a TTL on its logins and IPs) and its worked example (record TTL **3600**). The SoT v2 notes carry the same pattern (`apiLocalCache.ttlSeconds`).

**Rule (fail-closed):** credential-bearing or private ⇒ shortest sane TTL; sealed, versioned, public-safe ⇒ longest sane TTL. All values are defaults the Professor can overrule; an overrule lands in the runbook, not a side file.

Landed in [`mirror/deploy/ONE-LANE-RUNBOOK.md`](../mirror/deploy/ONE-LANE-RUNBOOK.md) § "Time-to-live law," and mechanically in both proxy templates ([`Caddyfile.template`](../mirror/deploy/Caddyfile.template) header directives; the nginx alternative mirrors the same values):

| Surface | TTL default |
|---|---|
| Stream — sealed toy assets | `Cache-Control: public, max-age=86400` (24 h) |
| Stream — hub / dynamic responses | `no-cache` |
| Generation surfaces (`gen.`, `genapi.`) | `no-store` |
| Lane session tokens | 8 h max, no silent renewal |
| Dispatcher job / upload tokens | 1 h |
| Signed links to Drive-fed **private** assets | 15 min |
| Lane temp + job scratch | 24 h, emptied by schedule (ECDSA discipline verbatim) |
| Node API local cache | per-service at onboarding, ≤ 24 h unless public-static |
| DNS records | **His hand only — the lane never sets DNS.** Guidance: stable records 3600 (canon example); DDNS host 300 (dynamic ISP address) — pairs with the node's existing 15-min DDNS timer |

## 3. npm alignment — **MANIFEST SHIPPED, lockfile generated offline**

The widget toy canon runs a JS layer with NPM tooling, but the fleet had no manifest anywhere. Now it does:

- [`mirror/package.json`](../mirror/package.json) — `@luhm/mirror-tools` v0.2.0 (aligned to LuHm Shell "Toy Box" v0.2.0), `private: true`, **zero dependencies**. It declares structure and scripts that wrap the *existing* tools only: `stream` (runs `service/stream_server.py`), `stream:check` (byte-compiles it — **run and passing**), and a `minify:note` pointing at the node's existing terser-via-npx path from the oracle-vm cloud-init. Nothing speculative pinned; no new dependency declared.
- [`mirror/package-lock.json`](../mirror/package-lock.json) — generated with `npm install --package-lock-only --ignore-scripts --offline`: succeeded, "audited 1 package, 0 vulnerabilities," **nothing pulled from the network** (there is nothing to pull).
- Home chosen deliberately: the mirror package, not `bot-fleet/` — that is where the bots' JS servlet/widget layer actually lives (the stream server + the sealed toys it serves). `bot-fleet/` stays a roster-and-health-check tree with no JS of its own.
- [`mirror/README.md`](../mirror/README.md) updated: manifest + TTL rows added to the package table.

## RED gates (untouched, as ordered)

Oracle VM provisioning (his API-key paste) · Cloudflare config **including DNS** (the TTL table's DNS row is guidance for his hand, nothing set) · wallet/payment material (none involved) · no signups, no OAuth grants, no network installs.

## Verdict

Netplan: **finished** (verified, zero drift). TTL: **finished** (law written, cited to canon, mechanically landed in both proxy templates). npm: **finished** (manifest + offline lockfile in the mirror package). Nothing deployed — the lane still stands behind the same RED gates as the one-lane proof; this close-out changes files, not live systems.
