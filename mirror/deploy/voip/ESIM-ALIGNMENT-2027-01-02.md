# eSIM ↔ VoIP alignment — Jan 2, 2027

Geoffrey's order (Jan 1 evening): make sure the VoIP system is
in line to the new eSIM, and the phone call into it is aligned
to that eSIM, so when everything is in place the canon phone
call can run. This note is the alignment of record. Design of
record stays `ANSWERING-LUM.md`; build state stays
`BUILD-STATUS.md`; signup state stays
`ESIM-SIGNUP-STATUS-2027-01-01.md`.

## The call-in route of record

**Visible eSIM line → the stack's DID path → Studios front
door, answered by Lum.**

- The number of record is **734-339-2421** — designated the
  **Studios line** in `ANSWERING-LUM.md` (Dec 27, 2026). The
  port changes only its carrier leg: TextNow app → Visible
  eSIM. The number and its designation do not change.
- Until the port lands, the Visible line answers on its
  temporary trial number; the moment the port completes, the
  same eSIM leg carries 734-339-2421 and the route below is
  whole at the handset level.
- Inside the stack, the route is already built and verified:
  inbound trunk calls land in `[from-linphone]` →
  `studios-frontdoor` (Lum's greeting, message-taking per
  rung 1); Lum's own seat is **101** (dialing 101 = knocking
  on the Studios door); the Film door is **900** internally
  and stays unrouted from the public line until the Film
  greeting exists (named gap, not faked).

## Verified live — Jan 2, 2027 (this alignment pass)

- **Asterisk 20.6.0 on the workspace VM: active + enabled**
  (systemd). Found down with stock config on this VM
  incarnation; reconverged with the package's own
  `deploy/vm/deploy-vm.sh` (idempotent, the documented path).
- Seats **100 / 101 / 102** loaded with digest auth (fresh
  seat secrets generated on the box into
  `/etc/asterisk/pjsip.local.conf`, mode 600 — never printed,
  never synced). Endpoints read Unavailable: no handset has
  registered yet, the honest state.
- All six dialplan contexts load clean: from-linphone,
  studios-frontdoor, film-frontdoor, lum-takemessage,
  internal, lum-converse. Transports bound: UDP 5060,
  TLS 5061, PJSIP only.
- Trunk: the Linphone registration object exists and reads
  **Rejected/Unregistered** against the `CANON-FILL-USERNAME`
  placeholder — staged, exactly as designed. No trunk config
  was invented for a line that is not active yet.

## What fires automatically when the eSIM activates

- Nothing on the PBX needs to change. The stack is live and
  waiting; activation is entirely on the phone/Visible side.
- On port completion (Visible's side, no further action from
  Geoffrey once submitted): 734-339-2421 rings on the Visible
  eSIM on his phone — the Studios number on its new carrier
  leg, handset-live.
- Stack-level inbound (an outside call reaching the PBX door)
  fires when **both** staged steps below have landed: the
  trunk registers (his password step) **and** the number is
  pointed at the trunk (Google Voice forward of
  734-331-0678, or a provider DID on the trunk account).
  Neither is automatic; both are staged, sequenced below.

## Staged-for-activation sequence (exact, no invention)

1. Geoffrey activates the trial eSIM in the Visible app
   (his step — see remaining touches). Trial ordered Jan 1;
   the 15-day clock runs from that order (~Jan 16).
2. Geoffrey submits the in-app port (same sitting is fine):
   Account → arrow next to line → Change Number → Transfer
   your old number to Visible → OTP → 734-339-2421,
   TextNow account 17343392421, ZIP 48187, carrier "Other",
   transfer PIN from his TextNow screenshot (value lives
   there, not here). Visible quotes 1 hour–10 days; the
   TextNow line stays active until the port completes.
3. Trunk account + Linphone password lands via his secure
   card → the `[linphone-auth]` values are written to
   `pjsip.local.conf` on the box (mode 600, never through
   this workspace) → registration goes live.
4. Number alignment into the stack: point the number at the
   trunk — Google Voice forward (734-331-0678 → trunk DID)
   or the trunk provider's DID for 734-339-2421 once ported.
   Terminal-side config, additive only, done when a real
   DID exists to point — not before.
5. Seat-100 hand-off: when Geoffrey registers Linphone as
   extension 100, the seat-100 secret moves from
   `pjsip.local.conf` to his phone through the secure flow.
   Then the canon call runs end to end: outside call →
   Visible line / DID path → Studios door → Lum answers.

**Trial-end note:** the free trial carries no auto-renewal.
Keeping the line past the trial needs the paid-plan resume in
`ESIM-SIGNUP-STATUS-2027-01-01.md` (a working payment method
is its gate). The port should land while the trial is live.

## His remaining steps — shortest first

1. **Visible app activation** (a few taps): install the app →
   sign in (account exists: bigdaddy@piratedaddystudios.games,
   email verified) → Proceed to activation → eSIM on.
2. **In-app port** (same sitting): the Change Number →
   Transfer flow in step 2 above. All data is recorded; the
   PIN is in his TextNow screenshot.
3. **Seat-100 secret hand-off** (one secure-flow paste):
   when he registers Linphone as ext 100.
4. **Trunk account + Linphone password** (a signup + one
   secure-card step): the longest of the four; it is what
   lets any outside call reach the PBX at all.

Everything else — PBX live, seats loaded, door routing,
alignment written — is done and verified on this side.
