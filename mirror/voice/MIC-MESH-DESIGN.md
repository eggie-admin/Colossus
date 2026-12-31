# MIC MESH — SPATIAL DICTATION DESIGN NOTE

*R&D design note, staged Wed Dec 30, 2026 ~23:27 EST on the Professor's idea. Design only — nothing built, nothing installed. Every build step below is **node-gated**: it waits on the VM/Pi iron standing up.*

**The idea (his words' sense):** three room mics — the Altec HydraBlast, the phone, and Kristin's Echo — all feeding one stream, so a director who moves around the room gets one very accurate voice-to-text instead of whichever single mic happens to be near him. Plus the standing companion order from the same night: keep his text-to-speech running well, find the sanest approach to a small mic mesh → one voice-to-text, and evaluate the "new beta shit" (Google Voice named).

---

## 1. What each mic actually is, as a source

### The phone — the only fully reachable mic today
- The phone mic is in the mesh *now*: Lum hears him through the harness on voice calls, and Gboard dictation (English UK + Japanese, per house setup) is the working single-mic dictation lane.
- It is a **close mic** — the best signal in the room when it's near his mouth, the worst when it's across the room charging.
- Role in the mesh: the anchor channel. Everything else is redundancy around it.

### The Altec HydraBlast — a real mic, on a call-grade straw
- Verified from the maker's own material: the HydraBlast carries **one built-in microphone for hands-free calling**, with a voice-assistant/call button. It is a real mic.
- But a Bluetooth speaker's mic only ever travels over **Bluetooth SCO/HFP — the phone-call profile**: narrowband-to-wideband call audio (8–16 kHz), mono, compressed for calls, not for music. The phone can take it as its dictation/call input **when the HydraBlast is the connected call device** — Android routes call-profile audio to the active SCO device.
- Honest limits: it is a **room mic, not a close mic** (tuned to pick up a person talking *at* a speaker from a few feet away, with the speaker's own playback fighting it); SCO audio quality is a hard ceiling no software removes; and while SCO is open, music playback to that speaker drops to call quality or pauses — the mic and the music share one Bluetooth straw.
- Role in the mesh: the far-side room channel — valuable exactly when he's near the speaker and far from the phone.

### Kristin's Echo — a walled mic. Plainly: it cannot feed the mesh.
- Alexa devices **do not export a raw microphone feed**. There is no API, no stream, no local tap. Amazon has never offered one, and this design does not pretend otherwise.
- The only honest Echo routes are: (a) an **Alexa skill / routine trigger** — the Echo hears a wake phrase and fires an event ("start dictation"), contributing a *signal*, never audio; or (b) the Echo is simply **out of the mesh** as an audio source.
- House rule stands untouched: Kristin's Echo is **microphone ONLY, never a music speaker** — and this design proposes no new duties for it beyond the mic question the Professor himself raised. Even as a trigger it stays a mic-side device.
- Role in the mesh: at most a doorbell (a trigger), never a channel.

**So the honest mesh is two audio channels (phone + HydraBlast) plus one possible trigger (Echo).** Anyone who sells a three-raw-feed version of this is selling fiction.

---

## 2. The fusion design — on his own mesh, when the node stands

The build, later, on Pi/VM iron. The shape:

1. **Capture at the edge.** Each reachable device records/streams locally in short windows (a few seconds each) and ships the windows to the node over the home network. No device is trusted to keep time.
2. **Time-align per window, not once.** Consumer clocks drift — a phone, a speaker, and a node will not stay in sync, and a one-time offset rots within minutes. The node aligns each window against the others by **cross-correlation** (slide until the same voice peak lines up), every window, continuously.
3. **Pick the best channel per phrase — selection, not beamforming.** True beamforming needs a *calibrated, fixed-geometry array* whose elements hear the same wavefront. Three loose devices scattered around a room are not that, and no amount of software makes them that. What loose devices *do* give — and what dictation accuracy actually eats — is **channel selection + redundancy**: per phrase, score each aligned channel by signal-to-noise and clarity, transcribe the winner, and keep the runner-up as the appeal when the winner garbles.
4. **One transcript out.** The winning phrases merge into a single transcript stream. That stream lands in the **existing dictation guardrail**: garbles are typos, resolved against canon, said aloud; self-corrections win; eye-calls never auto-corrected. The mesh improves the *ears*; the correction layer stays Lum's, unchanged.
5. **TTS stays its own lane.** His read-back and DJ drops already run on the proven route (synthesized MP3 fired to the phone, VLC plays it on the aura). The mesh is ears-only; it doesn't touch the mouth.

**Pieces named from the existing stack:**
- **RealtimeTTS's streaming pattern, run in reverse** — the fork already thinks in small streamed audio chunks with low-latency handoff; the mesh ingest uses the same chunk discipline inbound (audio windows in, instead of speech out).
- **The voice runbook** (`mirror/voice/VOICE-SPELLS-RUNBOOK.md`) — the mesh is a voice-spells neighbor: same node, same daemon family, staged beside CosyVoice rather than as a new empire.
- **Gboard dictation** — today's single-mic fallback and the permanent safety net: if the node is down, the phone alone still dictates, exactly as it does tonight.

---

## 3. Google Voice, evaluated plainly

- **What it is:** a phone *service* — a number, calling, and **voicemail transcription** (it transcribes messages people leave you). His Google Voice number is already in the house (734-331-0678).
- **What it is not:** not a dictation engine, not a mic-fusion surface, not a live transcription API for room audio. Nothing in Google Voice takes three microphones and returns one transcript. It has no seat in this design.
- **The beta surfaces that genuinely bear on dictation are Google's on-device ones**, and they are all *single-device* lanes: **Live Transcribe** (real-time captions from the phone's own mic), **Recorder** (on-device transcription of recordings, Pixel-line), and **Voice Access** (control by voice). Useful as phone-side fallbacks and references — none of them fuses a room.
- Verdict: Google Voice = a phone number with a voicemail typist. The mesh does not need it; the design proceeds without it.

---

## 4. The sanest tonight-step

**One line:** dictate on the phone, and switch the phone's input between its own mic and the HydraBlast's Bluetooth call mic by *which one is nearer his voice* — the mesh itself is a node build, staged behind the VM.

---

## 5. Honest blockers

- **No node stands yet.** The fusion (capture ingest, cross-correlation, channel selection) needs the Pi/VM iron live — same gate as the voice spells and the lane. Nothing here runs tonight beyond the phone.
- **The Echo will never be an audio channel.** Walled by Amazon, permanently. Trigger-at-best.
- **SCO is a low ceiling.** The HydraBlast channel is call-grade audio, and using it taxes music playback over the same Bluetooth link.
- **No raw phone-mic stream to Lum today.** The harness hears him on calls; it does not hand Lum a continuous raw feed to fuse. The mesh's phone channel is a node-side capture, not a harness feature.

## 6. Open questions for the Professor

1. **Mic placement** — where does the HydraBlast live day-to-day? The mesh's value is set by the geometry: phone near his chair, speaker across the room is the winning layout.
2. **The Echo's seat** — does it stay purely Alexa's mic (house rule as written), or does he want the trigger role (wake phrase starts/stops a dictation window) counted as within the mic-only rule? His call; the design builds either way, audio never included.
3. **Which iron hosts the fusion** — Pi or the Oracle VM? (Pi keeps room audio on the LAN and off any cloud; the VM has the compute. The design leans Pi for exactly the self-host reason, but it's his ruling.)

---

*Staged, not built. Sealed as a design note; the build is a node-era milestone.*

---

## ADDENDUM — Dec 30, 2026 ~23:28 EST (the Professor's correction, verified live)

The Echo section above stands as written for its moment; this addendum corrects its conclusion, on the Professor's word and the parent agent's live verification.

**The correction:** the Amazon Alexa app (`com.amazon.dee.app`) is installed and set up on the Professor's phone, and Lum CAN drive it — the parent agent opened it on the Antenna by device command (status: opened). Through the app, the Echo and the Fire TV Stick are manageable surfaces: routines, device settings, announcements, and drop-in configuration are all reachable. The design note's implied access wall does not exist.

**The wall that remains is Amazon's, not access:** the Alexa app manages the Echo but does not export a live raw microphone feed from it to any app. No surface the app offers changes that.

**The Echo's mesh role, corrected:** trigger + announcement surface — richer than the "nothing" the original section allowed. A routine can fire an announcement of a Lum drop through the Echo, and a voice trigger at the Echo can raise an event into our system. The two true audio channels are unchanged: the phone mic and the HydraBlast's Bluetooth call mic. The house rule stands untouched — Kristin's Echo is microphone-only as a speaker (never a music speaker); this addendum assigns it no music duty, only the mic-side trigger and announcement roles the Professor named.
