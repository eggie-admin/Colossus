# Ubuntu/Linux VoIP vs. Cell Towers — the two routes, and the car-office winner
Dec 29, 2026 · Research only — nothing bought, signed up, or changed.
Prompt: TextNow is being uninstalled (its eSIM/app clamps the phone service
and freezes Muse voice calls). Geoffrey wants Ubuntu handling the VoIP side
while his phone serves as hotspot in the moving car office. Builds on
`TWO-TOUCHES.md`, `HE-VOIP-CHECK-2026-12-27.md`, and
`~/workspace/research_notes/cell-tower-alignment-2026-12-27.md`.

**⚠️ Consequence to flag before the uninstall:** per the Dec 27 check, the
TextNow number (734) 339-2421 is TextNow's property, not portable out, and
his standing order was "stays live until the replacement DID rings, then
killed." Uninstalling the app now most likely kills that number immediately,
before any VoIP.ms DID exists. If he uninstalls anyway, the number is gone —
the replacement is a fresh VoIP.ms 734 DID either way.

---

## The short answer

Ubuntu/Linux never talks to cell towers directly for *his* use case. There
are exactly two real routes:

1. **SIP over data (the winner):** the phone is just an internet pipe
   (hotspot). Ubuntu runs the voice — Linphone and/or his already-staged
   Asterisk — speaking standard SIP over the data connection to a VoIP.ms
   registration trunk. The tower is invisible plumbing.
2. **Direct cellular voice (the hobbyist lane):** a USB LTE modem with its
   own physical SIM plugged into the Linux box, driven by Asterisk channel
   drivers (chan_quectel), so the box itself becomes a cell phone on the
   carrier network. Real, maintained, and wrong for a moving car office as
   the primary line — see blockers below.

---

## Route 1 — SIP over the phone hotspot (what "Ubuntu handles VoIP" means)

**How it works:** phone hotspot → Ubuntu laptop/Pi → Linphone softphone or
local Asterisk → VoIP.ms (registration trunk, username/password login) →
the phone network. This is exactly the stack already staged in this folder
(Geoffrey 100 · Lum 101 · Nicole 102 · Film door 900), just with the uplink
changed from house internet to a phone hotspot.

**What the moving car does to it — the honest failure list:**

- **Double NAT, always.** A phone hotspot NATs once; US carriers put the
  phone itself behind carrier-grade NAT (CGNAT). Your public IP is shared,
  not yours, and **cannot receive inbound connections** — port forwarding
  does not exist on this route. Outbound-initiated SIP registration is the
  only shape that works.
- **CGNAT kills idle UDP mappings fast** — typically ~30–120 seconds. After
  that, the provider's INVITE for an incoming call goes to a dead mapping
  and the call silently never rings, even though you look "registered."
- **Tower handovers and reattaches can change your IP.** Any live TCP/TLS
  connection dies; a SIP contact pointing at the old address is stale until
  the client re-registers. A call in progress during a hard handover
  usually drops or goes one-way-audio.
- **IP-authenticated trunks are impossible** on this uplink (no fixed
  source IP). Registration trunks only. (VoIP.ms supports both; use
  registration.)

**The standard mitigations — this is a solved problem:**

| Problem | Fix |
|---|---|
| Dead NAT mapping | Short registration expiry — VoIP.ms's own wiki says drop Register Expires to **120–300 s**; plus Asterisk `qualify=yes` (OPTIONS keepalive pings keep the UDP binding warm) |
| NAT header lies / one-way audio | VoIP.ms wiki for Asterisk: `nat=yes`; PJSIP side: `force_rport`, `rewrite_contact`, `rtp_symmetric`, `direct_media=no` |
| IP changes while moving | **WireGuard (or Tailscale) tunnel to a fixed endpoint.** WireGuard roams across IP changes by design — the tunnel's public identity never moves even as the car's raw IP does. This is the single biggest upgrade for a mobile setup |
| Inbound reliability | Keep Asterisk at a **fixed home base** (the Canton Pi on house internet) and let the car be a SIP *client* over the tunnel — the trunk registration lives on the stable connection, the car just rides it |

**Two working shapes, simplest first:**

- **Shape A (simplest, works today):** Linphone on the Ubuntu machine
  registers **directly to VoIP.ms** over the hotspot. No local Asterisk.
  One line, in and out, from the car. Short expiry + keepalive set.
- **Shape B (his full stack, mobile):** the Pi/Asterisk stays home as the
  PBX with the VoIP.ms trunk; the car laptop joins by WireGuard/Tailscale
  and registers its Linphone seat (100) to the home Asterisk through the
  tunnel. All seats, doors, and the Answering Lum greeting keep working;
  the car's IP churn is hidden inside the tunnel.
- Shape C (Asterisk in the car registering outbound to VoIP.ms) also works
  and is fine for outbound-heavy use, but inbound rides on the CGNAT
  mitigations above with no tunnel safety net unless the car Asterisk
  itself tunnels out.

## Route 2 — Direct cellular voice from Linux (the "bot" that exists)

Yes, the projects are real. No, they are not the car-office answer.

**chan_dongle (Huawei 3G USB sticks) — DEAD in the US.** The classic
Asterisk channel driver (`asterisk-chan-dongle`, wiki.e1550.mobi lineage)
turned $20 Huawei UMTS sticks into Asterisk phone lines. Its voice was
circuit-switched 3G. **US carriers shut their 3G networks down in 2022** —
on a US carrier today these dongles cannot place a call at all. Do not buy
one. (Still-alive niche: the new `phonelet` project — Asterisk + patched
chan_dongle GSM-to-SIP gateway — but its own README states the requirement:
"the mobile network must still provide compatible 2G/3G service; these
modems do not support LTE or VoLTE." Not Michigan, not 2026.)

**chan_quectel (Quectel LTE modules) — real, maintained, alpha-grade.**
Fork of chan_dongle for Quectel EC20/EC21/**EC25** (EC25-A / EC25-AF are
the North America variants) and SIMCom SIM7600, with voice over USB
(UAC sound-card mode or serial PCM, `AT+QPCMV`). Actively maintained
forks: `IchthysMaranatha/asterisk-chan-quectel`, `RoEdAl/asterisk-chan-quectel`;
the original is `t4rd15/asterisk-chan-quectel`. A friendlier layer exists:
**Aster** (github.com/Sheepsticked/aster) — a web-managed GSM gateway
running chan_quectel + chan_dongle in a container on Asterisk 20, tested
on a Raspberry Pi 5 with an EC25, with a VoLTE on/off toggle for Quectel
modems. Documented sharp edges: the drivers self-describe as **alpha**
("not responsible if this driver will eat your money on your SIM card"),
and EC25 UAC audio fights the modern kernel `snd_usb_audio` low-latency
mode — silent calls are a known failure, not a misconfiguration.

**ModemManager / oFono — call *management*, not a PBX trunk.**
ModemManager (the Ubuntu default) has a Voice interface — dial, answer,
hangup, DTMF, USSD — but explicitly assumes the audio channel is set up
outside ModemManager, and most laptop WWAN modules can't play anyway:
Quectel's RM5xx 5G modules are **data-only** (no VoLTE, no circuit voice,
and no audio path out of the M.2 slot). oFono (Ubuntu Touch / Sailfish)
is the same shape: a phone telephony daemon, not something Asterisk can
use as a trunk. On Linux *phones* (PinePhone-class, Qualcomm modems) the
new **imsd** daemon (Catcrafts/imsd) does true userspace IMS/VoLTE with
GNOME Calls — real and impressive, and it is a handset project, not a
car-office PBX part.

**Hard blockers for Route 2 as his primary line:**

1. **A modem needs its own physical SIM.** The phone's eSIM cannot be
   shared with or moved into a USB modem. Route 2 = a second carrier line
   on a physical SIM, full stop.
2. **VoLTE gatekeeping:** VoLTE on uncertified modules is at the carrier's
   discretion — IMS config is operator-specific and several US carriers
   only allow VoLTE on approved devices. An EC25 may register data fine
   and still be refused voice.
3. **Alpha drivers + kernel audio bugs** in the one moving, vibrating,
   power-noisy environment where he least needs a science project.
4. It buys him nothing Route 1 doesn't: the number would be a raw carrier
   number, not his DID on his own Asterisk with his seats and greetings.

**Where Route 2 legitimately fits later:** a parked, at-home backup trunk
(EC25 + cheap physical-SIM line in the Pi, chan_quectel/Aster) so the
house system can call out when the internet is down. A rainy-day build,
not the road build.

---

## Verdict for the car office

**Run Route 1, Shape A first, Shape B as the upgrade:**

1. Uninstall TextNow (with the 339-2421 consequence above understood).
2. Car kit: phone hotspot → Ubuntu machine → **Linphone registered
   straight to VoIP.ms**, Register Expires 120 s, keepalive on. That is a
   working car phone on his own number, no app clamp, nothing between him
   and the tower but data.
3. When the Pi ladder finishes (TWO-TOUCHES), flip to Shape B:
   WireGuard/Tailscale from the car to the home Pi, seat 100 rides the
   tunnel, Asterisk + trunk stay on the fixed home connection. Tower
   handovers become a non-event — WireGuard was built to roam.
4. Do not buy: Huawei 3G dongles (dead), 5G laptop modems for voice
   (data-only), or any "eSIM dongle" pitch. If a cellular-modem backup is
   ever wanted, it's a Quectel EC25-AF + physical SIM, at home, later.

---

### Sources

- VoIP.ms Wiki, "Registration issue" (Asterisk `nat=yes` / `qualify=yes`,
  Register Expires 120–300 s): https://wiki.voip.ms/article/Registration_issue
- FreePBX community, "FreePBX and CGNAT" (endpoints behind CGNAT fine with
  short expiry/keepalive; PBX behind CGNAT not recommended; VoIP.ms named
  as NAT-friendly): https://community.freepbx.org/t/freepbx-and-cg-nat/88597/5
- Dedicated IP VPN for VoIP (registration vs IP-auth trunks, CGNAT breaks
  IP-auth, WireGuard to a fixed exit): https://dedicated-ip-vpn.com/dedicated-ip-vpn-for-voip/
- Mobile SIP failure modes (CGNAT UDP mapping ~30–120 s, handover kills
  contacts): https://howwise.online/q/softphone-mobile-sip-push-notifications-fix-missed-calls
- chan_quectel, original: https://github.com/t4rd15/asterisk-chan-quectel/blob/master/README.md
- chan_quectel, maintained fork (Quectel + SIMCom, UAC/ALSA audio):
  https://github.com/IchthysMaranatha/asterisk-chan-quectel
- Aster — web-managed chan_quectel/chan_dongle gateway, Pi 5 + EC25,
  VoLTE toggle, snd_usb_audio caveat: https://github.com/Sheepsticked/aster
- chan_dongle mirror (Huawei UMTS device list): https://github.com/oleg-krv/asterisk-chan-dongle/
- Phonelet (chan_dongle gateway; requires live 2G/3G, no LTE/VoLTE):
  https://github.com/stlk0/phonelet
- "3G Shutdown & VoLTE: What It Means for GSM Gateways" (US 3G off in
  2022; 3G dongle gateways dead; VoLTE needs IMS + carrier approval):
  https://gsmcalls.net/blog/volte-wifi-calling-gsm-gateways
- ModemManager voice: FOSDEM 2022, "ModemManager in your phone" (Voice
  interface = call management; VoLTE bearer config is the missing piece):
  https://fosdem.org/2022/schedule/event/mobile_modemmanager/attachments/slides/5244/20220110_FOSDEM_2022_ModemManager_in_your_phone.pdf
- Data-only laptop modules (Quectel RM5xx: no voice firmware, no audio
  path): https://zhengnanli.gitlab.io/blog/wwan/
- imsd — userspace IMS/VoLTE daemon for mainline Linux phones:
  https://forgejo.catcrafts.net/Catcrafts/imsd

*Research only — nothing built, bought, or changed. Compiled Dec 29, 2026.*

---

## Round 2 — Dec 29, 2026: the number CAN move; what's actually free; the stack

Geoffrey's decisions/questions this round: (1) TextNow app stays for now — but
can (734) 339-2421 actually be transferred out? (2) His MVNO hypothesis —
small providers let a tiny crew connect free if usage is small; what does HE
or similar actually give free that helps the car office? (3) His local host
stack = "Apache Friends 2.0" — resolved per his correction below.

### 1. TextNow port-out — YES, and this CORRECTS round 1

Round 1 (and the Dec 27 check) said the TextNow number is "not portable."
**TextNow's own help pages say it is.** Correction stands as follows:

- **The app's "Transfer Phone Number" feature is a port-out screen, nothing
  more mystical.** In the app: **Menu → Settings → Account → scroll to
  Transfer Phone Number** — that screen shows the porting information
  (account number + transfer PIN) for the number. Same info is available
  from TextNow support chat (purple bubble on help.textnow.com, agents
  daily 10 AM–5:30 PM Eastern; there is no phone support). On the web:
  sign in → My Wireless Account → Number & Device → Manage Phone Number.
  It is **not** an account-to-account transfer — it exists solely to hand
  the number to another provider.
- **Cost: $0 at TextNow's end.** TextNow's position, as quoted across its
  help/blog material: porting out is free and available with **any kind of
  account — no wireless/paid plan required**. At the receiving end,
  VoIP.ms ports US numbers in **free** (per VoIP.ms wiki, Dec 27 check).
  So the whole move can cost $0 in fees. (The VoIP.ms account itself still
  needs its $15 minimum deposit to run service — already flagged in canon,
  unchanged.)
- **The catch — eligibility is conditional and unpublished.** TextNow's own
  wording is "*if you are eligible* to port out your phone number," and it
  nowhere publishes who is eligible. The stated conditions that do exist:
  the number must be **active and in good standing**; inactive numbers
  cannot be ported.
- **Free-account risk is inactivity, not the port.** On a free account
  TextNow can reclaim a number it judges inactive (no published threshold;
  a brand-new number unused within 24 hours can expire). Paid "Lock In
  Number" (~$4.99/mo, or Ad-Free+) holds a number without use — **paid,
  flagged, not recommended**; just using 339-2421 normally keeps it alive
  free.
- **Exact steps when the day comes:** (1) keep the app installed and the
  number active; (2) open Transfer Phone Number and copy the account
  number + PIN exactly; (3) submit the port **at VoIP.ms** (ports start
  with the new provider, never at the old one — FCC rule); (4) **do not
  delete the TextNow account or uninstall until the port completes** —
  TextNow states deletion destroys the number, and the port must finish
  first; (5) typical timing: 15 minutes to ~1 day, occasionally 48 h+.
- **What this changes:** the Dec 27 plan ("replacement is a fresh DID;
  339-2421 dies") is now a *choice*, not a fate. If Geoffrey wants to keep
  339-2421, port it to VoIP.ms first, confirm it rings on his Asterisk,
  *then* uninstall TextNow. If he doesn't care about the number, the
  original fresh-DID plan stands.

### 2. The free-tier scan — his hypothesis is half right

The MVNO read is correct as far as it goes: small players do ride the big
towers (TextNow itself is an MVNO on T-Mobile), and small network companies
do give tiny users real things for free. But the free things live at the
**network layer**, not the **voice layer** — same split as the Dec 27 HE
check, now with the car problem tested against it.

**Genuinely free from Hurricane Electric (his existing eggiebagelface
account):**

| HE freebie | Real? | Helps the car office? |
|---|---|---|
| Tunnelbroker IPv6 tunnel (6in4, /64 + routed /48) | ✅ Free, long-standing | ❌ **Not from the car.** 6in4 is IP protocol 41 — carrier CGNAT on a phone hotspot does not pass protocol 41, and HE requires your endpoint IPv4 to be reachable/pingable. CGNAT fails both tests. ✅ At **home**, though: gives the Canton Pi a fixed IPv6 address/prefix if the house ISP won't — a stable endpoint identity for the PBX |
| Free DNS (dns.he.net) incl. dynamic DNS | ✅ Free | ✅ Quietly useful: DDNS keeps `sip.` names pointed at the home Pi as the house IP changes — the car always finds home by name |
| IPv6 certification | ✅ Free | No voice value (already known) |
| SIP trunks / DIDs / voice of any kind | ❌ Does not exist | — (Dec 27 verdict stands, rechecked) |

**So does a free HE tunnel fix the hotspot's CGNAT/IP-churn problem? No.**
The tool that fixes it is the one round 1 already named: a **WireGuard
tunnel from the car to the home Pi** (WireGuard is free/open-source and
roams across IP changes by design; Tailscale's free personal tier or
self-hosted Headscale can run the coordination if he doesn't want to
hand-manage keys). The car rides the tunnel; Asterisk and the trunk stay
home on the stable connection. HE's free DNS + home tunnel are the
supporting cast, not the fix.

**Free SIP trunk / DID scan — the honest result: there is no free PSTN
number that registers to Asterisk anymore.**

- **Callcentric Free Phone Number (the famous free NY DID): DISCONTINUED.**
  Callcentric's own page: "We are not accepting any new orders, this plan
  has been discontinued" — killed because of abuse and collapsed wholesale
  revenue. Its replacement, "Dollar Unlimited," is **$1/mo — PAID,
  flagged**, not a free tier.
- **Callcentric IP Freedom ($0/mo account):** genuinely free for
  Callcentric-to-Callcentric (on-network SIP) calls; PSTN calling is
  pay-per-call off a prepaid balance. Free SIP-to-SIP, not a free phone
  line.
- **iNum (+883):** free global VoIP numbers, still offered via Callcentric
  and VoIP.ms (one per VoIP.ms account). Free forever — but an iNum is
  reachable only through iNum gateways/other VoIP users, not a normal US
  number anyone can dial. A toy/backup identity, not a lane line.
- **Free SIP addresses** (Linphone's free SIP service, sip2sip-style):
  free SIP-to-SIP calling between accounts; no PSTN number, no trunk.
- **The app-locked free numbers** (Google Voice, TextNow, TextFree):
  $0 but cannot register to a PBX at all — the lock-in disease itself.
- **VoIP.ms:** no free plan (small trial credit only). The $0.85/mo DID
  from the Dec 27 plan remains the cheapest *owned* number — **paid,
  already flagged in canon, unchanged**.
- IPComms' old free-DID program has also ended (their blog: the program
  is over) — the era of free DIDs is closed across the industry, not just
  at Callcentric.

**Verdict on the hypothesis:** HE and friends will give a handful of users
free tunnels, free DNS, and free certification all day — nobody sensible
gives away free PSTN voice, because the phone network charges *them* per
number and per minute. The free stack for the car office is: **HE free
DNS (+ home IPv6 tunnel if wanted) + WireGuard home + his own Asterisk**,
with the only paid seam in the whole design still the ~$1/mo DID at
VoIP.ms — unless 339-2421 is ported in free and becomes that DID.

### 3. "Apache Friends 2.0" — per Geoffrey's correction

Not just XAMPP (though Apache Friends is indeed the project behind
XAMPP): his meaning is the **Apache License 2.0 community package
ecosystem** — his local host stack is built from Apache-2.0-licensed
community packages. For the phone stack specifically: **Apache httpd**
is the natural admin/web layer (seat and status pages) and **Jitsi Meet**
is Apache 2.0 exactly (the in-house conference option from the Dec 27
check); coturn is BSD. Honest distinction: the PBX core itself —
**Asterisk and PJSIP — is GPLv2, not Apache 2.0**. The Apache-2.0
ecosystem wraps the phone system (web, admin, conferencing); it does not
license the core, and nothing about the design needs it to.

### Round 2 sources

- TextNow port-out steps + "Transfer Phone Number" screen (TextNow help
  pages, as read Nov 28, 2026): https://usvirtualnumbers.com/blog/port-number-out-of-textnow-or-hushed/
- TextNow account number/PIN, chat-only support, recycling rules (sourced
  to help.textnow.com, checked Sep 22, 2026): https://bestcellular.com/textnow/
- TextNow port-out free with any account type; eligibility conditional
  (checked Dec 24, 2026): https://tethermobile.com/porting-guide/textnow
- TextNow blog/help: "Yes, you can transfer your number from TextNow to
  another carrier"; port before deletion: https://www.getrivet.ca/guides/port-number-out-of-textnow
- Callcentric Free Phone Number — discontinued, replaced by $1/mo Dollar
  Unlimited: https://www.callcentric.com/dids/free_phone_number and
  https://www.callcentric.com/faq/46
- Free DIDs vs. SIP numbers; IPComms free program ended; app numbers
  can't register to a PBX: https://www.ipcomms.net/blog/free-did-numbers/
- iNum free via Callcentric / VoIP.ms (one per account): https://nerdvittles.com/free-worldwide-voip-calling-with-inum-and-issabel-4/
- HE Tunnelbroker: free 6in4, /64 + /48, dynamic-endpoint update API:
  https://oneuptime.com/blog/post/2026-03-20-hurricane-electric-tunnel-broker/view
- 6in4 mechanics + protocol-41 firewall/NAT requirement: https://wiki.archlinux.org/title/IPv6_tunnel_broker_setup

*Round 2 research only — nothing signed up, bought, ported, or contacted.
Compiled Dec 29, 2026.*

---

## Round 4 — Dec 29, 2026: THE provider pick

Geoffrey's order, verbatim: "Don't explain it to me. Find me a provider we
can use." So: one name, every dollar flagged. Baseline to beat was the
canon VoIP.ms plan. It was re-verified against VoIP.ms's own current
pricing page and wiki, and the field was priced against it.

**Usage model for all math below:** the one ported DID (339-2421), a
handful of Linphone seats behind his Asterisk (seats are free — providers
charge for the trunk, not the extensions), light use ≈ 100 inbound +
100 outbound US minutes a month, E911 turned on.

### The comparison (US local DID, pay-as-you-go, checked Dec 29, 2026)

| Provider | DID /mo | Port-in | Inbound /min | Outbound /min | Min. money down | E911 | Asterisk/PJSIP | Steady state at model usage |
|---|---|---|---|---|---|---|---|---|
| **VoIP.ms** ✅ | $1.10 (+$0.40 setup on new DIDs; ports don't pay it) | **$0** — all US/Canada ports free since Jan 2020, ~5 business days | $0.009 | $0.005 value / $0.010 premium | **$15 deposit** (prepaid balance, not a fee; doesn't expire) | $1.50/mo + $1.50 one-time, per DID | Yes — registration or IP trunk; their own wiki documents the Asterisk NAT/CGNAT fix this build uses | **≈ $4.00/mo** |
| Telnyx | $1.00 | **$0** — "no port fees" | $0.0032 | $0.005 | No published minimum on pay-as-you-go (prepaid balance; new accounts get test credit, top-up caps until identity verification) | $1.50/mo per number | Yes — standard SIP trunk, credential or IP auth | ≈ $3.32/mo |
| SignalWire | $0.50 | **$0** (port-out costs $5 later) | $0.0066 PSTN | $0.0080 PSTN | Prepaid balance; no published minimum found | $0.75/mo | Yes, but developer/API-first platform (FreeSWITCH team) — least hand-holding of the field | ≈ $2.71/mo — cheapest on paper |
| Flowroute | $1.00 (rose from $0.50, Aug 2026) | $0 | $0.005 | $0.00833 | Prepaid balance | $1.39/mo per number (+$95/call penalty if a 911 call goes out with a wrong/unprovisioned address) | Yes | ≈ $3.72/mo — plus post-acquisition (BCM One) quality complaints in current reviews |
| Callcentric | $1.95 Pay-Per-Minute DID (+$3.95 setup) | Yes (LNP supported; their $1 Dollar Unlimited DID is NY/NJ/MA/IL rate centers only — no Michigan) | $0.015 | $0.0198 pay-per-call, or North America Basic $1.95/mo incl. 120 min | Prepaid + plan fees | Included in the NA plans; otherwise $1.50/mo + $1.50 setup per account | Yes — they publish an Asterisk PJSIP guide | ≈ $5.40/mo |
| Anveo Direct | $0.15–0.20 | Yes | $0.004 | A-Z termination, ~sub-cent US | **$25 minimum top-up** | Via retail Anveo only | **Wrong shape: IP-auth only, NO SIP registration** — cannot ride his CGNAT hotspot / dynamic home IP the way rounds 1–2 require. Retail Anveo instead stacks a $6.55–7.85/mo plan under a $3/mo Personal Unlimited DID | Disqualified on shape, not price |
| Skyetel | $1.00 | Free in first 60 days after signup ($10/number listed after) | $0.010 | $0.012 | **$25/mo minimum spend** to keep the account (since Oct 2023) | $1.50/mo | Yes | Disqualified — the $25/mo floor is 6× his whole model usage |
| Localphone | $3.00 (+$6.00 setup) | **Not offered** — they assign their own numbers; no US DID port-in product | Free to your SIP URI | $0.004 PAYG (US) | Top-up from $1 | **None offered** | SIP device yes; not a PBX trunk product | Disqualified — a consumer calling service, can't take 339-2421 or do E911 |

### THE pick: **VoIP.ms** — the canon baseline holds

Nothing beat it by a margin that matters. Telnyx and SignalWire are
cheaper on the rate card by roughly $0.70–$1.30 a month at his usage —
real money, stated plainly — and both lose on the things that decide
whether this works on day one: VoIP.ms is the only one whose own wiki
documents his exact setup (registration trunk, `nat=yes`, `qualify`,
Register Expires 120–300 s behind CGNAT), the only one with a flat,
published, no-asterisk **$0 port-in for US numbers**, and the one the
entire staged stack in this folder was already written against. The
$15 is a deposit that becomes his call balance, not a fee.

**All-in, first month (339-2421 ported in):**

- Cash out the door once: **$15.00** (the minimum deposit — his money,
  drawn down, doesn't expire)
- Port-in fee: **$0**
- Drawn from that balance in month one: DID $1.10 + E911 setup $1.50 +
  E911 month $1.50 + ~200 min of calls ≈ $1.40 → **≈ $5.50**
- **Steady state: ≈ $4.00/mo** ($1.10 DID + $1.50 E911 + ~$1.40 usage),
  every month, no minimum spend, no contract

**Port-in path for (734) 339-2421 → VoIP.ms:**

1. Geoffrey signs up at VoIP.ms and makes the $15 deposit (his tap —
   nobody else can do this step).
2. In TextNow: Menu → Settings → Account → Transfer Phone Number —
   copy the account number + transfer PIN exactly (round 2).
3. In VoIP.ms portal: DID Numbers → DID Portability — submit 339-2421
   with the TextNow account number/PIN and a signed copy of the account
   statement, per VoIP.ms's porting checklist. VoIP.ms requires a
   physical address on the record (no PO Box) and a balance above $0.
4. Keep TextNow installed and the number active until VoIP.ms confirms
   completion — typically **~5 business days**. Do NOT cancel TextNow
   first; cancelling kills the number mid-port.
5. When the port lands: point the DID at the Asterisk trunk, set E911
   address to 1715 Whittier Drive, confirm 339-2421 rings seat 100 —
   *then* uninstall TextNow.

**Runner-up if the pick fails the port: Telnyx.** Free port-in, $1.00/mo
DID, the cheapest per-minute rates of any full trunk here ($0.0032 in /
$0.005 out), $1.50/mo E911, standard SIP trunking Asterisk eats natively,
≈ $3.32/mo steady with no deposit floor. Its costs are friction, not
dollars: developer-first portal, and identity verification gates before
porting unlocks. If VoIP.ms's LNP desk rejects the TextNow port for any
reason, Telnyx is the next door, same number, same plan.

### Round 4 sources

- VoIP.ms pricing page (DID $1.10/mo + $0.40 setup, outbound from
  $0.005/min, inbound $0.009/min, E911 $1.50/mo + $1.50 setup):
  https://Voip.ms/pricing
- VoIP.ms wiki, Service Cost (prepaid, minimum $15 deposit; per-minute
  DID plan; E911 $1.50/mo): https://wiki.voip.ms/w/index.php?title=Service_Cost&stableid=19020
- VoIP.ms wiki, Porting a Number (all US/Canada port-ins free since
  Jan 15, 2020; ~5 working days; number must stay active with the losing
  provider): https://wiki.voip.ms/w/index.php?title=Porting_a_Number&diff=20885&oldid=prev
- Telnyx SIP trunking pricing (DID from $1.00/mo, inbound $0.0032/min,
  outbound $0.005/min, no port fees, E911 $1.50/mo/number):
  https://telnyx.com/pricing/elastic-sip and https://telnyx.com/products/sip-trunks
- SignalWire rate deck (local DID $0.50/mo, port-in free, PSTN
  $0.0066 in / $0.0080 out, E911 $0.75/mo): https://signalwire.com/pricing/rates
- Flowroute pricing details (DID $1.00/number, inbound $0.005/min,
  outbound $0.00833/min, E911 $1.39/number, $95 unprovisioned-911 fee):
  https://flowroute.com/pricing-details/
- Callcentric (Pay Per Minute DID $1.95/mo + $3.95 setup, $0.015/min in;
  Dollar Unlimited $1/mo, NY-area only, $5 port-out unlock; 911 fee
  $1.50/mo + $1.50 setup or included in NA plans):
  https://www.callcentric.com/faq/46 and https://www.callcentric.com/faq/23
- Anveo Direct prices (US geographic DID $0.15/mo + $0.25 setup,
  $0.004/min inbound, IP-auth trunks, no SIP registration; $25 minimum
  top-up): https://www.anveodirect.com/prices/did
- Skyetel ($1.00/mo DID, $0.010 in / $0.012 out, E911 $1.50/mo, $25/mo
  minimum spend since Oct 2023, free port-in in first 60 days):
  https://nerdvittles.vercel.app/introducing-skyetel-a-voip-provider-for-all-seasons/
- Localphone incoming numbers (US DID $3.00/mo + $6.00 setup; no port-in
  product): https://www.localphone.com/prices/incoming_numbers

*Round 4 research only — nothing signed up, deposited, ported, or
contacted. The signup + $15 deposit step is Geoffrey's tap, later.
Compiled Dec 29, 2026.*

---

## Round 5 — Dec 29, 2026: two new constraints, pick REVISED

Geoffrey added two hard constraints after round 4:

1. **"Find a provider that can work with the APK"** — the phone side is
   F-Droid-lane apps (Linphone from F-Droid is the SIP client). The
   provider must speak bog-standard SIP registration to a generic
   client/PBX. **No proprietary app.**
2. **"I would like to do this from the terminal only. I don't really
   want to log into any website."** — account management, DID ordering,
   and port-in ranked by API/terminal drivability. A provider whose
   ongoing use needs no website scores higher; any unavoidable one-time
   web signup is flagged, not hidden.

**Constraint 1 verdict — the whole surviving field passes.** Every
provider in the round-4 table is plain SIP: Linphone (F-Droid) registers
to any of them directly, or to his Asterisk, which trunks to them. None
requires a vendor app. (The app-locked shape he's escaping is TextNow's
— that's the disease, and none of these have it.)

**Constraint 2 verdict — this is where the field separates:**

| Provider | DID order via API | Port-in via API | Ongoing mgmt via API | Unavoidable web steps | Terminal score |
|---|---|---|---|---|---|
| **Telnyx** | ✅ Full REST API | ✅ **Full** — portability check, create order, upload LOA/documents, submit, track: all `curl` | ✅ Everything: SIP connections, numbers, E911 addresses, balance | Account creation + identity verification + first payment method — web, **once** | ★★★★★ |
| VoIP.ms | ✅ REST/JSON + SOAP, 100+ methods | ✅ API includes LNP: submit port, upload documents, check status | ✅ Balance, DIDs, routing, subaccounts, E911 — all API | Web signup, **plus a portal visit to enable the API, set the API password, and whitelist an IP** before the terminal works at all. API is IP-whitelisted — from the road it must be driven from the home Pi's IP, not the car | ★★★★ |
| Flowroute | ✅ API | ✅ API (their own pricing page: APIs for "service ordering, number porting, and service management") | ✅ API | Web signup + payment method, once | ★★★★ |
| SignalWire | ✅ REST API | ❌ **No — their own docs: "SignalWire does not currently offer an API for porting submissions." Port-in is Dashboard-form-only** | ✅ API | Web signup **and a Dashboard visit for the one job Geoffrey actually needs — the port** | ★★ — fails constraint 2 at the critical step |
| Callcentric | ❌ No meaningful public API | ❌ Portal | ❌ Portal | Everything is the website | ★ |
| Skyetel | Portal | Portal | Portal | Everything is the website (already disqualified — $25/mo floor) | ★ |
| Anveo Direct | ✅ API | ✅ API | ✅ API | — | (Already disqualified round 4: IP-auth only, no SIP registration) |

### THE pick, revised: **Telnyx**

Round 4 picked VoIP.ms on hand-holding and its CGNAT documentation.
Geoffrey's terminal-only order outranks hand-holding — and Telnyx was
already the cheaper trunk. Under the new constraints it isn't close:

- **The entire port of 339-2421 is a shell script**: portability check →
  create porting order → upload documents → submit → track, all against
  `api.telnyx.com/v2` with an API key. No portal, ever, after day one.
- DID ordering, SIP connection setup, E911 emergency address, balance —
  same API. Linphone/Asterisk side is the plain SIP registration of
  rounds 1–2; nothing proprietary anywhere in the chain.
- **Cheaper than the old pick**: DID $1.00/mo vs $1.10; inbound
  $0.0032/min vs $0.009; outbound $0.005/min; E911 the same $1.50/mo;
  port-in the same **$0**; and **no $15 deposit floor** — pay-as-you-go
  off a prepaid balance.
- **The honest flag**: day one still touches a website exactly once —
  creating the Telnyx account, passing identity verification (required
  before porting unlocks), and adding a payment method are web steps
  with no API equivalent, at Telnyx or anywhere else in this field.
  After that single sitting, the website never needs to open again.

**All-in costs (same usage model as round 4 — one DID, ~100 in +
100 out US minutes/mo, E911 on):**

- First month: **≈ $3.32 drawn** (DID $1.00 + E911 $1.50 + ~$0.82 of
  calls), off whatever balance he loads — no published minimum top-up;
  $10 loaded is $10, of which ~$3.32 burns in month one. Port-in: $0.
- **Steady state: ≈ $3.32/mo**, no minimum spend, no contract.
- (For comparison, the round-4 pick VoIP.ms: $15.00 cash down as
  deposit, ≈ $4.00/mo steady.)

**Port-in path for (734) 339-2421 → Telnyx, terminal-shaped:**

1. One web sitting (Geoffrey's tap): create Telnyx account, complete
   identity verification, add payment method, load a small balance.
2. In TextNow: Menu → Settings → Account → Transfer Phone Number —
   copy the account number + transfer PIN (round 2).
3. From the Pi terminal, with a Telnyx API key:
   `POST /v2/portability_checks` on +17343392421 → `POST
   /v2/porting_orders` → `POST /v2/documents` (signed LOA + TextNow
   account details) → `PATCH` the order to attach them → `POST
   /v2/porting_orders/{id}/actions/confirm`. Status polls are GETs.
4. Keep TextNow installed and the number active until the FOC date
   Telnyx confirms — never cancel first (round 2's rule).
5. On FOC: the number is live on Telnyx; point the SIP connection at
   the Asterisk, confirm seat 100 rings on 339-2421, then uninstall
   TextNow.

**Runner-up if Telnyx fails the port: VoIP.ms** — the round-4 pick.
Its API also submits ports with document upload (after the one portal
visit to enable API access + IP whitelist), port-in is $0, ~5 business
days, $15 deposit, ≈ $4.00/mo steady. If Telnyx's verification gate or
its LNP desk bounces the TextNow port, VoIP.ms is the next door with
the same number and the same plan.

**Demoted by constraint 2:** SignalWire — cheapest rate card in the
field (≈ $2.71/mo) but its port-in is web-form-only by its own
admission; the one job that matters can't be done from the terminal.
Callcentric — no API, portal for everything, and pricier anyway.

### Round 5 sources

- VoIP.ms API overview (REST/JSON + SOAP, 100+ methods; DIDs
  search/order; LNP "submit porting requests, upload supporting
  documents, and check port status"; API must be enabled in the portal,
  IP-whitelisted): https://wiki.voip.ms/w/index.php?title=API_Overview&oldid=20531
- Telnyx porting docs (full API flow: portability check → draft order
  → fulfill → submit): https://developers.telnyx.com/public/llms/numbers/porting-full.txt
- Telnyx number porting (US/CA port-in $0; "Schedule orders, upload
  documents, and add addresses via API"; worked curl examples):
  https://telnyx.com/products/number-porting
- SignalWire hosted messaging / porting docs ("SignalWire does not
  currently offer an API for porting submissions"; port requests are
  Dashboard-only): https://signalwire.com/docs/platform/messaging/hosted-messaging
  and https://signalwire.com/docs/platform/porting-into-signalwire
- Telnyx pricing (unchanged from round 4):
  https://telnyx.com/pricing/elastic-sip

*Round 5 research only — nothing signed up, deposited, ported, or
contacted. The one web sitting (account + verification + payment
method) is Geoffrey's tap, later. Compiled Dec 29, 2026.*

---

## Round 3 — Dec 29, 2026: the tower-awareness stack (GPS + community APKs)

Geoffrey's ask this round: what stack do we get in place — do the carriers or
the mini tower guys have some kind of "bot" running, can GPS triangulate the
towers, and can his own phone run a community APK stack that helps? Short
version: **the "bot" he is imagining exists — it's the crowdsourced cell
database (OpenCelliD), and the collectors that feed it are free, open-source
APKs on F-Droid.** No carrier gives a small crew tower-side access, ever.
Everything below runs on *his* phone, reading what Android already exposes.

### 1. The community APK stack — three apps, three jobs

| App | What it actually does | Maintained? | F-Droid? |
|---|---|---|---|
| **Tower Collector** (zamojski) | The recorder/contributor. Logs serving + neighbor cells (GSM/UMTS/LTE/CDMA/5G NR) with GPS position, uploads to **OpenCelliD**, BeaconDB, and the @t0stbrot DB; exports CSV/JSON/GPX/KML for personal use. Battery-tuned GPS. MPL-2.0, ad-free | ✅ v3.0.2, updated Oct 2026 | ✅ Yes — `info.zamojski.soft.towercollector` |
| **Network Survey** (christianrowlands / Craxiom) | The surveyor's tool — and the one that talks to his own stack. Records serving **and neighbor** cells with signal detail (RSRP/RSRQ/band), phone state, GNSS, and **call records incl. cell-tower changes**; writes CSV/GeoPackage log files, **or streams live JSON over MQTT to your own broker** (e.g. Mosquitto, TLS + QR setup), or gRPC; can also contribute to OpenCelliD/BeaconDB. Apache-2.0 — squarely in his Apache Friends 2.0 ecosystem. The F-Droid build has **no Firebase/analytics** (the Play build does) | ✅ v2.0 rebuild, updated Dec 23, 2026 | ✅ Yes — `com.craxiom.networksurvey` |
| **CellMapper** (CellMapper Services) | The map. Best-known crowdsourced tower/coverage map — its servers calculate tower positions and sector coverage from uploads, viewable in-app and at cellmapper.net; shows your phone's live line to its serving tower. **But: closed-source, Play Store only, ads/premium tier, some features account-gated** (locating towers on the web map needs an account + 2,000 contributed points) | ✅ Updated Oct 2025 | ❌ No — proprietary |

Honest Android limit applying to all three: an app sees only what Android's
CellInfo API hands it — serving cell + whatever neighbor list the modem
reports, with signal strengths. Neighbor reporting varies by phone/carrier,
and there is **no app-accessible timing or angle data** (see §2).

### 2. Triangulation — the honest truth

- **Nobody triangulates towers from one phone.** Real multilateration
  (OTDOA and friends) is done by the *network*, using measurements from
  several towers at once. That machinery is carrier-side and closed; no
  APK, community or otherwise, gets access to it. What Geoffrey pictured —
  his phone doing GPS-style triangulation *of* the towers — runs the
  other way around in practice:
- **How tower positions actually get "found":** phones running Tower
  Collector / Network Survey / CellMapper record *"I am at this GPS point,
  I hear cell (MCC-MNC-area-cellID) at this strength."* OpenCelliD
  (run by Unwired Labs) processes thousands of those samples per cell and
  **averages them into an estimated position**, published with two honesty
  fields: `range` (uncertainty radius, metres) and `samples` (how many
  measurements back the fix). A cell with 3 samples is a rumour; a cell
  with 3,000 is a location. This averaging *is* the community's
  triangulation — done by the crowd over time, not by one handset in real
  time.
- **Can his phone ask "where is my serving tower, and how far?"** Yes —
  that's a database lookup, not a measurement. Free OpenCelliD account →
  free API token → `GET opencellid.org/cell/get?key=…&mcc&mnc&lac&cellid`
  returns lat/lon + range + samples (free tier: 1,000 lookups/day, CC
  BY-SA 4.0 with attribution). Distance = his GPS position vs. that point.
  **Better for the car:** the whole per-country database is downloadable
  as CSV — pull the US file **once onto the Pi** and lookups work offline,
  mid-dead-zone, with zero per-query anything. (Newer sibling worth
  knowing: **BeaconDB**, the open successor in the space Mozilla Location
  Service vacated when it shut down in 2024 — both collector apps above
  already feed it.)
- **What one phone genuinely cannot do:** measure its true distance to a
  tower (signal strength → distance is a ±hundreds-of-metres guess —
  walls, hills and antenna tilt swamp the math), see towers Android
  doesn't report, or locate anything tower-side. The phone's GPS already
  knows where *the phone* is far better than any cell math ever will —
  towers in this stack are for knowing the **coverage terrain**, not for
  locating him.

### 3. The "mini guys that own a tower" — one short verdict

They exist and they're real businesses — and none of it fits one moving
car. **CBRS private LTE** is the genuine article: free-to-use shared
spectrum (GAA tier, no license fee), your own small cell. But the spectrum
being free is the only free part: a single indoor radio + a year of
software runs ~$10,000 installed, radios alone start ~$1,650, every radio
must register with a Spectrum Access System (SAS fees on top), outdoor
radios need a certified installer — and the result is a tower **bolted to
one fixed site**, which does a moving car office exactly nothing.
**Helium/FreedomFi** was the community version of this idea; it pivoted
away from CBRS to Wi-Fi offload in 2024 and its consumer carrier business
was sold off in 2026 — the "people's tower network" era is over, and what
remains is carrier offload plumbing, not something a crew plugs a car
into. **Verdict: no small-tower route is free, mobile, or relevant here.
Skip it.** The towers he uses stay the carriers'; his edge is *knowing*
them, not owning one.

### 4. How it plugs into his VoIP stack

The point of tower awareness isn't the map — it's feeding the phone
system foresight it can't get from SIP:

- **Pipe:** Network Survey on the phone streams its records by **MQTT
  (over the same WireGuard tunnel the voice rides) to a Mosquitto broker
  on the Canton Pi**. Same records also land as CSV/GeoPackage files on
  the phone as the no-network fallback. Tower Collector runs alongside,
  quietly feeding OpenCelliD/BeaconDB so the public database along *his*
  routes gets better every time he drives them.
- **The Pi's half:** Mosquitto + the downloaded OpenCelliD US database +
  a small log. Every record is GPS-tagged, so the Pi accumulates a
  personal coverage map of where he actually goes — Canton, the
  apartment, his regular roads.
- **What the data is actually for:**
  1. **Dead-zone map of his routes.** RSRP by GPS point, over weeks =
     "this stretch of Michigan Ave / this part of I-275 eats calls."
     Known before the call, not discovered during it.
  2. **Handover early warning.** Network Survey logs serving-cell changes
     and call events together. A serving-cell flip plus falling RSRP is
     the signature of a call about to go bad — over time the log shows
     *which* flips on *which* roads are the killers, so a long call can
     be timed or parked around them.
  3. **Where to park for a call.** The map answers "drive two streets
     over, that lot sits fat in the good sector" — the cheapest call
     quality upgrade that exists.
  4. **Explaining drops after the fact.** A dropped Linphone call at
     3:42 PM + the survey log for 3:42 PM = tower flip, signal cliff, or
     tunnel problem — evidence, not vibes.

### Round 3 sources

- Tower Collector — F-Droid listing (v3.0.2, MPL-2.0, OpenCelliD/BeaconDB
  uploads, CSV/GPX export): https://f-droid.org/packages/info.zamojski.soft.towercollector/
  · repo: https://github.com/zamojski/TowerCollector
- Network Survey — F-Droid listing (serving + neighbor cells, MQTT/gRPC
  streaming, OpenCelliD/BeaconDB contribution, no-Firebase F-Droid build):
  https://f-droid.org/packages/com.craxiom.networksurvey/
  · repo (Apache-2.0): https://github.com/christianrowlands/android-network-survey
- CellMapper — how it works / contribution model (proprietary, Play only):
  https://www.cellmapper.net/First_Time_Startup/en
  · Play listing: https://play.google.com/store/apps/details?id=cellmapper.net.cellmapper&hl=en_AU
- OpenCelliD — how positions are computed (GPS-tagged samples averaged;
  `range`/`samples` fields): https://community.opencellid.org/t/documenting-the-columns-in-the-downloadable-cells-database-csv/186
- OpenCelliD — first API lookup (free key, cell/get, lat/lon response):
  https://docs.opencellid.org/docs/getting-started/first-lookup
  · API terms (1,000 credits/day): https://osinttools.io/apis/opencellid/
- Private 5G/LTE real-world budgets (one CBRS radio ≈ $10k installed;
  GAA free spectrum, SAS fees separate): https://www.private5g.com/learn/private-5g-cost/
- Helium — CBRS→Wi-Fi pivot (2024) and Helium Mobile sale (2026):
  https://en.wikipedia.org/wiki/Helium_Network

*Round 3 research only — nothing installed, signed up, bought, or
contacted. Compiled Dec 29, 2026.*

---

## Round 5 — Dec 29, 2026: F-Droid / Apache Friends 2.0 alignment audit

Geoffrey's ruling: the build sticks to F-Droid lanes, and every APK in the
phone/VoIP stack gets checked against the F-Droid + Apache License 2.0
("Apache Friends 2.0") ecosystem. Every row below was verified against the
app's actual F-Droid package page on Dec 29, 2026 — not from memory.
"Aligned" means both tests pass: **(1) in the official F-Droid repo, and
(2) licensed Apache-2.0.** No phone-side MQTT client app is named anywhere
in rounds 1–3 or TWO-TOUCHES (Network Survey streams MQTT itself; the
broker, Mosquitto, is Pi-side) — nothing to audit there.

| App (role in the stack) | On F-Droid? | License, exactly as F-Droid lists it | Aligned? | Closest F-Droid alternative (license) |
|---|---|---|---|---|
| **Network Survey** `com.craxiom.networksurvey` (cell logger + MQTT streamer) | ✅ Official repo | Apache License 2.0 | ✅ **YES** | — already the lane |
| **Tower Collector** `info.zamojski.soft.towercollector` (OpenCelliD contributor) | ✅ Official repo | Mozilla Public License 2.0 | ❌ License | **Network Survey** (Apache-2.0) — already in the stack; it logs the same cells and also contributes to OpenCelliD/BeaconDB |
| **Linphone** `org.linphone` (SIP seats 100/101/102) | ✅ Official repo | GNU General Public License v3.0 only | ❌ License | **baresip** `com.tutpro.baresip` — official F-Droid, BSD 3-Clause "New". Honest note: **no Apache-2.0 SIP client exists on F-Droid**; baresip is the closest permissive-lane swap |
| **WireGuard** (official app) `com.wireguard.android` (car→Pi tunnel) | ❌ **Not on F-Droid at all** — the page 404s; the developer pulled it from F-Droid over its in-app-update policy. Play Store / wireguard.com APK only | Apache-2.0 (the app itself) — license passes, channel fails | ❌ Channel | **Rethink: DNS + Firewall + VPN** `com.celzero.bravedns` — official F-Droid, Apache License 2.0, connects to WireGuard VPNs. (Runner-up: WG Tunnel — was official F-Droid, removed Oct 2025 at its developer's request, now only in the developer's own third-party F-Droid repo; MIT license) |
| **Tailscale** `com.tailscale.ipn` (tunnel alternative, named in rounds 1–2) | ✅ Official repo | BSD 3-Clause "New" or "Revised" License | ❌ License | Not needed if plain WireGuard-to-Pi is the design (it is — rounds 1–2 make WireGuard primary). Rethink/WireGuard covers Shape B without it |
| **CellMapper** `cellmapper.net.cellmapper` (tower map, round 3) | ❌ Not on F-Droid — closed-source, Play Store only, ads/premium | Proprietary (no open license) | ❌ Both | **Network Survey** (Apache-2.0) for logging + OpenCelliD's web map for viewing — CellMapper was already marked optional in round 3 |
| **Zoom** `us.zoom.videomeetings` (Company Room door, TWO-TOUCHES) | ❌ Not on F-Droid — package page 404s | Proprietary | ❌ Both | **Jitsi Meet** `org.jitsi.meet` — official F-Droid, Apache License 2.0; self-hostable on his own stack (already named as the in-house conference option in round 2) |

**Count: 1 of 7 fully aligned** (Network Survey). **4 of 7 are in the
official F-Droid repo** (Network Survey, Tower Collector, Linphone,
Tailscale) — of those, three miss on license only (MPL-2.0, GPLv3-only,
BSD-3-Clause — all open-source, none of them Apache-2.0). **3 of 7 are
not on F-Droid at all** (WireGuard official app, CellMapper, Zoom).

**Recommended swaps (crew's call, for Geoffrey's Crown):**

1. **Tower Collector → drop it.** Network Survey (Apache-2.0, already
   core) does its whole job — cell logging plus OpenCelliD/BeaconDB
   contribution. One less app, zero capability lost.
2. **WireGuard app → Rethink** (official F-Droid, Apache-2.0) as the
   phone-side tunnel client for the car→Pi WireGuard design.
3. **CellMapper → drop it** (already optional in round 3; Network
   Survey + OpenCelliD web map cover it).
4. **Zoom → Jitsi Meet** (official F-Droid, Apache-2.0) as the aligned
   Company Room; Zoom stays only as an outside door other people join
   from, not as part of his stack.
5. **Linphone → trial baresip** (official F-Droid, BSD-3-Clause) for
   the seats. If the seats misbehave, Linphone stays as a *named GPL
   exception* — the same status the PBX core (Asterisk/PJSIP, GPLv2)
   already holds per round 2. There is no Apache-2.0 SIP client on
   F-Droid to swap to; that shelf is empty.
6. **Tailscale → leave out of the phone stack.** BSD-3 on official
   F-Droid, but the design doesn't need it once WireGuard runs through
   Rethink.

After swaps 1–4 and 6, the phone stack is: **Network Survey + baresip
(or Linphone-as-exception) + Rethink + Jitsi Meet** — every one of them
in the official F-Droid repo, and all but the SIP seat Apache-2.0.

### Round 5 sources (F-Droid package pages, checked Dec 29, 2026)

- Network Survey — official F-Droid, Apache License 2.0:
  https://f-droid.org/packages/com.craxiom.networksurvey/
- Tower Collector — official F-Droid, Mozilla Public License 2.0:
  https://f-droid.org/packages/info.zamojski.soft.towercollector/
- Linphone — official F-Droid, GNU General Public License v3.0 only:
  https://f-droid.org/packages/org.linphone/
- baresip — official F-Droid, BSD 3-Clause "New":
  https://f-droid.org/packages/com.tutpro.baresip/
- WireGuard official app — no F-Droid package page (404); developer
  withdrawal over in-app updates: https://gitlab.com/fdroid/fdroiddata/-/issues/3110
- Rethink — official F-Droid, Apache License 2.0, WireGuard support:
  https://f-droid.org/packages/com.celzero.bravedns/
- WG Tunnel — removed from official F-Droid at developer request
  (F-Droid TWIF, Oct 24, 2025); now in the developer's own repo:
  https://f-droid.org/2025/10/24/twif.html ·
  https://github.com/wgtunnel/fdroid
- Tailscale — official F-Droid, BSD 3-Clause "New" or "Revised":
  https://f-droid.org/packages/com.tailscale.ipn/
- CellMapper — closed-source, Google Play only:
  https://play.google.com/store/apps/details?id=cellmapper.net.cellmapper
- Zoom — no F-Droid package page (404 for `us.zoom.videomeetings`)
- Jitsi Meet — official F-Droid, Apache License 2.0:
  https://f-droid.org/packages/org.jitsi.meet/

*Round 5 research only — nothing installed, downloaded, signed up, or
contacted. Compiled Dec 29, 2026.*

---

## Round 6 — Dec 29, 2026: BUILD — the stack is staged

Geoffrey's order: **"Just get it done."** No more options. The aligned
stack from rounds 1–5 is now staged in this workspace, from the
terminal, F-Droid/GitHub lanes only. What follows is what physically
exists on disk — and, plainly, what still waits on his hands.

### Staged: the APK lane (`apk-lane/`)

Four APKs downloaded from the **official F-Droid repo**
(`f-droid.org/repo/`), each SHA-256 **verified against the repo index
metadata** (`index-v2.json`, fetched today). All four match, sizes too:

| App | Package | Version | License | Hash |
|---|---|---|---|---|
| Network Survey | `com.craxiom.networksurvey` | 2.2 (122004) | Apache-2.0 | ✅ verified |
| Rethink | `com.celzero.bravedns` | v0.5.8 (709) | Apache-2.0 | ✅ verified |
| Jitsi Meet | `org.jitsi.meet` | 26.5.0 (26050004) | Apache-2.0 | ✅ verified |
| baresip | `com.tutpro.baresip` | 96.1.7 (609) | BSD-3-Clause | ✅ verified |

Full hashes, source URLs, and byte counts: `apk-lane/MANIFEST.md`.
Install commands (F-Droid client first, then the four, in order):
`apk-lane/INSTALL-PHONE.md`.

### Staged: host install (`host-install-ubuntu.sh`)

Idempotent bash for the Pi desktop — **Ubuntu with Cinnamon/MATE**
(his correction; not Debian, not Pi OS). apt lane for the system
services (Asterisk + PJSIP, Mosquitto, WireGuard tools), npm lane
checked first for tooling per his package-channel order (nothing in
the host core lives on npm; the script says so). OpenCelliD US
database step included and **self-skipping** when no token is set —
the script creates no accounts, requires no tokens, writes no
secrets. It was NOT run against any host; the Pi is not reachable
from here. It runs in the Pi two-touches flow.

### Staged: hand-written YAML configs (`config/`)

Written directly, no generators, secrets as vault placeholders only:

- `config/asterisk-pjsip.yaml` — Telnyx trunk (registration, TLS,
  300 s expiry for CGNAT) + the legacy Linphone lane + seats.
- `config/wireguard-peers.yaml` — hub (Pi, 10.66.0.1) + car-phone
  peer (10.66.0.2, keepalive 25); key placeholders, keys are
  generated per-device at deploy.
- `config/provisioning.yaml` — the seat map: **100 Geoffrey ·
  101 Lum · 102 Nicole · 900 Film door**, the phone app list, and
  the number's path (TextNow → Telnyx → Asterisk → seat 100).

All three parse as valid YAML (checked).

### Staged: the Telnyx port, ready to fire (`telnyx-port.sh`)

Geoffrey asked whether we could just log in to what we already have
and transfer the number. **Plain answer: no — there is no Telnyx
account to log in to.** Creating one needs his identity verification
and payment method; that is his tap by his own doctrine, and nothing
here creates an account, fakes a login, or submits a port.

Instead the entire port is staged as one guarded terminal script:
portability check → porting order → LOA upload → attach → confirm,
all `curl` against `api.telnyx.com/v2`, credentials as environment
placeholders. `./telnyx-port.sh check` is read-only; `fire` refuses
to run unless `TELNYX_API_KEY`, `TEXTNOW_ACCOUNT_NUMBER`,
`TEXTNOW_TRANSFER_PIN`, and `LOA_PDF` are all set. The moment his
API key exists, the port runs in one go.

### Staged: the one-sitting block (`CUT-AND-PASTE-PROVISIONING.md`)

Everything Geoffrey pastes in one sitting, in order: Telnyx signup
fields (his tap), the TextNow transfer screen path with blanks for
the account number + PIN he reads off, the API-key paste point, the
one command that fires the port script, the APK install block, and
the Pi host-install command.

### The final stack, one list

- **Phone:** F-Droid → Rethink (WireGuard) + Network Survey (towers,
  MQTT) + baresip (seat 100) + Jitsi Meet (Company Room)
- **Home base (Pi, Ubuntu):** Asterisk/PJSIP + Mosquitto + WireGuard
  hub + OpenCelliD US DB (optional, token-gated)
- **Provider:** Telnyx — DID + trunk, API-driven, ≈ $3.32/mo
- **Number:** (734) 339-2421, TextNow → Telnyx port, staged not fired

### Remaining human steps — these, and nothing else

1. **Telnyx one web sitting** (Geoffrey): account + identity
   verification + payment method + API key. His tap; no way around
   it exists at any provider.
2. **TextNow transfer screen** (Geoffrey): read the account number +
   transfer PIN off Menu → Settings → Account → Transfer Phone
   Number. Keep TextNow installed until the port completes.
3. **Phone in hand** (USB/adb): the APK install block in
   `apk-lane/INSTALL-PHONE.md`. Cannot happen from this terminal.
4. **Pi in reach**: run `host-install-ubuntu.sh`, then the existing
   `deploy/` two-touches ladder.

*Round 6 build — APKs downloaded and hash-verified; scripts and
configs written and syntax-checked. Nothing signed up, deposited,
ported, purchased, installed on any device, or pushed anywhere.
Compiled Dec 29, 2026.*
