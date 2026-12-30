# Proof — Mom's phone fix kit

- **Date/time:** Wed Dec 30, 2026, ~3:46–3:49 PM EST (America/Detroit)
- **Builder seat:** Lum
- **Status: STAGED — not yet run.** This proof documents preparation, not a
  completed fix. The run happens when the Professor is physically with his
  mom, her phone unlocked, wireless debugging enabled.
- **The job (the Professor's list, for his mom's Samsung phone):** install
  Waze; make sure her battery is optimized (Waze + Life360 exempt from
  sleep); make **Google Phone** the default dialer, not Samsung's; update
  Life360; stop Do Not Disturb from turning itself on and eating the
  Professor's texts; link the Life360 skill in Alexa.
- **What was built:**
  1. A Samsung Notes note on the Professor's phone titled **"Mom's phone —
     fix list"** with tap-by-tap steps for the by-hand route.
  2. An ADB run script staged at `~/workspace/moms-phone-fix/run-fix.sh`:
     turns DND off, whitelists Waze + Life360 from battery optimization,
     grants the DIALER role to Google Phone, and opens the exact Play Store
     pages for the two guarded taps (Waze install, Life360 update), with a
     verification block at the end (dialer role holder, zen mode, whitelist).
- **The experiment (the Professor's framing):** by hand the list takes him
  about five minutes; run through Lum's script it should take about thirty
  seconds once he's standing there with the phone unlocked.
- **Honest gaps:**
  - The script has never been run. Nothing in this proof claims the fixes
    are applied.
  - Her phone is locked and is NOT paired to Muse; Lum cannot reach it
    directly. The one-time wireless-debugging pairing (his thumb + a pairing
    code he reads aloud) is part of the run.
  - Two Play Store taps (Install / Update) stay human — the store guards
    them. Removing the DND *sleeping schedule* may also need the Settings
    UI; the script turns DND off and the note covers the schedule step.
