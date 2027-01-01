# Net Plan — canon netplan set for the cloned Ubuntu 26 VMs

Pirate Daddy Studios phone system · Net Plan layer · Dec 27, 2026

## The ladder (his standing method)

Netplan reads every `*.yaml` in `/etc/netplan/` in filename order.
**Later numbers win.** Geoffrey calls the numbering the config's
*time to live* — the stub attaches at whatever TTL the stack assigns,
and the whole stack loads in that same declared order. So this set is
a ladder, not a pile:

| File | Rung | Job |
|---|---|---|
| `00-base.yaml` | base | Every clone: renderer, primary interface, DNS. OCI assigns addressing by DHCP (aligns with `backbone/netplan-99-luhm.yaml`). |
| `50-voice-lane.yaml` | voice | Every clone: the VoIP tuning layer — SIP/RTP on its own VLAN lane, policy routing, deliberate metrics. |
| `60-vm-a-studios.yaml` | identity | VM-A ONLY: Studios identity addressing placeholders. |
| `60-vm-b-film.yaml` | identity | VM-B ONLY: Film identity addressing placeholders. |
| `60-vm-c-third.yaml` | identity | VM-C ONLY: third-FQDN identity addressing placeholders. |

Deploy rule: **00 + 50 go on every VM. Exactly ONE 60- file goes on
each VM** — the one matching that box's identity. The backbone's
`99-luhm.yaml` still sits at the top of the ladder on the workhorse;
nothing here renames or replaces it.

## VoIP tuning (why 50- exists)

Telecom practice, verified against the netplan docs Dec 27:

- **Voice gets its own lane** — SIP/RTP rides a dedicated VLAN
  interface, never mixed with file/sync traffic.
- **One default route only** — on the data interface. A second
  default route is how RTP egress goes random and calls wobble.
- **Deliberate metrics** — data lane metric 100, voice-lane routes
  metric 50 inside their own routing table.
- **Policy routing** — traffic from the voice subnet is pinned to
  the voice table, so SIP/RTP always leaves by the same door.

## CANON-FILL discipline

Every value that must be set at deploy time is marked
`# CANON-FILL`. Example addresses come from the RFC 5737
documentation ranges (192.0.2.0/24, 198.51.100.0/24,
203.0.113.0/24) and the RFC 1918 voice-lane sketch — they are
**placeholders that read as placeholders**, never real addresses
presented as real. Interface name `enp0s6` matches the OCI
workhorse in `backbone/`; confirm per VM at deploy.

## Apply (at deploy, per VM)

```sh
sudo cp 00-base.yaml 50-voice-lane.yaml 60-vm-<identity>.yaml /etc/netplan/
sudo netplan try      # auto-rolls back if you can't confirm — SSH-safe
```

Done right this is declarative: the config converges on its own.
No cron jobs babysit the network (standing method, step 4).
