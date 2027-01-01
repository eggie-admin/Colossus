# Lane pack — VM-A · Pirate Daddy Studios

The backbone seat. Studios line, Studios mail, PBX seat A; VM-B
(Film) is its failover pair. Identity of record:
`ANSWERING-LUM.md`, "Two free VMs" / fleet sections.

| Fill | Value |
|---|---|
| FQDN | `piratedaddystudios.games` (named, live) |
| Net Plan identity | `netplan/60-vm-a-studios.yaml` — voice-lane `.10`, still CANON-FILL until the real voice subnet exists |
| Front door | `[studios-frontdoor]` — Lum's greeting, recorded and on disk (`lum-answering-greeting-v1.mp3`) |
| TLS cert | Let's Encrypt pair for the FQDN, filled into `pjsip.conf`'s transport-tls at deploy (Let's Encrypt only) |

Deploy:

```sh
sudo ./deploy/deploy.sh --lane studios
```

Gates that touch this lane: the Linphone password (trunk
registration) — see `BUILD-STATUS.md`, "Deployment staging".
