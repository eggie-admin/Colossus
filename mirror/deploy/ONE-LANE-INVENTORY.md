# One-Lane Inventory — every service, classed

*Wed Dec 30, 2026. One-lane alignment program (Geoffrey's order, final-form
authority). Companion to [`ONE-LANE-RUNBOOK.md`](ONE-LANE-RUNBOOK.md) and
[`nginx-lane.conf.template`](nginx-lane.conf.template) (NGINX primary since
the stack-completion pass; `Caddyfile.template` is the retained alternative). Proof:
[`proof-2026-12-30-one-lane-alignment.md`](../../proofs/proof-2026-12-30-one-lane-alignment.md).*

## The rule

One private lane: an Oracle VM (his free-tier iron, the self-host
exception) behind our reverse proxy under our FQDN, carrying the private
work — character design, internal tooling, the mirror stream, the
generation lane. Public output leaves **sanitized** through the public
lanes, the way a studio painting is sanitized before it hangs in a
gallery. Canon holds throughout: strict 1:1:1 (one account / platform /
FQDN / email each), Git is truth, Drive is the supply file server,
Cloudflare serves and **its config is never touched**.

## Lane classes

| Class | Meaning |
|---|---|
| **A** | Drivable from the VM lane — the service exposes an API/OAuth surface the lane can call with the Professor's own keys, egressing through the proxy. |
| **B** | Stays where it is — device-local, hardware-bound, provider-hosted, or the transport itself. The lane does not try to absorb it. |
| **C** | Public-lane only — publishing/posting/commerce surfaces. Sanitized output exits here; private work never does. |
| **D** | Parked / dead / dormant — confirmed as-is, never resurrected by the lane. |

**Wallet boundary (absolute):** Shop Pay, Stripe Link, and PayPal are
class B. The lane may route an API *call* that references a wallet
checkout; it **never** holds, moves, proxies, or logs card data, wallet
credentials, or payment tokens. Cards live in the providers' secure
pages, approvals happen on the Professor's hand, full stop.

## The inventory

Status is Geoffrey's working set as recorded in canon (MEMORY.md /
AGENTS.md, Dec 30, 2026) and live-checked in the button-up proof the
same night. "Available" = connector exists in the app catalog, not
connected, not in the working set.

| # | Service | Status | Class | Why / note |
|---|---|---|---|---|
| 1 | GitHub (`github`) | Connected (eggie-admin) | **A** | Git is truth — the lane is *cloned from* this. `gh` lacks `workflow` scope (his refresh gate). |
| 2 | Gmail (`gmail`) | Connected | **A** | Google API; codes are Lum's job, read from here. |
| 3 | Google Calendar (`google_calendar`) | Connected | **A** | Google API. |
| 4 | Google Docs (`google_docs`) | Connected | **A** | Google API. |
| 5 | Google Drive (`google_drive`) | Connected | **A** | Google API — and the lane's own supply file server (pull-only sync). |
| 6 | Google Contacts (`google_contacts`) | Available | **A** | Google API when connected. |
| 7 | Google Sheets / Slides / Forms / Tasks | Available | **A** | Same Google API family; onboard per runbook if ever needed. |
| 8 | Spotify (`spotify`) | Connected | **A** | Web API drives library/playlists; playback itself lands on his devices (that's a B-shaped edge on an A service). |
| 9 | Cloudflare (`cloudflare`) + `custom.cloudflare-api` | Connected | **A\*** | API/docs/status only. **\*Config is NEVER touched — his law, no exceptions.** |
| 10 | OpenAI (`custom.openai`) | Connected (API key) | **A** | Sidecar seats (Urd/Skuld text). Key lives in the connector vault; on-lane copy goes in the VM secret store, pointer only in git/SQL. |
| 11 | Zoom (`zoom`) | Connected | **A** | Official API servers. |
| 12 | Canva (`canva`) | Connected | **A** | API-driven design work; exports land in Drive supply. |
| 13 | vidIQ (`vidiq_mcp`) | Connected | **A** | MCP/API research lane for YouTube. |
| 14 | Facebook (`facebook_cli`) | Connected | **C** | Publishing surface (Pages, groups, Marketplace). Reads inform private work; posts exit sanitized. |
| 15 | Instagram (`instagram`) | Connected | **C** | Publishing surface. |
| 16 | Instagram Messages (`instagram_messages`) | Connected | **C** | Public-lane comms; Lum never messages targets (canon). |
| 17 | Threads (`threads`) | Connected | **C** | Publishing surface. |
| 18 | Threads Messages (`threads_messages`) | Connected | **C** | Public-lane comms. |
| 19 | Messenger (`messenger_read`) | Connected | **C** | Personal/public comms surface; stays in Meta's app. |
| 20 | Meta Business / Ads (`meta_ads`) | Available | **C** | Pirate Daddy Studios business surface — public by definition. |
| 21 | Meta Catalog Search (`meta_catalog_search`) | Available | **C** | Public commerce catalog. |
| 22 | Meta Interests (`meta_interests`) | Available | **C** | Personalization surface on Meta's side. |
| 23 | UCP (`ucp`) | Available | **C** | Public checkout surface; pays via a connected wallet (see boundary). |
| 24 | Shopify (`shopify`) | Available | **C** | Storefront is the public lane; the Admin API is A-shaped but the *store* is a public release surface, so it classes C. |
| 25 | Muse Mail (`muse_mail`) | Connected | **B** | Muse's own mailbox — lives in the harness, not his service to move. |
| 26 | Apple Health (`apple_healthkit`) | Available | **B** | iPhone-synced store; data originates on his hardware. |
| 27 | Health Connect (`google_health_connect`) | Available | **B** | Android-synced store; same reason. |
| 28 | Apple Music (`apple_music`) | Available | **B** | iPhone library/playback. (Spotify is the working music lane regardless — canon.) |
| 29 | Tailscale (`tailscale`) | Available | **B** | The transport *into* the lane, not a service the lane drives. Join is his approval gate. |
| 30 | Places (`places`) | Available | **A** | API lookups; no account state to move. |
| 31 | FlightAware (`flightaware`) | Available | **A** | API reads. |
| 32 | Ticketmaster (`ticketmaster`) | Available | **A** | API search; checkout exits via wallet boundary. |
| 33 | Duffel (`duffel`) | Available | **A** | API booking; payment via wallet boundary. |
| 34 | Expedia (`expedia`) | Available | **A** | API search/book; payment via wallet boundary. |
| 35 | DoorDash (`doordash_mcp`) | Available | **A** | MCP ordering; payment stays in DoorDash/wallet. |
| 36 | Instacart (`instacart`) | Available | **A** | API cart; payment stays in Instacart. |
| 37 | Walmart (`walmart`) | Available | **A** | API cart; payment stays in Walmart. |
| 38 | Uber / Uber Eats (`uber_courier`, `uber_eats`) | Available | **A** | API ordering; payment stays in Uber. |
| 39 | Stripe (`stripe`) — merchant | Available | **A** | Merchant API (products, invoices, payouts) is lane-drivable with his restricted key. Distinct from the Link wallet below. |
| 40 | Shop Pay (`shop-pay`) — wallet | Connected (wallet) | **B** | **Wallet boundary:** provider secure pages only; lane never touches card data or credentials. |
| 41 | Stripe Link (`stripe-link`) — wallet | Available (wallet) | **B** | **Wallet boundary:** same. One-time funded cards are issued by Stripe, never by the lane. |
| 42 | PayPal (`paypal`) — wallet | Available (wallet) | **B** | **Wallet boundary:** same. Auth state lives in the connector, never copied to the VM. |
| 43 | Plaid (`plaid`) | Available | **D** | Parked by doctrine: personal funds are not tracked (business + Meta→PayPal watch only). |
| 44 | Ryze AI (`ryze_ai`) | Connected but **parked** | **D** | Parked Dec 2026 — "not free, don't use." Confirmed, not resurrected. |
| 45 | 1Password (`onepassword`) | **Disconnected Dec 29** | **D** | Dead route by his order — logins are Google-first. Confirmed, not resurrected. |
| 46 | Meta AI (`meta_ai`) | **Not connected** | **D** | The one dark seat in the always-on four (button-up WS1). Connecting it is his call, not the lane's. |
| 47 | LuHm-OS (`custom.luhm-os`) | **Broken** | **D** | Catalog error at read time: connector doc missing (`No such file or directory`). Flagged in the proof; repair is a separate ruling. |

## Counts

- **Class A — lane-drivable: 21** (rows 1–13, 30–39, counting the Google
  family row once and Stripe-merchant once)
- **Class B — stays where it is: 9** (Muse Mail, both health stores,
  Apple Music, Tailscale, three wallets, Spotify's playback edge noted
  on its A row)
- **Class C — public-lane only: 11** (rows 14–24)
- **Class D — parked/dead/dormant: 6** (Plaid, Ryze, 1Password, Meta AI,
  LuHm-OS custom connector, plus the dormant catalog below)

**The rest of the catalog:** the app catalog holds 368 connector
entries in total. Beyond the 47 rows above, the remaining ~321 are
unconnected stock — never connected, never in canon, carrying none of
his accounts. They class **D (dormant)** as a block: the lane does not
absorb them, and any future one onboards only through the runbook, one
service at a time, on his word.

## The FQDN map (1:1:1)

One FQDN per lane. The private lane's domain is the one verified FQDN
in canon: **`piratedaddystudios.games`** (his public FQDN email domain;
the lane's subdomains are private surfaces under it). The other two
1:1:1 domain slots (Film lane, personal lane) are **not named in any
record** — they stay placeholder slots in the proxy template until he
names them; no domain was invented for this document.

| Host | Target on the VM | Class |
|---|---|---|
| `stream.piratedaddystudios.games` | Mirror stream `127.0.0.1:8787` | Private |
| `gen.piratedaddystudios.games` | SwarmUI front door `127.0.0.1:7801` | Private, auth-gated |
| `genapi.piratedaddystudios.games` | ComfyUI API `127.0.0.1:8188` | Private, auth-gated, dispatcher-only |
| `api.piratedaddystudios.games` | Lane egress façade (future per-service gateway) | Private |
| `term.piratedaddystudios.games` | Watch terminal — ttyd read-only attach to Lum's tmux session `127.0.0.1:7681` | Private, auth-gated, **watch-only** (the Professor watches Lum work; no input path) |
| `<film-fqdn>` / `<personal-fqdn>` | Unnamed slots — his naming call | — |
