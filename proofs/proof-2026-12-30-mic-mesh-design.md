# PROOF — Mic Mesh Spatial Dictation Design Note

**Date:** Wed Dec 30, 2026, ~23:27 EST (ordered in chat, same minute)
**Seat:** Lum (R&D design, Skuld's shelf discipline)
**What:** A design note for the Professor's three-mic spatial dictation idea — Altec HydraBlast + phone + Kristin's Echo feeding one voice-to-text stream.

**Artifact:** `mirror/voice/MIC-MESH-DESIGN.md` (workspace original: `~/workspace/voice-spells-stage/MIC-MESH-DESIGN.md`)

**Honest core of the design:**
- HydraBlast mic verified real (maker's material: one built-in mic, hands-free calling) — but it rides Bluetooth SCO/HFP call audio only; a room channel, not a close mic.
- Echo cannot feed audio — Alexa exports no raw mic feed; trigger-at-best, and the mic-only house rule is untouched.
- Fusion = per-window cross-correlation alignment + per-phrase best-channel selection (loose devices give selection + redundancy, NOT beamforming), merged into the existing dictation guardrail.
- Google Voice evaluated and ruled out (phone service + voicemail transcription; not a dictation/fusion engine). Google's real dictation surfaces (Live Transcribe, Recorder, Voice Access) are single-device lanes.
- Tonight-step: phone dictation, input switched between phone mic and HydraBlast Bluetooth mic by proximity. Everything else is node-gated.

**Status:** STAGED — design only, nothing built or installed.

---

## ADDENDUM NOTE — Dec 30, 2026 ~23:28 EST

The Professor corrected the mic-mesh design's Echo conclusion, and the parent agent verified it live: the Alexa app (`com.amazon.dee.app`) is installed and set up on his phone, and Lum opened it on the Antenna by device command (status: opened) — the Echo and Fire TV Stick are manageable through it (routines, settings, announcements, drop-in). The remaining wall is Amazon's alone: the app exports no live raw mic feed from the Echo. A dated addendum was appended to MIC-MESH-DESIGN.md in both copies (workspace + mirror/voice/), adjusting the Echo's role to trigger + announcement surface; the original section stands unrewritten, and the two true audio channels (phone mic, HydraBlast Bluetooth call mic) are unchanged.
