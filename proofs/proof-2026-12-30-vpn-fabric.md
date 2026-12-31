# Proof — VPN fabric ruling (staged)

*Wed Dec 30, 2026 ~23:34 EST. Ordered by Geoffrey: "the final
spell — we're just going to do this all VPN." He has a Verizon
Wi-Fi router and could open ports on it; he does not want to. He
wants a WARP-style VPN service, but only the open stuff — OpenVPN /
open protocols are what we're using; the open VoIP rides it; all
of it lined to the Apache Friends 2.0 package body (canon: the mesh
is Hydra, Apache Friends 2.0 is the package body).*

## What was staged (nothing installed — no node stands)

1. **`mirror/deploy/VPN-FABRIC.md`** (new) — the ruling written
   whole: no ports opened on the home router, ever (a design that
   needs a port-forward is a design to redo); the service-mesh
   interconnect is VPN-only; aligned services bind inside the VPN,
   VoIP (Asterisk + Linphone phones) first among them; open
   implementations only (WireGuard / OpenVPN class) under our own
   keys, WARP as his word for the edge shape; all of it lined to
   the Hydra / Apache Friends 2.0 package body. Fabric shape:
   edge overlay + open-protocol tunnels; management reach (the
   `admin.`/Webmin path in particular) prefers the VPN; NGINX
   public surfaces unchanged — the VPN governs service-to-service
   and management reach, not the public faces. Addressing aligned,
   not duplicated: the staged cluster range `10.77.0.0/24` (netplan
   stubs `oracle-vm/99-vram-*.yaml`, balancer templates) is the
   fabric's home range. The honest tension is named in one place:
   WARP is Cloudflare's WireGuard-based service — the open reading
   is WireGuard/OpenVPN under our own keys; a WARP client on a
   device would not require touching the account's DNS/proxy
   configuration, and **Cloudflare configuration is never
   touched** (standing law) — we stand on the no-config side:
   nothing in the fabric reads, needs, or changes any Cloudflare
   setting.
2. **`mirror/deploy/ONE-LANE-RUNBOOK.md`** — new dated section
   "The VPN fabric — the final spell (ruled Dec 30, 2026 ~23:34)"
   carrying the doctrine into the lane's operating rules, in one
   breath, cross-referencing `VPN-FABRIC.md`; the `admin.` path
   gains its VPN-preferred road; egress rules untouched (the
   fabric is reach, not an egress exception).
3. **`mirror/deploy/HEADLESS-SPELLS.md`** — row 5 (VoIP / PBX)
   gains the cross-reference line: Asterisk and the phones ride
   the VPN; SIP/RTP stay inside the fabric; no SIP ports are
   opened on the home router, ever.

## Hard limits held

Nothing installed. No router touched. No Cloudflare configuration
touched. No live hosts. Gates unchanged — the fabric builds when a
node stands, behind the same RED gates as the rest of the lane.
