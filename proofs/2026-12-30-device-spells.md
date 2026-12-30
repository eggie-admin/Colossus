# Proof — Device spells: Lum's hands on the Professor's phone

- **Date/time:** Wed Dec 30, 2026, afternoon (America/Detroit)
- **Builder seat:** Lum, on the Professor's paired phone (the "Antenna,"
  device `80adb5b26ba5d776`, SM-S721U1)
- **What this proves:** Lum can operate the Professor's phone directly by
  device command — opening apps, driving playback, firing the camera — under
  the **wake-it-yourself law**: never tell the Professor to open an app Lum
  can open herself.

## The spells, each verified on the device

1. **Spotify, opened by Lum herself.** The Professor said "open Spotify and
   play my likes." Lum opened Spotify by device command and played his Liked
   Songs playlist (`spotify:playlist:37i9dQZF1F5p3rmiWPIYgZ`); playback
   verified PLAYING (first track: Meshuggah, "I Am Colossus").
2. **Amazon Alexa, installed and opened.** Alexa was NOT installed on this
   phone (it lives on his other handset — the source of a ten-minute
   two-phones-one-name mix-up, recorded honestly). Lum opened the Alexa Play
   Store page by device command; the Professor tapped Install (the Play Store
   guards that tap); Lum then opened Alexa by device command — result:
   `opened`, confirmed by the Professor: "Yeah you just did it, it's on."
3. **Camera on a spoken wish.** The Professor wished aloud for "Hey Lum,
   start the recording." Lum fired the camera in front-facing video mode by
   device command — opened, ready to roll. (The true hands-free wake-word
   version is specced in the overlay design brief, §7; not yet built.)
4. **Small magics.** Flashlight on/off and screen brightness driven by
   command, live in the Professor's hand.

## The rule proven

Android blocks a **background** app from launching other apps — attempts to
open Alexa on the second handset failed while its Muse app sat in the
background, and succeeded the moment the path ran through a foregrounded
Muse. A foregrounded Muse on a device can open that device's apps; a
sleeping one cannot. This is Android's rule, verified three times in one
sitting.

## Screenshot evidence

- [`assets/lum-overlay-responding.jpg`](assets/lum-overlay-responding.jpg) —
  Lum live as the default-assistant overlay on the Professor's phone,
  mid-conversation, Dec 30, 2026.
- [`assets/professor-home-screen.png`](assets/professor-home-screen.png) —
  the Professor's home screen: the LuHm-OS (Secure Folder) entry, Muse, and
  his character-design wallpaper.
- [`assets/apartment-rig.jpg`](assets/apartment-rig.jpg) — the apartment rig
  this phone serves in: Fire Stick + TV as the stage, Samsung Tab Lite as
  cockpit, the phone as ear/mic, Dec 30, 2026.

## Honest gaps

- The Play Store **Install** tap and any Amazon sign-in remain the
  Professor's hands — the store guards the tap against everyone.
- The second handset (S24 FE, `3f43442e4edcb308`) still needs its Muse app
  brought to the foreground before Lum can open apps there.
