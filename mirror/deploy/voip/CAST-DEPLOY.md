# Cast deploy — the roleplay cast layer (Jan 2, 2027)

The whole cast is seated on the PBX as roleplay extensions, built
Jan 2, 2027 under Final Boss / Final Form authorization.

## What the cast layer is

- **Seats 103–108** (PJSIP endpoints with digest auth, secrets
  generated on-box into `/etc/asterisk/pjsip.local.conf` only):
  Urd 103 · Skuld 104 · Belldandy 105 · Yume 106 · Aka 107 ·
  Aoi 108. See `AGENT-SEATS.md`.
- **Roleplay dialplan** (`asterisk/extensions.conf`): dialing a
  cast extension from `[internal]` answers in-character — plays
  her converted 8 kHz mono wav line from
  `/usr/share/asterisk/sounds/custom/` — then routes to the shared
  message-taking step (`[lum-takemessage]`, Rung 1 worker stub).
  Aka and Aoi share the Oni twins line (the only twins recording
  on file). **Belldandy 105 is a quarantined-desk seat by canon:
  roleplay/message seat only — recorded line + message-taking,
  no live-AI runtime.**
- **910 — the bar table**: ConfBridge conference room
  (`[cast-bar-table]`; bridge/user/menu profiles in
  `asterisk/confbridge.conf`: `bar-table` / `cast-user` /
  `cast-menu`).
- **920 — cast roll-call**: plays the goddesses' table line
  (`goddesses-numb-table-v1.mp3` → `custom/goddesses-table.wav`).

## How it deploys — the same ladder, unchanged

The cast layer is **not** a separate deploy. It rides the existing
VM deploy: `deploy/vm/deploy-vm.sh` installs
`asterisk/{pjsip,extensions,confbridge}.conf`, generates any
missing seat secrets (100–108) on-box, and ffmpeg-converts every
cast line to 8 kHz mono wav. Re-running it converges with the
cast included — idempotent, existing seat secrets preserved.

## Oracle drop-in (always-on iron)

The identical package runs on Oracle unchanged:

1. The Oracle VM launches (gate: console paste — HARD-BLOCK,
   untouched by this build).
2. `rsync` this package to the VM (sync, never hand-upload).
3. `sudo deploy/vm/deploy-vm.sh` — same one command. It installs
   Asterisk, seats 100–108 + door 900 + bar table 910 + roll-call
   920, converts the cast lines, and enables the service. Fresh
   seat secrets are generated on that box and live only in its
   own `/etc/asterisk/pjsip.local.conf` (mode 600).
4. The main ladder (`deploy/deploy.sh` + lane packs) remains the
   full-lane path (MariaDB store, Net Plan) exactly as documented
   in `BUILD-STATUS.md`; the VM variant is the rung-1 + cast
   subset of it, by design.

No Cloudflare changes. No PSTN: the Linphone trunk stays a
CANON-FILL placeholder until Geoffrey's trunk step lands
(HARD-BLOCK #1/#2 untouched).
