# Visible eSIM signup — status, Jan 1, 2027 (filed for the carrier cabinet, Belldandy's desk)

Decision of record: `ESIM-CARRIER-DECISION-2027-01-01.md` (Visible base, $19/mo × 12 with HOLIDAYHACK, then $25).

## Where it stands — STOPPED at payment by Geoffrey's word, Jan 1 ~18:12 EST

- **Visible account CREATED** — bigdaddy@piratedaddystudios.games, email VERIFIED (Visible verification email, Jan 1 17:42 EST, link opened in checkout).
- **Cart**: Visible base plan, due today $19.00, HOLIDAYHACK applied.
- **Port-in form FILLED, not submitted past payment**: number 734-339-2421, carrier "Other" (TextNow not in dropdown), account number 17343392421, ZIP 48187 (Canton address of record). Transfer PIN obtained by Geoffrey from the TextNow app ("Move number out" screen; screenshot is a sealed proof receipt in his user files — PIN value lives there, not in this doc).
- **Payment NOT completed**: Link Mastercard ending 4349 (OnePay Debit) declined — bank reason insufficient funds. Link Mastercard ending 2931 declined — bank reason incorrect number (card as stored in Link is bad). Geoffrey declined to add another card and ordered the signup stopped. Purchase preapproval cancelled; no order placed, no charge made.
- **TextNow line untouched and still active** — correct state; keep it alive until a port actually completes.
- Service address of record: Pirate Daddy Studios, 1715 Whittier Drive, Canton, MI 48187. Card billing address: 48761 Denton Road, Van Buren Township, MI.

## Free trial — ORDERED Jan 1 ~18:16 EST ($0, no card)
- Geoffrey pivoted to the Visible free trial: 15 days, unlimited data/talk/text, hotspot 5 Mbps, no payment method, no auto-renewal. $0 order completed on the web for the GS24FE (eSIM IMEI 354262510683277) under the same account.
- **Activation is app-only**: Visible app → sign in → Proceed to activation → toggle eSIM on → test. Geoffrey tabled this to later (Jan 1 evening, his word).
- Port-in runs AFTER activation, in the app: line → Change Number → Transfer your old number to Visible → OTP → enter 734-339-2421 + the TextNow details above. Visible quotes 1 hour–10 days; TextNow line must stay active until it completes. Trial number/end date not shown on web; they appear in the app.

## Addendum — Jan 2, 2027 (VoIP alignment pass)

- **PBX side is aligned and waiting**: the VoIP package now
  names this eSIM line as the call-in route of record
  (`ESIM-ALIGNMENT-2027-01-02.md`, same folder). Asterisk on
  the workspace VM was found down on a fresh VM incarnation
  and reconverged via `deploy/vm/deploy-vm.sh` — live,
  seats loaded, door routing verified.
- **Signup state unchanged**: activation is still Geoffrey's
  in-app step (tabled by him Jan 1, "I'll do that later");
  the port has still NOT been submitted. Nothing was
  activated, submitted, or spent in this pass. Trial clock:
  15 days from the Jan 1 order (~Jan 16) — the port should
  land while the trial is live.

## Resume path (when a working payment method exists)
1. Add/fix a working card in Link (the 2931 entry's stored number is wrong), or fund another route.
2. Sign in to Visible with the account above, resume checkout — plan, promo and port data may need re-entry; port data is all recorded here except the PIN (see his screenshot).
3. Complete $19 payment → eSIM activates → port completes (TextNow says most transfers finish within 1 day).
