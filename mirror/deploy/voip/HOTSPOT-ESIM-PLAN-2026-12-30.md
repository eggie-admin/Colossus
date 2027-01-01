# HOTSPOT + eSIM PLAN — Dec 30, 2026 (Skuld, R&D)

**His ask:** hotspot on the Antenna (S24 FE, SM-S721U1), an eSIM "from the Oracle VM,"
keep the current carrier, two lines merged for a more robust stream.

**Plain corrections first (real vs wishful):**
- ❌ An eSIM cannot come from an Oracle VM. VMs have no cellular anything. eSIMs come
  from a carrier/MVNO — in his stack, that's Telnyx (account exists, Pretrial).
- ❌ A second SIM does not "unlock" hotspot on the primary line. Hotspot is gated by
  the *plan on the line carrying the data*, not by SIM count.
- ✅ What a second line CAN do: make the eSIM the data line, and the hotspot rides
  *it* — bypassing the primary plan's hotspot gate entirely. That is the real trick
  in his ask, and it works on the unlocked U1.
- ⚠️ The S24 FE is dual-SIM standby (DSDS): both lines live, but **one data line at
  a time**. Native "merging" does not exist. Bonding needs a tunnel layer (§3).

---

## 1. What actually unlocks hotspot on his current setup

Three doors, in order:
1. **His current plan may already include it.** Carrier as reported by the car:
   "CC Network" (provider not in the fact pack — not guessed). If the plan includes
   hotspot, the toggle already works and this whole project is a $0 no-op. *Check
   first, costs nothing.*
2. **Plan add-on/change on the current carrier** — if the plan excludes hotspot.
   Money + account change = **his decision** (§4).
3. **The Telnyx eSIM as data line** (door §2): set the eSIM as the default
   mobile-data SIM; hotspot traffic rides Telnyx and never touches the primary
   plan's gate. Primary line keeps calls/number exactly as-is. On unlocked U1
   firmware, tethering follows the active data SIM — no carrier entitlement check
   expected, but this is a *test-cheap* item ($0.70), not a guarantee.

## 2. The Telnyx eSIM route (verified from telnyx.com, Dec 30, 2026)

Product: **Telnyx Wireless eSIM** (their IoT/programmable-wireless line — there is no
Telnyx consumer phone plan; this is the product that exists). Bought in Mission
Control (Wireless → Purchase eSIM) or by API once his key exists; delivered as a QR
code / activation code, installed over the air. Multi-IMSI: steers across 650+
networks incl. US carriers.

Price (US, pay-as-you-go, published):
- **$0.70** one-time per eSIM
- **$2.00/mo** per active SIM ($0.20/mo on standby)
- **Data, US Zone 1, tiered per MB:** $0.078/MB (first 100 MB) → $0.039 → $0.0195 →
  $0.0150 → **$0.0125/MB above 5 GB**. Real math: ~1 GB ≈ **$33**, ~5 GB ≈ **$98**,
  25 GB ≈ **$348** (Telnyx's own worked example).

**Can:** cheap always-on second data line; trickle/backup traffic (voice seats,
messaging, control, light browsing); a working hotspot where the primary plan
forbids one; API-managed (fits the mesh); standby at $0.20/mo when unused.
**Can't:** be a bulk streaming pipe — at IoT per-MB prices, hotspot-streaming video
over Telnyx is the most expensive option on this page by an order of magnitude.
It is a *robustness* line, not a *fat* line. Also: data-first product; voice/SMS on
the SIM is an optional add-on, not a normal phone number plan.
**Gate:** his Telnyx account is **Pretrial** — per the staged provisioning
(`CUT-AND-PASTE-PROVISIONING.md` Block 1), upgrade + payment method + API key are
his tap before any purchase can fire.

## 3. Two-line merge options, sanest first

1. **Failover, not bonding (sanest, $0, native).** Both SIMs in, Samsung's auto
   data switching on: when the primary data line dies, the phone fails over to the
   other line. The stream *survives*; it does not get *wider*. Covers 90% of what
   "robust" means in a moving car.
2. **Hydra/WireGuard single-identity tunnel (doctrine-native).** Rethink/WireGuard
   is already staged in his phone kit (`voip/apk-lane/`, Block 5). Run one WireGuard
   tunnel to his own mesh over whichever line is live: one stable endpoint identity
   for the Asterisk seats and services across line switches and IP churn (the CGNAT
   problem from the Dec 29 routes doc). Still not bonding — it's *continuity*.
3. **True bonding via his own aggregator (real, more work).** MPTCP / OpenMPTCProuter-
   style: phone sends one flow split across both lines to an aggregator on his own
   iron (home Pi/fiber end, per self-host doctrine), which reassembles it. This is
   the only honest "merge them together." Cost: build time, and the aggregator's
   bandwidth is the ceiling. Later project, not a tonight step.
4. **Commercial bonding apps (Speedify et al.) — flagged, off-doctrine.** They bond,
   but through *their* servers on a subscription. His words: "I don't pay for VPNs,
   I make them." Listed only so it's on record as considered and rejected.

## 4. Steps — who does what

**Lum automates (no cost, no account change):**
- Stage this plan + fold it into the VoIP provisioning doc as a new block.
- Once the API key exists: script the eSIM purchase/activation-code fetch against
  the Telnyx API (same guarded pattern as `telnyx-port.sh` — refuses to run
  without the key).
- Configure the WireGuard/Rethink tunnel profile for the phone (option 3.2) from
  the already-written `config/wireguard-peers.yaml`.
- Verify hotspot state and data-SIM settings on the phone after install, and run
  a failover test (primary data off → stream survives on line 2).

**Geoffrey's thumb (his hands only):**
- Finish Telnyx Block 1: account upgrade, payment method, identity check, create
  the API key, paste it to the vault. (Already staged; nothing new.)
- Scan the eSIM QR code on the Antenna and set the Telnyx APN when prompted —
  eSIM install is a protected system flow; no agent can do this for him.
- Flip the two toggles: default mobile-data SIM → eSIM (when hotspot-via-Telnyx is
  wanted) and auto data switching → on.

**Needs his decision (money / account):**
- 💰 Telnyx eSIM itself: **$0.70 once + $2/mo + data** (his call; standby parks it
  at $0.20/mo). Data burn is the real cost — cap it by using the eSIM for backup/
  hotspot-unlock duty, not bulk streaming.
- 💰 Primary-carrier hotspot add-on (door 1.2) — price unknown until the provider
  is named; only if he wants hotspot on the *primary* line instead.
- ❓ Bonding aggregator build (option 3.3): no cash cost on his own iron, but it's
  a build project — his call whether it's worth it over plain failover (3.1 + 3.2).

**Bottom line:** hotspot tonight = check door 1 (may already work, $0). The eSIM is
a $0.70 + $2/mo *robustness and unlock* line, not a streaming pipe. "Merged" for
real = failover + WireGuard now, MPTCP aggregator on his own iron later.

---

## Amendment — Dec 30, 2026, 6:48 PM (Geoffrey, voice call)

- **TextNow is OUT as the data/hotspot path.** His words on the call: they may
  force you to use their app, and he doesn't want to use their app. Matches canon
  (Dec 27–29: TextNow "makes him use their app"; Dec 29 he kept the app parked
  while figuring out the number transfer). TextNow is at most a parked number —
  never the data line, never the hotspot unlock.
- **Design rule:** every line in this stack must work as a native SIM/data line
  with no proprietary app in the path.
- **Canon mesh shape (Dec 27) confirmed as the target architecture:** multiple
  eSIMs sync under one major eSIM, with the paid carrier service as slave/proxy,
  routed and balanced by the main Oracle VM (his "Net Plan balancing"). The
  Oracle VM's role is routing / WireGuard tunnel endpoint — never the SIM source.
  §3.2/3.3 above are the on-ramps to that shape.
