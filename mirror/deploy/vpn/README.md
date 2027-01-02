# Self-Hosted VPN — strongSwan IKEv2, certificate auth

Geoffrey's order, Jan 2, 2027 00:08 EST: **no Cloudflare WARP client, no app
install of any kind.** A VPN server on our own iron, keys generated there, and
the profile goes into the Samsung phone's **native** system VPN settings.

Protocol ruling: Android's native VPN settings cannot import OpenVPN `.ovpn`
profiles without an app; native supports IKEv2. So the build is **strongSwan
IKEv2 with certificate auth (IKEv2/RSA)** — keys in system settings, no app.
This supersedes the earlier IKEv2 direction recorded in MEMORY.md only in the
sense that it is now built; Cloudflare WARP stays rejected, and VPN keys live
in the Samsung native settings as ordered Jan 2, 2027 (his clarification).

## What was built (Jan 2, 2027, workspace VM `htch-runtime`)

- strongSwan **5.9.13** (Ubuntu 24.04 packages: `strongswan`,
  `strongswan-pki`, `libstrongswan-extra-plugins`), starter + `ipsec.conf`.
- Config of record: `ipsec.conf` beside this file. `/etc/ipsec.secrets` holds
  one line — a filename reference to the server key, no secret material.
- Service `strongswan-starter.service`: **enabled** in systemd.
- Asterisk untouched by this work.

## PKI (generated on the VM, build dir `/root/vpn-pki`, root-only, never in git)

| Piece | Subject | Notes |
|---|---|---|
| CA | `CN=Pirate Daddy Studios VPN CA, O=Pirate Daddy Studios` | RSA 4096, valid to Dec 30, 2036 |
| Server | `CN=vpn-server, O=Pirate Daddy Studios` | RSA 4096, SANs `198.19.0.2`, `htch-runtime`, flags serverAuth + ikeIntermediate, valid to Mar 27, 2030 |
| Client | `CN=antenna-phone, O=Pirate Daddy Studios` | RSA 2048 (phone-side key, deliberate), SAN `antenna-phone`, flag clientAuth, valid to Mar 27, 2030 |

Public certs beside this file: `ca-cert.pem`, `server-cert.pem`,
`client-cert.pem`. **No private keys and no .p12 are in this repo, ever.**
The phone's client cert+key travel only as `antenna-phone.p12` inside
`~/workspace/vpn-phone-bundle/` (VM-local, never committed); its password is
handed to Geoffrey by Lum through the parent agent, never written to a file.
Server-side copies live in `/etc/ipsec.d/` (key mode 600).

Tunnel shape: full tunnel (`leftsubnet=0.0.0.0/0`), virtual pool
`10.99.99.0/24`, pushed DNS `9.9.9.9, 1.1.1.1`, server pins the phone's cert
(`rightcert`), DPD clear at 300 s.

## Environment verdict — why the daemon is not yet listening (honest)

The workspace VM is a restricted sandbox. Verified Jan 2, 2027:

- Kernel XFRM netlink: **absent** (`ip xfrm state` → "Protocol not
  supported"; NETLINK_XFRM socket creation fails, errno 93).
- `CAP_NET_ADMIN` and `CAP_NET_RAW`: **absent from the capability bounding
  set** (`CapBnd 000001ffffb7cfff`, bits 12/13 clear). No process here can
  ever hold them, so this is a property of the sandbox, not a misconfig.
- Consequence: `kernel-netlink` has no XFRM to talk to, and the fallback
  userspace backend `kernel-libipsec` (installed, `load = yes`) refuses to
  load without CAP_NET_ADMIN. Charon aborts with
  `feature CUSTOM:libcharon ... unmet dependency: CUSTOM:kernel-ipsec`.
- `systemctl start strongswan-starter` was attempted; journal records
  "charon refused to be started." UDP 500/4500 are **not** listening.
- Config validity is proven by that same run: charon parsed the config,
  loaded the CA certificate and the server RSA key cleanly before hitting
  the kernel wall.
- Host firewall: no changes possible or made (nftables/iptables netlink
  operations are denied in this sandbox; ufw not installed). On real iron,
  open **UDP 500** and **UDP 4500** inbound.

**To light it up:** put this exact stack on any stock Linux host with
CAP_NET_ADMIN and kernel XFRM (a plain Ubuntu box qualifies — his Pi, or the
Oracle VM once HARD-BLOCK #1 clears). Copy `/etc/ipsec.conf`,
`/etc/ipsec.secrets`, and `/etc/ipsec.d/` from the build VM (or regenerate
the PKI there with the same subjects), `systemctl enable --now
strongswan-starter`, confirm `ss -ulnp | grep -E ':(500|4500)'` and
`ipsec statusall`.

## Endpoint — what the phone dials, and what is unproven

The server cert SANs are limited to what could be evidenced on the build VM:
its overlay address **198.19.0.2** and hostname **htch-runtime**. The phone
steps in the bundle use `198.19.0.2` as the server address.

Unproven / open, stated plainly:

- **198.19.0.2 is a sandbox overlay address behind a NAT gateway
  (198.19.0.1). There is no evidence the phone can route to it.** Almost
  certainly it cannot from outside this VM's host.
- The Oracle VM would be the natural public endpoint, but it is
  **HARD-BLOCK #1** (console OCID/key paste is Geoffrey's hand).
- Tailscale would give a stable 100.x endpoint, but the join is **his
  pending approval** on both ends (the VM's `tailscale` also sits at a
  login prompt, not connected).
- When a reachable endpoint is chosen, the server cert must be re-issued
  with that address/name as a SAN and the phone profile's server address
  updated to match. The CA and client cert do not change.

## Phone side

Bundle: `~/workspace/vpn-phone-bundle/` — `antenna-phone.p12`, `caCert.pem`,
`clientCert.pem`, `PHONE-STEPS.md` (Samsung path: install CA cert, install
.p12 under "VPN and apps certificates," then Settings → Connections → More
connection settings → VPN → Add, type **IKEv2/IPSec RSA**). No app is
installed at any point.
