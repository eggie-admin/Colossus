# HE VoIP Check — Hurricane Electric vs. the Debian/FOSS voice stack
Dec 27, 2026 · Research only — nothing signed up, nothing changed, nothing bought.

Design doctrine applied (Geoffrey, Dec 27, 2026): **the Debian open-source way,
packages aligned to the Apache License 2.0 world — self-hosted, no app lock-in,
no proprietary client.** App-locked = disqualified. GPL-only = noted, not banned.

---

## VERDICT: NO — Hurricane Electric sells no voice. PARTIAL — HE still plugs into the stack at the network layer.

**Hurricane Electric has no VoIP product. No SIP trunking, no DIDs, no hosted PBX,
no phone numbers — for anyone, at any tier.** There is no exact service name to
give because the service does not exist on he.net today (checked Dec 27, 2026,
HE's own pages/FAQ first, then the trade press).

What HE actually sells (HE's own FAQ, faq.he.net, and current company profiles):

| HE service | What it is | Voice? |
|---|---|---|
| IP Transit (AS6939) | Wholesale backbone bandwidth, from ~$0.04/Mbps / ~$200/mo | No — raw pipe |
| Layer 2 Transport | Point-to-point circuits between HE PoPs | No |
| Colocation | Fremont/San Jose cabinets (~$600/mo cabinet+GigE) | No |
| Dedicated Servers | Single-tenant servers, quote-priced | No |
| Web Hosting & Email | Shared hosting, POP3/IMAP boxes | No |
| **Free DNS (dns.he.net)** | Full DNS hosting, DNSSEC, dynamic DNS | **Plugs in — see below** |
| **Free Tunnelbroker (tunnelbroker.net)** | Free IPv6-over-IPv4 tunnels | **Plugs in — see below** |
| Free IPv6 Certification | The program Geoffrey's account (eggiebagelface) is on | No |

### Why the belief was reasonable — and where it stops

- The one real HE↔VoIP headline (Aug 2022): **Telinta** — a hosted-softswitch
  company that sells SIP trunks/PBX platforms to carriers — added **HE IP Transit**
  as connectivity *underneath* its platform. HE is the road; Telinta sells the cars.
  HE's president is quoted talking about transit speeds, not telephony.
- Michigan's own 123Net sells enterprise SIP trunking in-state — and lists
  **Hurricane Electric as one of its upstream network providers**. Same pattern:
  voice companies ride HE's backbone; HE itself never sells the voice.
- Aggregator sites (Slashdot comparisons, 6sense) file HE under "VoIP and SIP"
  categories. That is directory noise, not a product — HE's own service list
  contains no voice entry of any kind.
- Eligibility question is therefore moot for voice: there is nothing to qualify
  for. His existing free HE account already covers the parts of HE that are real
  for this stack (DNS, tunnels, certification) — no transit or colo contract
  needed, and none should be bought.

**Bottom line:** Geoffrey's instinct — "HE's services align to running this as an
enterprise" — is right about the *network* layer and wrong about the *voice*
layer. HE can be the stack's DNS and IPv6 underlay. The numbers themselves must
come from a SIP source built for Asterisk. That source exists, is cheap, and
passes the no-lock-in test (§3).

---

## 1. The stack — Debian + FOSS, license-checked component by component

Target: Raspberry Pi, **Debian 13**, Asterisk seats already staged in this
folder (Geoffrey 100 · Lum 101 · Nicole 102 · Film door 900; `asterisk/pjsip.conf`,
`asterisk/extensions.conf`, `linphone-provisioning/`, MariaDB login system per
`AGENT-SEATS.md`).

| Component | Role | License | Doctrine check |
|---|---|---|---|
| Debian 13 (Pi) | OS | DFSG-free | ✅ His way, already the kiosk/Pi standard |
| Asterisk (Debian package) | PBX / SIP server | **GPLv2** (Sangoma) | ⚠️ NOTE per his rule — GPL, but fully self-hosted, no client lock-in, already staged. Not disqualifying. |
| PJSIP (inside Asterisk) | SIP stack | GPLv2 / commercial dual | ⚠️ Same note; it is the staged `pjsip.conf` |
| Linphone (desktop/mobile) | Softphone seats | GPLv3, open source | ✅ Standard SIP, self-provisioned from his own server (`linphone-provisioning/` already staged). No vendor app account — the anti-TextNow. |
| MariaDB | Seat/login store | GPLv2 | ⚠️ Note only; already the canon login-system store |
| Coturn (optional) | TURN/STUN for remote seats | BSD (permissive) | ✅ Add only if seats must ring from outside the LAN |
| Jitsi Meet (optional, later) | Web conference layer | **Apache 2.0 exactly** | ✅ The Apache-aligned swap if the Zoom transport seat is ever replaced by self-hosted |
| **HE Free DNS** | A/SRV records for the three FQDNs' voice endpoints | Free service, any account | ✅ Plugs in at the network layer |
| **HE Tunnelbroker** | IPv6 for the Pi if the house ISP won't give native v6 | Free service, his existing account | ✅ Optional; only if needed |

Nothing in the design requires a proprietary client, a vendor app, or a hosted
PBX. Every seat is a SIP registration against his own Asterisk.

## 2. Where HE plugs in (the honest HE section)

1. **DNS:** dns.he.net can host the voice records for the three lanes —
   `sip.piratedaddystudios.games` etc. (A/AAAA + SRV) — free, DNSSEC-capable,
   dynamic-DNS capable (matters on a home connection: the Pi's public name
   follows the house IP). His zones currently sit on Cloudflare, which also
   works; HE DNS is an alignment option, not a requirement. Pick one, not both.
2. **IPv6:** if SIP-over-IPv6 or direct v6 reachability to the Pi is ever
   wanted and the house ISP won't provide it, a free Tunnelbroker tunnel on
   his existing eggiebagelface account supplies it — the thing HE is actually
   famous for.
3. **Not from HE:** trunks, DIDs, E911, SMS. Ever. Any page claiming otherwise
   is an aggregator profile, not he.net.

## 3. The numbers — TextNow replacement + the missing third number

Source: **VoIP.ms** — the standard no-lock-in SIP origination/termination
provider for self-hosted Asterisk. Chosen because: standard SIP (registration
or IP-auth) straight into `pjsip.conf`, **no contract, no app, numbers are
portable out**, published penny pricing, and it is a pipe, not a platform —
Geoffrey's PBX stays the product.

Published pricing (voip.ms pricing page + wiki, checked Dec 27, 2026):

- US local DID: **$0.85/mo** per-minute plan (+$0.40 setup) — pricing page shows
  "starting at $1.10/mo"; budget $1.10 to be safe. Flat-rate plan $4.25/mo
  (3,500 inbound min) if a lane gets busy.
- Inbound $0.009/min · Outbound ~$0.005–$0.01/min · SMS $0.0075 · E911 $1.50/mo
  per DID that carries it.
- US/Canada porting **free** per the VoIP.ms wiki (one comparison blog says
  $25/number — the wiki/provider figure governs; confirm at order time).
- Prepaid; minimum deposit $15 per the VoIP.ms wiki.
- Coverage: 48 US states; Michigan DIDs including the **734** area code
  (Ann Arbor / Detroit-metro rate centers — Canton's area) are in their DID
  catalog. Exact number availability is only knowable at order time in the
  portal — do not promise a specific number before that screen.

**The three-lane map after the swap:**

| Lane / FQDN | Number | Source | Notes |
|---|---|---|---|
| eggiebagelface (business) | (734) 331-0678 | Google Voice — **keep** | Already public, already his; GV is not SIP-trunkable, it stays as the standalone business line |
| Pirate Daddy Studios · piratedaddystudios.games | **NEW 734 DID** | VoIP.ms → Asterisk trunk | Replaces TextNow (734) 339-2421. Rings seats 100/101/102 + the goddess table |
| Pirate Daddy Film · piratedaddyfilm.com | **NEW 734 DID** | VoIP.ms → Asterisk trunk | **The missing third number.** Rings the Film door (900) |

**On the TextNow number itself:** do not plan on porting (734) 339-2421 out.
Free-tier TextNow numbers are TextNow's property and are generally not
portable; the number's only job per his standing order is to stay live until
the replacement DID rings, then be killed. The replacement is a fresh DID —
cleaner anyway: a number born on his own Asterisk, owned by his account,
portable anywhere, answerable by any SIP client he chooses.

**Cost honesty (money doctrine):** there is no truly free way to own a real
PSTN number — every $0 DID (TextNow, Google Voice free tier, Callcentric's
free NY numbers) is paid for with app/account lock-in, which is exactly the
disease being cured. The floor for an owned, portable, SIP-native number is
≈ **$1/mo per DID + a $15 opening deposit + pennies of usage** — roughly
$25–40 total for year one for both new DIDs, E911 on the Studios DID included.
That is the cheapest point where the doctrine and the telephone network meet.
Flagged, not hidden: this is a (tiny) cost-him item, so it moves only on his
word, same as the rest of the pay queue.

**What changes vs. today:** TextNow's app, ads, and number-hostage terms leave
the building. In their place: two DIDs that terminate on *his* Pi, ring *his*
seats (100/101/102/900) through *his* dialplan, with voicemail, the Answering
Lum greeting (`ANSWERING-LUM.md` + staged MP3s), and SMS landing in the stack
instead of a free app. Google Voice stays untouched as the public business line.

## 4. Ordered steps

1. **Pi ladder first** (already gated): Pi reachable + SSH, Linphone password
   set by Geoffrey via the secure card. Nothing below matters until the
   Asterisk seats answer locally. *(Existing gate — see BUILD-STATUS.md.)*
2. **HE underlay (free, his existing account):** decide DNS home for the voice
   names — HE Free DNS *or* keep Cloudflare — and stand up `sip.` A/SRV
   records for the three FQDNs. Tunnelbroker tunnel only if IPv6 to the Pi is
   wanted and the house ISP says no.
3. **VoIP.ms account** (his signup — a browser task for the parent agent;
   research here stops at the door). Minimum deposit in, then order **two 734
   DIDs** (Studios + Film lanes) and set E911 on the Studios DID to
   1715 Whittier Drive, Canton, MI 48187.
4. **Trunk wiring:** add VoIP.ms as a PJSIP trunk alongside the staged
   `asterisk/pjsip.conf` (registration trunk, their Chicago/nearest PoP),
   inbound routes: Studios DID → ring group 100/101/102 + Answering Lum
   fallback; Film DID → door 900.
5. **PSTN proof:** call both DIDs from his cell; all seats ring; outbound
   caller-ID shows the right lane number per seat.
6. **Kill TextNow** — only after step 5 passes, per his standing order
   (339-2421 stays live until the replacement rings). Google Voice untouched.
7. **Later, optional:** coturn if seats must ring off-LAN; Jitsi (Apache 2.0)
   if the Zoom transport seat is ever brought in-house.

---

*Sources: HE's own FAQ (faq.he.net) and he.net service listings; Telinta/HE
press release (Aug 16, 2022) via telinta.com and ChannelVision; 123Net SIP
trunking services PDF (123.net); VoIP.ms pricing page and Service Cost wiki
(wiki.voip.ms), cross-checked against pbxtrunkproviders.com (checked
Dec 17, 2026). Aggregator "VoIP" tags for HE (Slashdot, 6sense) reviewed and
rejected as category noise against HE's own list.*
