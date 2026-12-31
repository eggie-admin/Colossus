# Proof — Comms stack consolidation (recorded)

*Thu Dec 31, 2026 ~00:00 EST. The Professor, consolidating while
finding his cigarettes: the whole point is to stop burning carrier
phone-call entitlements — our own stream of audio, our own phone
number that he calls into, on the Oracle VM. Lum has the AI-agent
phone number and an email line to the fully qualified domains.
Everything integrates through MCP, through Cloudflare and the
Oracle VM, with our own stream; WARP VPN from the local side
outward; and the full open stack is required, named by him:
OpenVPN, OpenSSL, SFTP, and VoIP — "all the pipeline in place."*

## What was recorded (nothing installed — no node stands)

1. **`mirror/deploy/VPN-FABRIC.md`** — new dated section "Comms
   stack — the whole pipeline (Dec 31, 2026 ~00:00)": the
   entitlement rationale in his words' sense; the call-in number
   on the VM by reference to the already-staged VoIP package (the
   Telnyx DID route in `~/workspace/voip/` feeding the Asterisk
   package — referenced, not redesigned; BUILD-STATUS gates
   unchanged: Linphone password by secure card, Oracle API-key
   paste); Lum's agent surfaces as designed (her SIP seat —
   extension 101 in the login-system seed, per
   `~/workspace/voip/AGENT-SEATS.md` — and her FQDN email line
   under the 1:1:1 rule, public FQDN
   `piratedaddystudios.games`); the integration line (MCP-style
   services + Cloudflare + Oracle VM, own stream end to end,
   **Cloudflare configuration never touched**, standing law);
   WARP-from-local per the fabric ruling; and the open stack as a
   checklist with honest states (below).
2. **`mirror/deploy/HEADLESS-SPELLS.md`** — cross-check result:
   VoIP already had its row (row 5, Asterisk); **OpenVPN, OpenSSL,
   and SFTP had no rows** — OpenVPN was named only as a class,
   OpenSSL appeared only incidentally, SFTP nowhere. Rows 10–12
   added (OpenVPN `openvpn.service`, distro; OpenSSL, plumbing —
   no daemon; SFTP, the SSH service's file subsystem — no separate
   unit, rsync/rclone doctrine named as governing first), plus a
   dated comms-stack annotation: the summon list stands at **14
   units** (12 services + 2 timers) when the fabric builds, as a
   delta on the earlier counts, not a rewrite of them.
3. **`mirror/deploy/ONE-LANE-RUNBOOK.md`** — one dated pointer
   bullet in the VPN-fabric section, cross-referencing the
   comms-stack section in `VPN-FABRIC.md`.

## The four stack members, states

- **OpenVPN** — named and ruled; spellbook row added tonight;
  node-gated, nothing installed.
- **OpenSSL** — present by design as distro TLS/crypto plumbing
  under certbot/NGINX (plus the bootstrap's `openssl` CLI use);
  row added for completeness; live when the node stands.
- **SFTP** — staged as a surface on the node's SSH service for
  service accounts; sync doctrine unchanged (rsync/rclone, never
  hand-upload); node-gated.
- **VoIP** — package built and staged (`~/workspace/voip/`);
  gated on the Linphone password (his secure-card step) and the
  Oracle paste; live service node-gated.

## Hard limits held

Nothing installed. No router touched. No Cloudflare configuration
touched. No number or address minted. No VoIP redesign — the
staged package and its gates stand exactly as built. Gates
unchanged: the pipeline is live only when a node stands.
