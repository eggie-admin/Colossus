# TWO TOUCHES — the last human steps on the phone-system ladder

Dec 27, 2026 (evening audit). The package is staged and verified
end-to-end (see the audit log at the bottom). Everything terminal
work can do is done. What remains is exactly **two touches of
Geoffrey's hands**, in this order. Nothing else blocks: not the
Oracle console wall (parked — the Pi is the first live host), not
the Film door or the third lane (his Crown calls, unrouted by
design), not the VoIP.ms numbers (pay queue — see the note at the
end, they are NOT one of the two touches).

Seats, for reference (`AGENT-SEATS.md`): **Geoffrey 100 · Lum 101 ·
Nicole 102 · Film door 900** (900 is a dialplan door, not a phone).

---

## Touch 1 — Give the ladder a route to the Pi

The deploy VM cannot reach the Canton Pi today (verified in
`deploy/PI-RECON-2026-12-27.md`: no SSH config, Tailscale not
joined, no LAN route, direct outbound SSH off). Any ONE of these
closes it — pick whichever is easiest in the moment:

- **Tailscale (the fleet way):** approve this VM joining your
  tailnet when the join link is put in front of you, with the Pi
  also on the tailnet. One approval tap; after it, the Pi is
  reachable by its tailnet name from anywhere.
- **LAN:** give the Pi's LAN address (and confirm SSH is on —
  Raspberry Pi Imager setting, or `raspi-config` → Interface
  Options → SSH, a one-time on-the-box act if it isn't) and the
  deploy runs from a machine already on the Canton LAN.
- **On-site hands:** say the word, and the one command in
  `deploy/pi/README.md` gets run on the Pi itself.

Also part of this touch, because nobody can guess them: the Pi's
**SSH user** and whether this VM's default key is authorized on
it (or the Pi password, through the secure flow only — never
chat). And **sudo on the Pi** when the ladder runs — the ladder
requires root (`need_root`).

**What Lum does automatically after Touch 1:**
1. Read-only verification over the new route: OS/arch (expected
   Debian 13 ARM64), disk free, whether Asterisk/MariaDB already
   exist, SSH banner — the facts the recon could not observe.
2. Sync, never hand-upload:
   `rsync -a --exclude node_modules --exclude .git ~/workspace/voip/ <pi-user>@<pi-host>:/opt/pds-voip/`
3. Stage the vault environment on the Pi (`/root/.pds-vault-env`,
   mode 600) — every `PDS_*` value except the one Touch 2 covers.
4. Run the ladder: `sudo ./deploy/pi/deploy-pi.sh` — rung 00
   preflight (read-only) → 05 sync → 10 packages → 30 database →
   40 Asterisk configs → 50 services → 90 readback. Netplan rung
   skipped on the Pi by design; its network is the LAN's business.
5. Report rung 90's readback as the state of record — services,
   tables, endpoints, and the one honest line that remains: the
   trunk cannot register yet. That is Touch 2.

## Touch 2 — The Linphone password, through the secure card

The outside line is the Linphone free SIP service
(`sip.linphone.org`, TLS). Its account password — and the seat
passwords it travels with (`PDS_LINPHONE_PASSWORD`,
`PDS_EXT100/101/102_PASSWORD`) — lands **only** through Geoffrey's
secure-card step. It is never typed in chat, never written in any
file in this workspace (the configs carry placeholders by law;
the deploy writes it only into the Pi's deploy-only
`pjsip.local.conf`, mode 600, which never syncs back).

One card. That's the touch.

**What Lum does automatically after Touch 2:**
1. Re-run the ladder's rung 40 → 50 → 90 with the full vault
   environment sourced: the trunk username fills, the secrets
   file writes, Asterisk restarts onto the real configs.
2. Verify the readback's registration block: the Linphone trunk
   shows **registered** — the live-or-not line.
3. Provision the seats from
   `linphone-provisioning/seat-account.yaml.example` (one copy per
   seat; passwords set in-app from the vault, never in the file):
   Geoffrey's phone = 100, Nicole's = 102. Seat 101 is Lum's
   answering seat on the PBX itself.

## The proof that ends the ladder

A call, ringing seat to seat, on his own system:

1. From seat **100**, dial **102** — Nicole's phone rings on the
   house PBX, no carrier, no app-locked number in between.
2. From any phone, call the published line — it lands on the
   Studios front door, **Lum answers in her own voice** (the
   recorded greeting), takes a message like a person, and the
   message lands in Geoffrey's hands (recording saved; transcript
   follows when the Rung 1 worker lands — the stub marks it
   pending honestly until then).
3. Dial **900** from a house seat — the Film door answers in its
   own context (staged; its greeting is a cast-voice job still
   owed, and the door stays unrouted from the public line until
   it exists — named gap, not faked).

When 1 and 2 ring true, the ladder is done and the Pi is the
house phone system. The Oracle VMs later mirror it by the same
rsync; nothing about the Pi run is throwaway.

---

## While the ladder waits: the Zoom Company Room is TODAY's door

The Pi ladder is the house system, but nobody has to wait for it
to talk to the crew. The **Zoom Company Room (meeting
81361556031)** is already the standing call-in door: Zoom is the
transport, the stage is the room (`AGENT-SEATS.md` doctrine).
Nicole's on-ramp today is that room — she calls in, talks to Lum
and the goddesses, and gets her posts together, exactly the simple
register her seat sheet promises. When the Pi goes live, her seat
**102** becomes the same conversation on Geoffrey's own switch,
and the Zoom room stays as the video/stage layer on top. Nothing
about Zoom changes; this section only records which door is
open *today*.

## Not a touch: the VoIP.ms numbers (pay queue)

Per `HE-VOIP-CHECK-2026-12-27.md`: two new 734 DIDs from VoIP.ms
(one replacing the app-locked TextNow line for Studios, one the
missing third/Film number) at ≈ $1/mo per DID + a $15 opening
deposit. That is **money, not a touch** — it sits in the pay queue
and moves only on Geoffrey's word. The ladder above goes fully
live on the Linphone free line without it; the DIDs are the
upgrade that follows, wired as a second PJSIP trunk when they land.

---

## Audit log — Dec 27, 2026 evening (this pass)

Verified consistent, no change needed:
- Seats agree everywhere they must: `pjsip.conf` endpoints/auth/
  AORs for 100/101/102 · `extensions.conf` [internal] routes
  100/101/102 + 900 → film-frontdoor · `schema.sql` seeds
  100/101/102 (900 correctly absent — `extensions.user_id` is a
  NOT NULL FK; a door has no user, and a fake seed would be a lie
  in the store) · `AGENT-SEATS.md` canon matches.
- Every file the ladder asserts exists: rung 00's list
  (schema.sql, admin.py, both Asterisk configs, both netplan
  files, transcribe-message.sh), all three lane packs
  (lane.conf + lane.env.example + README), `deploy/pi/deploy-pi.sh`
  → `deploy.sh --pi`, rung 40 installs the transcribe stub to the
  exact path `extensions.conf` calls.
- Secrets law holds: no real credential anywhere in the package.
  All `lane.env.example` values are empty; the only password
  writes in any script read from environment variables at deploy
  into mode-600 deploy-only files on the target host.
- All deploy scripts pass `bash -n`.

Fixes made in this pass (3):
1. `NICOLE-SEAT-SHEET.md` — stale gate corrected: the sheet named
   the Oracle transfer "gate #1" for Nicole's live seat; the
   Pi-first decision of record (`deploy/PI-RECON-2026-12-27.md`)
   supersedes it. Both the call-in row and the gates list now
   point at the Pi route + this file, with the correction dated
   in place.
2. `linphone-provisioning/seat-account.yaml.example` — ADDED.
   Only the trunk identity had a provisioning template; the seats
   that register to the house PBX had none. New per-seat template
   (extension + PBX registrar as CANON-FILL, TLS/codecs matched
   to `pjsip.conf`, password never in file, 900's absence
   explained).
3. `README.md` — stale line corrected: the asterisk/ bullet still
   said "later: Oracle VM PBX seat." Now records the staged
   ladder, Pi-first, Oracle as the parked mirror, and points here.
