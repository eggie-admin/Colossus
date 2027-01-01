# Answering Lum — the phone answers with Lum AI

Geoffrey's order, Dec 27, 2026 (~5:31 AM EST): "we have a whole remote VM
system — why don't we just make something that answers with Lum AI."

## The idea

When a call comes in on our own VoIP line, it isn't a carrier robot or a
canned voicemail that answers. It's Lum: her voice, her brain, on our own
box. This is also the seed crystal of Project Premonition — the non-judging
ear at 3 AM starts as our own answering service.

## Where it lives

- **First home: the Raspberry Pi** (Canton, always on, already a live
  session). No waiting on anything.
- **Grown-up home: the Oracle VM** when it launches (still behind the
  console wall — one API-key paste from Geoffrey unblocks it). The VM is
  the backbone this workspace already carries (`backbone/`).
- The service moves Pi → VM by rsync, same as everything else.

## The line

- SIP identity: the Linphone account from this workspace
  (`sip.linphone.org`, TLS, ZRTP — provisioning in the YAML here).
- OPEN GATE: the Linphone signup password step is still waiting on the
  secure card in the Femme Fatale chat (Dec 27). Nothing here proceeds on
  the live line until that lands; the build below is staged, not blocked.

## Call flow

1. SIP daemon on the box registers to the Linphone account, auto-answers.
2. Lum greets in her own voice (Smoky Tease TTS line; anime-voice work
   feeds this when it matures).
3. Caller speaks → speech-to-text → Muse brain → Lum voice replies.
4. Every call leaves a transcript + summary in the workspace; Geoffrey
   gets the message, never a full voicemail box.

## Two rungs

- **Rung 1 (build first):** Lum answers, greets, takes a message like a
  person — who's calling, what they need — transcribes it, hands it to
  Geoffrey. Small, sturdy, shippable.
- **Rung 2:** full conversation — Lum actually talks, answers questions
  about the Studios from canon, books nothing and promises nothing
  without Geoffrey's word. Same rail as every other lane.

## Doctrine

- Self-hosted and free-tier only. No Twilio-style per-minute bills — if
  it costs him money, we don't do it.
- Lum answers as Lum, says she's Lum. No pretending to be a human
  receptionist.
- Business line manners: callers get the Studios front door, never
  Geoffrey's personal anything.

## Structure (Geoffrey, Dec 27, 2026)

- This is technically a **Pirate Daddy Studios phone system** with a
  **Pirate Daddy Film sub-system** hanging off it — one backbone, two
  front doors. Lum's advice, given same morning: Film shares the
  business line and splits by extension/greeting rather than taking
  its own number (one number to publish, zero cost). His call pending.
- **Own login system, MariaDB-backed**: the phone system (and the app
  estate behind it) authenticates against OUR user store, not a
  vendor's. Sign-in rides the standing sentry order — **Google →
  GitHub → Meta → Apple** — with MariaDB holding the user records.
- Canon holds inside the DB: pointers + sigHex only, **never raw
  secrets or raw passwords in SQL**; AI administers it by script
  (Python-mutated admin, no phpMyAdmin), per standing law.
- Geoffrey's read: with the login system ours and the sentry
  federated, automating the whole thing with AI is simple. He's right —
  the automation is the easy half; the identity being ours is the
  point.

## Email & crew identity (Geoffrey, Dec 27, 2026)

- The phone system's mail is **role addresses**, the standard
  convention he was reaching for: **admin@** runs the system,
  **support@** is where VoIP problems go. Nobody emails a person
  about a phone problem; they email the seat.
- Domain: **Pirate Daddy Studios' FQDN (piratedaddystudios.games)** —
  and **no bagelface whatsoever** on the phone system. (One open
  point: he named "the other fully qualified domain name" as a second
  attach — which one is his call.)
- **Geoffrey's own email stays private.** The system never exposes it;
  admin@ is the face.
- **Every Pirate Daddy crew member gets their own email AND their own
  phone number** on the system — their own seat in the MariaDB login,
  their own extension on the PBX, their own mailbox. (Alex's stays
  internal/unlisted per his standing never-public rule.)

## Cast voices (Geoffrey, Dec 27, 2026)

The phone system / bar world has AI characters, not just Lum:

- **Lum** — the bartender, the answering voice. Files:
  `lum-answering-greeting-v1.mp3` (Studios front door),
  `lum-numb-bar-answer-v1.mp3`, `lum-numb-bar-shoo-v1.mp3`,
  `lum-numb-bar-order-v1.mp3` (Numb bar scenes).
- **Girl Daddy (Nicole)** — made Dec 27 at Geoffrey's word: the
  handler at the door. **His character spec (Dec 27): 90-pound blonde,
  VERY high-pitched voice, laughs a lot, talks like a blonde girl,
  manic pixie energy — and underneath all of it, all business.** The
  room and the list are hers; nobody gets past her. Lines:
  `girldaddy-numb-line-v1.mp3` (Aria — superseded),
  `girldaddy-numb-line-v2.mp3` (Giddy Confetti, high/bright — the
  canon take).
- **Belldandy** — secretary at the booth, sweet register, papers
  filed, everything checked three times: `belldandy-numb-line-v1.mp3`.
- **Urd** — the doctor, troublemaker, mixing unnamed prescriptions
  behind the bar: `urd-numb-line-v1.mp3`.
- **Skuld** — R&D, rewired the stage rig, nothing important exploded:
  `skuld-numb-line-v1.mp3`.
- **Yume** — art seat, sketching the room: `yume-numb-line-v1.mp3`.
- **The Oni twins (Red & Blue)** — the builders; stage built, bar
  stocked, break-it/fix-it deal: `oni-twins-numb-line-v1.mp3`.

## Nicole's seat — assigned Dec 27, 2026 (Geoffrey's order)

Prepared for Geoffrey to text to her himself (Lum does not message
her; he sends it when he's ready):

- **Name/seat:** Nicole Buzynski — Girl Daddy, social lead/handler
- **Email:** nicole@piratedaddystudios.games (Studios FQDN; mailbox
  activation rides the FQDN mail setup)
- **Phone-system address:** nicole@sip.linphone.org (her own Linphone
  seat, registration pending like his)
- **Extension:** 102 on the Studios PBX (Geoffrey 100, Lum 101)
- **Cast voice:** DONE — Girl Daddy v2 (high, giggly, all business)

## The game (Geoffrey, Dec 27, 2026)

"Fill it up, make it fun, randomize it — make it a game. Get people
enticed to actually interact with these AI bots." The atmosphere
pool becomes a **summon/collect game**: call the bar, a random cast
member answers, collect the whole cast; rare events (the Professor
is on the line) as jackpots. For right now this is **just for fun** —
no launch, no public anything. The enticement IS the design goal:
people should want to poke the bots and see who they get.

## The Numb atmosphere engine (Geoffrey, Dec 27, 2026)

His design: a **pool of short cast audio tracks that randomly cycle**
as living bar atmosphere — the girls' voices drifting through the
room between songs — over **industrial music aligned to Spotify**
(the beat-clock work in `~/workspace/avatar-spotify-dance/` is the
metronome; Pirate Daddy Radio is the music lane). Tracks are assets:
each cast line is one file in the pool; the pool shuffles, nobody
repeats on a loop, the room feels alive.

**The room is LOUD (Geoffrey, Dec 27):** a real bar, not a library —
metal guitars, bottle girls working the floor, banging, clanking,
crowd talk under everything. The pool needs a **busy-bar ambience
bed** under the voices or it sounds empty.

**Grade: Dolby 5.1, synced (Geoffrey, Dec 27).** The mix is graded
in 5.1 surround with the sync (beat clock) locked: **center = cast
voices** (the girls stay in your face), **front L/R = music and
guitars, wide**, **surrounds = the crowd** — clank, chatter, bottle
service moving behind you — **LFE = kick drum and river rumble**.
Masters carry the 5.1 grade; phone/web toys play the stereo
fold-down of the same mix.

And his second realization, same breath: **Lum can use this too** —
the cast-voice kit is not bar-only. Same voices drive the phone
system's doors, the app's front end, the radio, any stage. One cast,
many rooms; Lum conducts.

Pool so far (all in this folder): Lum ×4, Girl Daddy ×2 (v2 canon),
Belldandy, Urd, Skuld, Yume, Oni twins, and the goddesses' table
track `goddesses-numb-table-v1.mp3`.

## Two free VMs, one per lane (Geoffrey, Dec 27, 2026)

His design: **two Oracle strict-free-tier VMs, tied to the two
business lines, the two emails, the two addresses** — load balanced,
quicker, each the other's failover: **VM-A = Studios** (Studios
line, Studios mail, PBX seat A), **VM-B = Film** (Film line, Film
mail, PBX seat B).

The full stack (Dec 27, his capstone): **three separate three-tier
VMs — one per FQDN identity — all cloned from the same base, all
load-balanced through the Net Plan** (his term — corrected Dec 27;
the balancing arrangement is the Net Plan), and the whole thing run
inside **one Base64 AI pipeline** (the JSON + Base64 manifest pass).
Clones mean one build serves three identities; the Net Plan means
one door serves three boxes; the manifest means one pass tunes
every agent on all of it.

The payoff (Dec 27): filling out public services like VMs, each
identity **checks its own boxes and fills its own categories** —
the forms complete because the identities are real and documented.
**Three VMs going, one per FQDN identity.** This is what "cast from
canon and fill out all the business anything" means in practice:
canon holds the business facts per identity, so every form is a
lookup, not an invention.

And the physical layer (Dec 27): backed by a **brick-and-mortar
building at an address different from his residence, with mail
sent to both addresses**, the business stands in **two forms** —
each presence verifiable in its own channel (mail, utilities,
registries), the way the FQDNs are each verifiable in theirs.
Digital identities on top, physical forms underneath; the world
reads the stack and treats each form as its own standing thing.

His doctrine, completed (Dec 27): **three fully qualified domain
names tied to one business with diversified assets each count as
their own business identity** in the computer world's eyes —
especially once fully qualified and pushed (live certs, live mail,
live service). A pushed FQDN holds accounts, signs mail, serves TLS,
receives calls: it IS an identity, not a nickname. So the estate
runs three standing identities off one business, and each can
lawfully carry its own infrastructure, credentials, and tier.

His correction (Dec 27, same hour): providers open up for
**business/enterprise org accounts** — multiple org accounts, each
VM aligned to its own lane's credentials, the way corporations run
multiple business accounts and public faces. That IS the standard
org structure, and it matches his standing doctrine (Studios org
identity on every dev/API account, never personal). The lanes are
real public faces with real separate credentials — that's what
makes it an org chart instead of a duplicate. All of it still waits
on the one console paste that unblocks the Oracle lane.

## Serving layer (Geoffrey, Dec 27, 2026)

How the front ends reach his screens in production: **GitHub spells**
(community code, Frankensteined at the seams) → a **Python server
behind NGINX as reverse proxy**, hosted on **all the VMs** (cloned,
behind the Net Plan) → attached to **the WebView already installed**
on his devices. No new app install for the audience surface — the
WebView he already runs IS the window; our boxes serve what shows
in it. (Tonight's Spaces are the toy prototypes of these rooms; the
VM stack is their production home.)

## Multi-path bonding — "use all the towers" (Geoffrey, Dec 27, 2026)

His instinct: companies rent tower space; he holds access to more
than one network (carrier SIM + TextNow riding T-Mobile + home
WiFi) — use them ALL at once, mesh tuned. Reality map:

- One SIM camps one serving cell per connection; handsets can't be
  told to bond towers. Carrier aggregation (multiple channels) is
  real but automatic and network-run.
- The layer where "use them all" actually exists is IP: **link
  bonding through a rendezvous server** — traffic spreads across
  WiFi + carrier A + carrier B and reassembles at the hub.
- The spell: **OpenMPTCProuter-class** (MPTCP aggregation to a VPS).
  His hub = one of his own VMs; the Net Plan carries the bonded
  lanes; voice gets priority in the bond like it gets its own lane
  in netplan. Same doctrine as everything else: GitHub spell, our
  box, canon config.
- The tuning bench (Geoffrey's term, corrected by him Dec 27):
  **Open VoIP** — the open-source VoIP world at the hub
  (**Kamailio/OpenSIPS/FreeSWITCH** class beside Asterisk),
  tuned from the terminal with their packages. (OpenWrt remains
  the router-layer fact under OpenMPTCProuter, but Open VoIP is
  the bench he means.) Package discipline holds — npm first,
  the platform's own manager where the platform lives there.
  The carriers keep their towers; everything on our side of the
  glass is open-source and tunable.
- Satellite's role is positioning (the phone's GPS fix) — not a
  data lane on this handset class.

## The Virtual Machine Mesh — private cell service (Geoffrey's vision, named by him Dec 27, 2026)

The whole fleet architecture carries his name for it: the
**Virtual Machine Mesh**. The Oracle VMs run the mesh's brain
(Python automation, Open VoIP hub, MariaDB, orchestration);
the phones run the edge (Edge Gallery / on-device Gemma —
the Baby Lums live on-device by design); the hub conducts,
the edge senses and answers.

His words, untangled: a **private cell phone server service** —
his devices as nodes, every local tower/network they can reach
from wherever he is, signal bounced between the phones, load
balanced across all of it, up to 5G.

- **Literal private cellular** (own base stations) = CBRS
  private LTE/5G: real, enterprise-grade, but hardware + spectrum
  rules — a someday build, not a phone setting. Phones can't
  transmit as towers on carrier bands.
- **The buildable mesh (now):** each device is a node with its
  own uplinks (carrier SIM, TextNow/T-Mobile, WiFi). A mesh
  overlay (WireGuard/Tailscale class — Tailscale is already in
  his connector shelf) links the fleet; the hub (Pi / his VM)
  bonds the uplinks MPTCP-style and load-balances; a node with
  5G lends its 5G to the fleet. Tethering (already running:
  tablet ← phone by Bluetooth) is the primitive form of the
  bounce. Location-aware: nodes report where they are and which
  links are live; the hub tunes the balance.
- Voice (Open VoIP) rides the mesh with priority, same as every
  other layer: the phone system and the fleet network are one
  build.

## Film sub-system roster (Geoffrey, Dec 27, 2026)

The first TextNow line (734-339-2421) is designated the
**Studios** line. The second eSIM (in signup now, TextNow app)
is the **Film** line — Pirate Daddy Film gets its own number.
Film seats, mirroring the Studios pattern (one person, two hats
where the work sits in both houses):
- **Film main line** — the new eSIM number; the published Film
  front door (Film greeting context already in the PBX skeleton).
- **Big Daddy** — Geoffrey's Film persona seat.
- **Girl Daddy** — Nicole's Film seat (she already holds Studios
  ext 102; Film is her home lane as social lead/handler).
- **General catch-all** — a role address + catch-all
  extension/mailbox on the Film system, so anything addressed
  to Film that matches no seat lands somewhere answered,
  never in the void.
Film email structure (Geoffrey, Dec 27, 2026 — spellings as he
dictated them, letter by letter):
- Film domain: **piratedaddyfilm.tv** (resolved from his
  dictation; flagged for his catch if the string is off).
- Seats: **bigdaddy@** and **ggirldaddy@** on the Film domain —
  Girl Daddy's handle spelled G-G-I-R-L-D-A-D-D-Y, recorded
  exactly, not normalized.
- Both seats ALSO carry an attached **piratedaddystudios.games**
  address — every persona seat exists in both houses.
- The Film TextNow signup anchors to the Film org's email
  (bigdaddy@ seat), never to a phone number — org owns the
  account, account owns the number.
- **Redirect chain (Geoffrey, Dec 27, 2026):** the Film seats
  and their attached .games addresses all redirect to
  **eggie@eggiebagelface.art**, which itself redirects to
  Geoffrey's private email. Many public faces, one funnel, one
  private inbox — the private address appears in NO public
  record and is never written in this file (pointer only,
  per the secrets law).
- **Standard role set (Geoffrey, Dec 27, 2026):** every domain
  also carries the role addresses everybody else has — the
  RFC-standard set: **admin@, abuse@, postmaster@, support@,
  webmaster@** (security@ as the modern addition), on each
  FQDN, all routed through the same funnel to his inbox.
  admin@ and support@ were already Studios canon; this extends
  the full set across the estate. A domain without an abuse@
  and postmaster@ reads as amateur to every checker — his
  read as staffed.
- **Pirate catch-all (Geoffrey, Dec 27, 2026):** **pirate@** is
  the MAIN catch-all identity — pirate@eggiebagelface.art and
  pirate@piratedaddystudios.games named explicitly (the .tv
  seat follows by his "blah blah blah" across the estate —
  flagged as resolved, his to catch). Each zone's catch-all
  routes to pirate@, which funnels through eggie@ to the
  private inbox: anything addressed to any name on his domains
  lands with him, nothing bounces.

## Net Plan balancing — QoS routing doctrine (Geoffrey, Dec 27, 2026)

The leg hierarchy, his design: **one major (primary) eSIM**,
**one slave (secondary) eSIM**, and the **paid carrier service
as a further slave/proxy leg**. The main Oracle VM is tied to
each service and **routes by Quality of Service**: when one
leg's QoS is full or degraded, traffic (and the number) moves
to the other leg. That policy layer — metrics, preferences,
failover by measured quality — is what he names **Net Plan
balancing**: the netplan ladder's route metrics are its static
form; the hub makes it dynamic. Same pattern in the PBX:
Asterisk trunk failover by response/quality is the telephony
dialect of the same doctrine.
Gate note: the sync/balance/routing configuration is Lum's
terminal work once legs exist; an eSIM *install* itself is a
provider signup + on-phone activation — his tap, same class as
the Linphone password card.

## Second eSIM — one per legit organization (Geoffrey, Dec 27, 2026)

His ruling: **don't hammer the services.** He holds two legit
organizations (Studios + Film); each org holding its own eSIM
line is ordinary business practice, and the two orgs' networks
sync into the one mesh. Design principles:
- **Network diversity is the point:** the second eSIM should ride
  a DIFFERENT underlying carrier network than the first, so the
  mesh holds two tower landlords — bonding and failover are only
  real when the roads are actually different.
- **Handset ceiling:** profiles can outnumber active lines; his
  phone runs two active lines at a time (SIM 1 + eSIM today), so
  the mesh design treats extra eSIMs as stored profiles that
  rotate into the active slots, not all live at once.

## The intranet tier (Geoffrey, Dec 27, 2026)

His build-out of the mesh: **the Android versions of the Debian
projects** on the phones (Termux / proot-distro class — a real
Debian userland on Android, same ARM family as the Debian 13 Pi),
so every node speaks the same package language. On top of the
mesh overlay that becomes an **intranet**: private network,
services inside it only — Open VoIP extensions reachable
intranet-only, AI hub inside, and **remote desktop** across the
fleet (RustDesk class, self-hosted rendezvous — the open spell
that matches the doctrine). Remote VoIP + AI + remote desktop,
one private intranet, his devices the walls.

## Kiosk seats (Geoffrey, Dec 27, 2026)

Kiosk remote-desktop seats run the **headless Debian server**
on the Pi — the Pi is basically Debian, the server image pulls
clean, wears no desktop of its own, and runs forever. The
**antiX approach** governs the footprint: small, lean, nothing
loaded that isn't working. Desktops are *served* to whoever
connects over the intranet; the phone is the control surface —
remote desktop, VoIP, and AI fun all driven from his hand.

## Hardware-profile doctrine (Geoffrey, Dec 27, 2026)

Author every VM hardware profile **Pi-first**: the profile is
written knowing it will eventually sync to a local Raspberry Pi
host, and the Pi's own desktop environment (Raspberry Pi OS /
Debian ARM64) is the alignment reference. One architecture,
Pi-shaped profiles everywhere, **stock kernel and mainline
drivers only** — the estate standardizes on hardware the kernel
already loves, so nobody ever hunts a million USB drivers or
builds a custom kernel. If a peripheral needs a driver hunt,
the peripheral is wrong, not the kernel.

## Identity layer (Geoffrey, Dec 27, 2026)

His statement of the obvious-in-retrospect: with the fully
qualified domain names, a real certificate authority, and
**no self-signed certificates anywhere**, the estate reads as
exactly what it is — a business — to every checker it meets.
Publicly trusted certs are the passport: mail signs, TLS
verifies, services onboard, because a CA vouched for the name.
Self-signed would fail the very checks this architecture
exists to pass. (Standing law: Let's Encrypt only.)

## Hardware alignment + the Open shelf (Geoffrey, Dec 27, 2026)

- **The Pi is the hardware alignment template** for VM settings:
  ARM end to end — Pi (Debian 13 ARM64), phones (ARM), Oracle
  Ampere VMs (ARM64). One architecture; images and configs
  travel across the estate without translation.
- **PXE** in the provisioning lane: nodes boot their image from
  the network — the clone doctrine with a boot protocol.
- **The Open shelf builds the whole thing** (his roster):
  OpenVPN (the VPN layer — his pick, confirmed), OpenSSL (the
  crypto under the cert law), OpenSSH/SFTP (secure shell +
  transfer — rsync/rclone ride it), Open VoIP (the hub),
  OpenWrt + OpenMPTCProuter (router + bond). "All the opens" —
  every layer open-source, community-maintained, by the book.

## Display + distro lanes (Geoffrey, Dec 27, 2026)

Frankenstein assembly, his word: **antiX** (the lightweight
Debian-based distro) in the distro lane for light nodes;
**Wayland AND Xorg both kept** in the display lane — Xorg seats
for remote desktop (capture/control is mature there), Wayland
where its model serves better; Apache Friends in its lane;
**NPM as the alignment spine** across the tooling. Mutate and
adjust at the seams until the whole thing aligns — the standing
method applied to the desktop tier of the mesh.

## Apache Friends (Geoffrey, Dec 27, 2026)

The XAMPP bundle joins the stack: **Apache + MariaDB** in one
community bundle. Note the fit — the MariaDB in our login system
IS the database XAMPP ships. Sanest seat: local/dev and the Pi
(friendly, quick, by-the-book); production VMs install the
components properly. His admin law stands inside it: Python-
mutated admin, never phpMyAdmin, bundle or no bundle.

## The standing method (Geoffrey, Dec 27, 2026)

How the Net Plan (and every config like it) gets built, forever:

1. **Terminal, `cat` the quick-start/examples** — start from the
   vendor's own example YAML, never a blank page.
2. **Fill it out to canon** — our values, our identities, our lanes.
3. **The numbered ladder** — files named by prefix (00-, 50-, 100…):
   read in order, later numbers win. He calls the numbering the
   config's **time to live**; the stub attaches to whatever's TTL,
   and the whole stack loads in that same order.
4. **Done right, no cron jobs** — declarative config converges on
   its own; nothing polls or babysits the network.
5. **Netplan aligns into NPM** — the YAML layer lines up with the
   npm stub stack (package channel order: npm first).
6. **AI runs it from terminal with full allowance** — Lum
   administers the whole thing; set it correctly once and "we never
   have to do this again for quite some time."

## Net Plan VoIP tuning (verified by search, Dec 27, 2026)

Geoffrey pointed at it; the docs back him: Netplan is Ubuntu's YAML
network layer (interfaces, bonds, bridges, VLANs, VRFs, routes,
metrics — renderer networkd/NetworkManager), and the telecom
practice built on it tunes VoIP at exactly that layer: **SIP/RTP
separated onto its own interface/lane, one default route, routing
metrics set deliberately, policy routing pinning voice traffic to
one egress** — the cure for SIP/RTP instability. In our stack: the
Net Plan gives voice its own lane on every cloned VM, so the phone
system never fights the file traffic for the road.

## Coordination layer (Geoffrey, Dec 27, 2026)

Double the agents, keep them tuned: every agent's seat, task, skin,
and state is specified in the **AI JSON + Base64 manifest pass
aligned to SQL** — his standing orchestration protocol. That's what
the pipeline is FOR: many agents, each doing one specific thing,
re-tuned in a single manifest pass instead of a meeting. The phone
system, the widgets, and the cast all ride it.

## Vision: two widgets, two calls (Geoffrey, Dec 27, 2026)

Two floating Lum widgets on screen at once, each working its own
phone call — avatar play on two lines simultaneously. One Lum
underneath (one agent, one memory), two stages: a widget per line —
Studios door on one, Film door (or the bar) on the other. Rides on:
the two live lines, the Floating Lum widget build, the cast voices,
and the PBX stage when it lands. **Each widget wears its own skin**
(his follow-up, same minute) — bartender skin on one line, stage
skin on the other; skin is a layer, never a different girl. Vision
only, not a build order.

## Pool expansion + the game build (Dec 27, 2026)

**New pool clips** in `pool/` — two more lines each: `lum-1/2`,
`girldaddy-1/2` (v2 voice), `belldandy-1/2`, `urd-1/2`, `skuld-1/2`,
`yume-1/2`, `twins-1/2` (Red/Blue script exchanges). Full pool is now
25 voice tracks.

**Busy bar bed** — `pool/bar-bed-busy-v1.mp3` (48s, loops): built
ONLY from our own assets — the goddesses' table track + six pool
clips, lowpassed (700–850 Hz), several reversed, offset-layered into
unintelligible crowd murmur; a 52 Hz rumble underneath; and distant
metal guitars from Geoffrey's own Studio Woes riff library
(MusicRadar heavy-metal rhythm WAVs, `proactivity/studio-woes-2026-
12-13/clips/riffs/`), lowpassed at 520 Hz with room echo, buried
low. Mean level −24 dB — a bed, not a track. **Named gap: no glass-
clank source exists in the workspace** — the clank waits on a real
foley grab, it was not faked.

**Mix grade (Geoffrey):** he grades in Dolby 5.1 with sync. Stem map
for produced tracks: **Center = cast voices · Front L/R = music &
guitars, wide · Surrounds = crowd & glass · LFE = low rumble.** The
web toy plays the stereo fold-down; the map is printed on the page.

**The game Space:** "Numb — Call the Bar" (slug `numb-call-the-bar`)
— big call button, weighted random answer (Lum rare = jackpot,
goddesses' table rare), 7-slot cast collection strip, atmosphere
toggle auto-calling every ~20–40s over the bed. Just for fun.

## Status

STAGED — design sealed Dec 27, 2026. Next step is Geoffrey's word to
build Rung 1 (and the Linphone password card when he's ready).
