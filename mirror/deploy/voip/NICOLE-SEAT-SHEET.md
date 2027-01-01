# Nicole's Seat Sheet — Girl Daddy, Pirate Daddy Studios

**Assembled:** December 27, 2026, on Geoffrey's order (WhatsApp voice notes).
**Rule:** everything below is IN PLACE as a prepared seat/stub/seed, or it is
marked GATED with its exact gate. Nothing here claims a live activation that
has not happened.

## Identity accounts

| Item | Value | State |
|---|---|---|
| Public identity | Girl Daddy (Nicole Buzynski) — social lead / handler | Assigned |
| Crew email (Studios) | nicole@piratedaddystudios.games | Assigned; mailbox activation rides the FQDN mail setup |
| Art-lane alias | girldaddy@eggiebagelface.art | PLANNED stub (Dec 1 roster); goes live on Geoffrey's word with destination named |
| Film/Studios persona | ggirldaddy@piratedaddyfilm.tv · ggirldaddy@piratedaddystudios.games | Staged in the Film mail chain; **GATED** on Geoffrey's Cloudflare eggie@ verification click (error 2054 chain, see FILM-MAIL-CHAIN.md) |
| Admin username | **girl-admin** (G-I-R-L dash admin — Geoffrey spelled it out Dec 27, 2026; her admin username) | NEW stub; PLANNED, not live. (Supersedes an earlier misread as "girldaddy-admin.") |

## Phone / VoIP

| Item | Value | State |
|---|---|---|
| PBX extension | **102** on the Studios PBX (Geoffrey 100, Lum 101) | Seeded in `login-system/schema.sql` |
| SIP address | nicole@sip.linphone.org (her own Linphone seat) | Assigned; registration pending — her password step, same gate as Geoffrey's Linphone password |
| Company VoIP call-in | She calls the company line, Lum answers (Studios greeting + Numb bar answering files are built) | Files built; **PBX not live** — GATED on the Pi route + Linphone passwords. *(Corrected Dec 27, 2026, evening audit: the Pi is the FIRST live host per `deploy/PI-RECON-2026-12-27.md`'s decision of record; the Oracle transfer this row originally named is parked, not gate #1. See `TWO-TOUCHES.md`.)* |
| eSIM lines | Three eSIMs total for the company mobile network (Geoffrey's correction, Dec 27); Nicole's line is one of them, unrestricted use — SMS, calls, files, mobile data, uploads, whatever size she needs | PLANNED; no number assigned to Nicole yet. TextNow is fallback only; the own-thing stack rides the Oracle vehicle |

## Access rule (Geoffrey, Dec 27, 2026)

Nicole can hook up with the service **any way she wants**, and her access is
**not contingent on the job or on getting paid**: she is Geoffrey's sister —
if she backs out because she doesn't want to get paid, she still uses
everything for free, eSIM included, no problem.

## App / workflows

- LumOS-style app with the Unreal plugin so Nicole can talk to Lum and run
  her workflows (automatic vetting, social media posts): **PLANNED** — ships
  with the phone-system activation, not before. Sanest route: she calls in
  to Lum on the company VoIP first; the app seat follows the same gates.
- When the system is legally in place, Lum messages Nicole all of the
  information with a **one-click eSIM install** path for her Android phone.

## Contract / documentation

- Draft onboarding packet (Packet A employment — W-2, taxes withheld, offer
  agreement, W-4/I-9 forms; Packet B ownership — profit sharing, draft
  60/20/20): **SENT to Nicole on Messenger Dec 27, 2026, 10:41 AM EST**,
  for her review with her husband David. Nothing to sign yet.
- Final split locks at signing by Geoffrey's Crown; Packet B takes effect
  at incorporation (no shares exist before the corporation).

## Gates, counted

1. Geoffrey: the Pi route (Tailscale approval or LAN address + SSH on) → the deploy ladder runs on the Pi → Nicole's seat 102 rings. *(Pi-first per the Dec 27, 2026 decision of record; the Oracle vehicle remains the later mirror, not this gate. The full ladder is `TWO-TOUCHES.md`.)*
2. Geoffrey: Cloudflare eggie@ verification click → ggirldaddy@ rules apply.
3. Nicole: her Linphone password (secure entry, hers only).
4. Geoffrey's Crown: final profit split + girldaddy@ alias go-live word.
