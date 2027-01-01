# VoIP Workspace — Lum Mini Cell Service (free tier)
Goal (Professor, 2026-12-27): strict-free-tier VoIP line aligned beside the paid carrier line.
Route: Linphone (open source, F-Droid/Play) + free SIP service at sip.linphone.org.
Pieces:
- linphone-provisioning/linphone-account.yaml — account provisioning, points at sip.linphone.org (TLS).
- asterisk/ — the PBX configs (conversation only, never the singing path — Dec 24 research). Deploy ladder in `deploy/`; the Pi is the first live host (Dec 27, 2026 decision of record, `deploy/PI-RECON-2026-12-27.md`); the remaining human steps are `TWO-TOUCHES.md`. The Oracle VM is the later mirror, parked.
Standing numbers: Google Voice (734) 331-0678 = Studios business line (already his).
TextNow = free tower talk/text fallback (ad-supported, number recycles if idle).
Signup (his one step): linphone.org free SIP service — email + username; password goes to Secure Vault, never in files.
