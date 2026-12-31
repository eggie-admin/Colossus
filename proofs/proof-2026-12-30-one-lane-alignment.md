# Proof — One-Lane Alignment Program

Date: Wed Dec 30, 2026, ~22:00 EST · Order: Geoffrey, final-form authority — go through every service the app provides (every connector, every wallet, everything), align it to ONE private lane (Oracle VM behind our reverse proxy under our FQDN), set it up; stop only on hard RED. Lane: Lum (orchestrator) + this crew. Context: mirror package + button-up proof (`proof-2026-12-30-button-up.md`).

---

## What was ordered, in his words

One lane, private: the character design and the internal work are not meant for public; the public output is tamer — the way an anatomy study is painted in the studio and the final product is sanitized for the public. Three 1:1:1 lanes exist; this program builds the private one and classes everything against it.

## Deliverable 1 — Full service inventory + lane map — **DONE**

[`mirror/deploy/ONE-LANE-INVENTORY.md`](../mirror/deploy/ONE-LANE-INVENTORY.md) — 47 rows covering every connector in his working set, all three wallets, and both custom connectors, each with status (connected / available / parked / dead) and a lane class:

| Class | Count | Meaning |
|---|---|---|
| **A** — lane-drivable via API/OAuth egress | 21 | GitHub, the Google family, Spotify, Cloudflare\*, OpenAI, Zoom, Canva, vidIQ, Places, FlightAware, Ticketmaster, Duffel, Expedia, DoorDash, Instacart, Walmart, Uber pair, Stripe (merchant) |
| **B** — stays where it is | 9 | Muse Mail (harness's own), Apple Health + Health Connect (device-synced), Apple Music (iPhone), Tailscale (the transport itself), **the three wallets** |
| **C** — public-lane only | 11 | Facebook, Instagram + IG Messages, Threads + Threads Messages, Messenger, Meta Ads, Meta Catalog, Meta Interests, UCP, Shopify |
| **D** — parked / dead / dormant | 6 | Plaid (doctrine), Ryze (parked — confirmed, not resurrected), 1Password (disconnected Dec 29 — confirmed dead route), Meta AI (not connected — the dark seat), `custom.luhm-os` (broken, see below) |

\* Cloudflare classes A for API/docs/status only. **Its config is never touched — his law, restated in the map and the runbook.**

**Wallet boundary, stated in the map verbatim:** the lane routes calls, NEVER card data or credentials. Shop Pay, Stripe Link, and PayPal stay in their providers' secure pages; approvals stay on the Professor's hand; no payment token is ever held, proxied, or logged by the lane.

**The rest of the catalog:** the app catalog holds 368 connector entries; beyond the 47 rows, ~321 are unconnected stock carrying none of his accounts — classed D (dormant) as a block. Any future onboarding goes through the runbook, one service at a time, on his word.

**FQDN map (1:1:1):** the private lane's domain is the one verified FQDN in canon, `piratedaddystudios.games`, with four subdomains routed (table in the inventory): `stream.` (mirror stream), `gen.` (SwarmUI), `genapi.` (ComfyUI API), `api.` (egress façade, ships dark). The other two 1:1:1 domain slots are **unnamed in every record** — left as placeholders in the templates; no domain was invented.

## Deliverable 2 — Reverse-proxy layer — **STAGED**

- [`mirror/deploy/Caddyfile.template`](../mirror/deploy/Caddyfile.template) — primary. Caddy automatic HTTPS with Let's Encrypt (canon: Let's Encrypt only), admin endpoint off, no catch-all vhost. Every site is source-gated (tailnet CGNAT range + his home range, placeholders); the generation sites add basic auth (hash generated on the node, never committed). `genapi.` carries a 600 s response-header timeout for long generation jobs.
- [`mirror/deploy/nginx-lane.conf.template`](../mirror/deploy/nginx-lane.conf.template) — alternative, for anything Caddy can't express. States its own deltas honestly: TLS via hand-run certbot, htpasswd on the node, websocket headers for SwarmUI, 444-drop default servers.
- **Validation, stated honestly:** neither `caddy` nor `nginx` exists as a binary in this sandbox, so `caddy validate` / `nginx -t` could not run here. Both templates passed a static check (balanced blocks, all four vhosts present in both, placeholder inventory complete: domain, both ranges, auth user/hash). First real validation is a bring-up step in the runbook (`caddy validate` on the node before the service starts).

## Deliverable 3 — One-lane runbook — **DONE**

[`mirror/deploy/ONE-LANE-RUNBOOK.md`](../mirror/deploy/ONE-LANE-RUNBOOK.md) — onboarding in seven steps (class check → provider-console key custody → VM secret store `/srv/luhm/secrets/`, 0700/0600, one file per service → SoT pointer registration, **pointers + sigHex only, never values** → egress through the façade, inbound routes default-deny → read-only verification → failure = stop and report, never retry around). Egress rules: outbound HTTPS only, human-scale rate/volume, a provider 429 is a hard stop. The off-lane table names wallets, health stores, Muse Mail, Tailscale, class C, class D, and Cloudflare config, each with its why. The private/public split rule is written as doctrine: private design work on-lane; public releases cross only as finished, sanitized pieces through draft → review → Crown → publish; the Drive supply lane is pull-only into the node and no lane process publishes.

## Surprises

1. **`custom.luhm-os` is broken in the catalog itself** — connector search returned `No such file or directory` for its doc. A custom connector named for the OS, dead on the shelf. Classed D and flagged; repair is a separate ruling, not lane work.
2. **Only one of the three 1:1:1 FQDNs is actually named anywhere.** `piratedaddystudios.games` is verified (his FQDN email domain); the Film and personal lane domains exist as doctrine but not as names. The proxy templates carry them as slots rather than guesses.
3. **Meta AI is still the one dark seat** (confirmed not-connected in the button-up pass an hour earlier) — the always-on four runs at three until he connects it.

## RED list — not crossed, named

1. **Oracle VM provisioning** — his API-key paste; zero verified VMs stand. The lane's configs are written for the day the VM exists; nothing was provisioned.
2. **Cloudflare config** — never touched, including DNS: the subdomain records the proxy needs are added by the Professor wherever DNS lives. The templates fail safe (gate closed / issuance fails) until they exist.
3. **Wallet / payment credential movement** — none occurred, none is designed. See the boundary above.
4. **New account signups / OAuth grants** — none attempted. Onboarding steps that need a fresh key or grant stop at the provider console, in his hand.
5. Carried, unchanged: Linphone password · Telnyx upgrade/eSIM · `gh auth refresh -s workflow` · Tailscale join approval · D-U-N-S chain · share issuance (David) · PR #627 ruling · Claire yes · design book Crown · Google AI Pro credits/key · Authenticator setup · phone default-app taps · FordPass VIN photo.

---

*One-lane alignment: inventory DONE (47 rows, A21 / B9 / C11 / D6 + ~321 dormant catalog stock), proxy layer STAGED (Caddy primary + nginx alternative, static-checked, node validation pending by sandbox limit), runbook DONE, FQDN map set with two honest placeholder slots. No RED gate was touched.*
