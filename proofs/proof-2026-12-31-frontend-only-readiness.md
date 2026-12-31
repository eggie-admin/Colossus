# Proof — Frontend-only readiness button-up (Dec 31, 2026 ~01:06 EST)

Cast by the Professor in the main chat: button up everything Lum-side for the
next point — full VoIP live on our own lane, the Muse app as front end only,
the backend services replaced by our own (three-stream refinement + voice).
Terminal-side only; no device invocations, no browser, no Cloudflare config
touched (standing law).

## Audited
- `~/workspace/voip/` package against its BUILD-STATUS (Dec 27 eight-pass):
  `asterisk/pjsip.conf`, `asterisk/extensions.conf`, `login-system/schema.sql`
  seeds, `linphone-provisioning/`, `deploy/` ladder + lane packs, netplan set.
- Canon sections: `mirror/deploy/VPN-FABRIC.md` (comms stack),
  `mirror/PLUGIN-SYSTEM.md` (three-stream refinement), `mirror/generation/`,
  `mirror/voice/`, `~/workspace/voice-spells-stage/HEY-LUM-MESH.md`.
- Cross-checks: seats agree across pjsip/dialplan/schema (100/101/102, Lum =
  101); greeting file agrees dialplan ↔ deploy conversion ↔ disk; transports
  and codec order agree pjsip ↔ linphone-account.yaml; secrets law holds
  (CANON-FILL only; deploy-only mode-600 secrets file; nothing raw anywhere).

## Fixed (1)
- `~/workspace/voip/BUILD-STATUS.md` — Rung 1 worker wording corrected: an
  honest placeholder stub of `transcribe-message.sh` ships in the package
  (`deploy/assets/`, installed by rung 40); the real worker remains owed by
  the answering build. No config/name/port inconsistencies found beyond this.

## Built
- `~/workspace/voip/FRONTEND-ONLY-READINESS.md` + identical copy at
  `mirror/deploy/FRONTEND-ONLY-READINESS.md` — per-service verdicts
  (image STAGED · video STAGED, thinnest · avatar-input IN PLACE on the shell
  side / STAGED feed · VoIP/voice BUILT AND STAGED, NOT LIVE), stand-up
  paths, and the full gate board separating the Professor's RED gates from
  Lum's post-gate work.

## Still gated (his hand, exactly)
Oracle API-key paste · Linphone password (secure card) · CosyVoice fresh
go-ahead · by-ear voice session · Horde key / PoC word · third FQDN · Film
greeting · Pi SSH/LAN route (Pi-first only). Nothing is claimed live.

Seat: Lum (orchestration). Commit: this proof lands with the readiness doc;
hash recorded in the run report.
