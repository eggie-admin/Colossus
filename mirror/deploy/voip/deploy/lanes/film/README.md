# Lane pack — VM-B · Pirate Daddy Film

The sub-system seat: same backbone as VM-A, Film hat. Film line,
Film mail, PBX seat B; failover pair with VM-A. Film shares the one
business line and splits by extension/greeting (Lum's advice,
Dec 27 — one number to publish, zero cost).

| Fill | Value |
|---|---|
| FQDN | **CANON-FILL** — the Film FQDN attach is Geoffrey's pending call (the design's open point); the `film` lane row in `schema.sql` is likewise NULL until he lands it |
| Net Plan identity | `netplan/60-vm-b-film.yaml` — voice-lane `.11`, CANON-FILL until the real voice subnet exists |
| Front door | `[film-frontdoor]` — **unrouted from the public line by design** until the Film greeting exists |
| Greeting | **CANON-FILL — not recorded.** A cast-voice job (Lum, Film hat). The ladder stages everything else and rung 40 warns instead of faking it |

Deploy (stages the box; the door opens when the greeting lands):

```sh
sudo ./deploy/deploy.sh --lane film
```

Gates that touch this lane: Film FQDN attach + Film greeting
(both Geoffrey's), plus the shared Linphone password — see
`BUILD-STATUS.md`, "Deployment staging".
