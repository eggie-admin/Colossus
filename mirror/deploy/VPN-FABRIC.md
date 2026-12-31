# VPN Fabric — the final spell

*Ruled by the Professor, Wed Dec 30, 2026 ~23:34 EST. Companion to
[`ONE-LANE-RUNBOOK.md`](ONE-LANE-RUNBOOK.md) (the lane) and
[`HEADLESS-SPELLS.md`](HEADLESS-SPELLS.md) (the daemons). Proof:
[`proof-2026-12-30-vpn-fabric.md`](../../proofs/proof-2026-12-30-vpn-fabric.md).
Nothing is installed, no router is touched, no Cloudflare configuration
is touched — this note stages the ruling; the fabric is built when a
node stands.*

## The ruling

**"The final spell — we're just going to do this all VPN."**

- **No ports are opened on the home router.** He has a Verizon Wi-Fi
  router and he *could* open ports on it; he does not want to, and
  that settles it. The router stays shut. No service in this package
  may ask for a router port-forward, ever — a design that needs one
  is a design to redo, not a hole to drill.
- **The service-mesh interconnect is VPN-only.** Node-to-node and
  device-to-node reach rides the VPN fabric. Aligned services bind
  **inside** the VPN and are reached through it; they do not face
  the internet. The open VoIP rides it first among them: Asterisk
  and the phones (Linphone on his devices) speak SIP/RTP inside the
  fabric — no SIP ports on the router, no PBX on the public net.
- **Only the open stuff.** His word for the edge fabric is **WARP**;
  the implementations are the open ones — **WireGuard / OpenVPN
  class**, under **our own keys**, on our own endpoints. (Tailscale,
  already named in the runbook as a road into the lane, is a member
  of this family; its join stays his approval, unchanged.)
- **All of it lines to the package body.** The mesh is Hydra and
  Apache Friends 2.0 is the package body (canon) — the fabric is the
  connective tissue of that body, not a separate product bolted on.

## The fabric shape

- **Edge overlay + open-protocol tunnels.** Devices and nodes join
  an overlay at the edge (the shape he named WARP for); node-to-node
  links are WireGuard/OpenVPN-class tunnels under our own keys.
- **Services bind inside the VPN.** Service-to-service traffic and
  all management reach travel the fabric. A service that only the
  mesh should reach binds a fabric address (or loopback behind a
  fabric-reached proxy), never a public one.
- **Management prefers the VPN.** The `admin.` (Webmin) path in
  particular should be reached **over the VPN** as the preferred
  road; the NGINX-gated public vhost remains as staged (source range
  + basic auth), but the fabric is the front door for management,
  and the public door is the fallback, not the habit.
- **NGINX public surfaces are unchanged.** The lane's public web
  faces — the apex showcase and the gated vhosts as designed in
  `nginx-lane.conf.template` — stay exactly as designed. The VPN
  governs what was never public: interconnect and management. The
  ruling moves the *roads between* services onto the fabric; it does
  not redesign the *faces*.

## Addressing — aligned, not duplicated

The fabric's home range is the addressing already staged for the
cluster: **`10.77.0.0/24`** — master `10.77.0.10`, workers
`10.77.0.21+`, keepalived VIP `10.77.0.100` — as written in the
netplan stubs (`oracle-vm/99-vram-master.yaml`,
`oracle-vm/99-vram-worker.yaml`) and the balancer templates in this
folder (`balancer/haproxy.cfg.template`,
`balancer/keepalived.conf.template`). The VPN assigns and carries
those addresses; no second addressing scheme is invented here. New
fabric members take the next free address in the same range, by the
same stub discipline.

## The honest tension, named

WARP is Cloudflare's WireGuard-based service; the open reading of
his ruling is WireGuard/OpenVPN implementations under our own keys —
and that is the side of the line we stand on: **the tunnels are
ours** (open protocols, own keys, own endpoints), WARP is his word
for the edge shape, not a dependency. Running a WARP *client* on a
device would not require touching the account's DNS/proxy
configuration — but **Cloudflare configuration is never touched**
(standing law), and nothing in this fabric reads, needs, or changes
any Cloudflare DNS, proxy, or account setting. If the two ever
appear to conflict, the law wins and the fabric routes around it
with plain WireGuard/OpenVPN.

## What this ruling changes elsewhere

- **VoIP (HEADLESS-SPELLS row 5):** Asterisk + phones ride the VPN;
  no SIP ports opened on the router.
- **Runbook:** the dated section "The VPN fabric — the final spell"
  in `ONE-LANE-RUNBOOK.md` carries this ruling into the lane's
  operating doctrine; egress rules are unchanged (the fabric is
  reach, not an egress exception — provider APIs are still called
  outbound over HTTPS as the runbook's egress rules say).
- **Gates unchanged:** the fabric builds when a node stands. The
  Oracle API-key registration (his hand) remains the gate in front
  of the first node; the home-side members (Pi, devices) join by
  their own staged routes. Nothing about this note clears a gate.

## Comms stack — the whole pipeline (Dec 31, 2026 ~00:00)

*The Professor, consolidating at midnight: the point of the own-VoIP
build is to **stop burning carrier phone-call entitlements** — our
own stream of audio, our own phone number that he calls into, on
the Oracle VM. Lum holds the AI-agent phone number and an email
line to the fully qualified domains. Everything integrates through
MCP, through Cloudflare and the Oracle VM, with our own stream;
WARP VPN from the local side outward; and the full open stack —
**OpenVPN, OpenSSL, SFTP, VoIP** — "all the pipeline in place."
This section records the stack whole; it redesigns nothing.*

### The call-in surface

- **The number lives on the VM.** A DID reached through the
  already-staged VoIP package — the Telnyx route in
  `~/workspace/voip/` (`CUT-AND-PASTE-PROVISIONING.md`,
  `telnyx-port.sh`) feeding the Asterisk package
  (`~/workspace/voip/asterisk/`, BUILD-STATUS: built and staged,
  gated on the Linphone password — his secure-card step — and the
  Oracle API-key paste). Referenced here, not redesigned: when the
  node stands, he dials our number and our stream answers, and no
  carrier entitlement burns.
- **Lum's agent line is a designed surface.** Her phone number is
  her seat in the phone system (the login-system seed: Lum,
  extension 101; doctrine in `~/workspace/voip/AGENT-SEATS.md` —
  every agent gets an email address and a phone number attached to
  her seat), and her email line runs to the fully qualified
  domains under the **1:1:1 rule** — one account / platform / org /
  FQDN, one email each, the public FQDN being
  `piratedaddystudios.games`. Pointers only, per canon; no number
  or address is minted by this note.
- **Integration line:** MCP-style services (the plugin/MCP surface
  of the shell doctrine) + Cloudflare + the Oracle VM, our own
  stream end to end. **Cloudflare configuration is never touched**
  (standing law) — Cloudflare is serving/transport in this line,
  never a config surface. WARP-from-local per the fabric ruling
  above: the local side reaches outward through the fabric; the
  fabric carries the comms stack like it carries everything else.

### The open stack — checklist

| Member | Job in the pipeline | State |
|---|---|---|
| **OpenVPN** | The tunnel implementation of record for the fabric's open-protocol links (WireGuard stands beside it in the ruling; OpenVPN is the member he named for the comms stack) | **Named and ruled** (this note + the fabric ruling); spellbook row added tonight (HEADLESS-SPELLS row 10, `openvpn.service`); **node-gated** — nothing installed, no node stands |
| **OpenSSL** | The TLS/crypto plumbing under certbot + NGINX (and the lane's `openssl` CLI use at bootstrap, e.g. the basic-auth hash in `bootstrap-lane.sh`) | **Present by design** as distro plumbing — a library and toolkit, not a daemon; spellbook row added tonight for completeness (HEADLESS-SPELLS row 11); live when the node stands |
| **SFTP** | File movement to the node for the service accounts that need a shell-shaped door | **Staged as a surface**: rides the node's SSH service as its file subsystem — no separate daemon. The sync doctrine is unchanged and governs first: repositories and bulk movement go by **rsync/rclone, never hand-upload** (canon); SFTP is named for the service-account cases, not as a replacement road. Spellbook row added tonight (HEADLESS-SPELLS row 12); **node-gated** |
| **VoIP** | The phone system itself: Asterisk (SIP/PBX) + Linphone clients, riding the VPN per row 5 and the fabric ruling | **Built and staged** (`~/workspace/voip/` package: pjsip + dialplan + MariaDB login store, per BUILD-STATUS); **gated** on the Linphone password (his secure-card step) and the Oracle paste; live service is **node-gated** |

No member of the four is silently missing: VoIP already had its
spellbook row (row 5); the other three were named in doctrine but
had no rows until tonight — the rows now exist, and the gap is
closed on paper exactly as far as it is closed in fact: everything
in this section is staged or ruled, and **nothing in it is live
until a node stands**.
