# mirror/voice — the voice spells package

Lum's tuned voice, built from the GitHub anime-voice spells stack
(voice law, 2026-12-30: CosyVoice 2 / Qwen3-TTS first, GPT-SoVITS
fine-tune after — never the harness voice designer).

- [`VOICE-SPELLS-RUNBOOK.md`](VOICE-SPELLS-RUNBOOK.md) — the lane
  runbook: the law, the chain, the run model, the staging steps.
- [`lum-voice-profile.json`](lum-voice-profile.json) — the Lum voice
  profile: an ORIGINAL designed voice (report §6), north-star
  archetype, engine chain, and every by-ear parameter the report
  doesn't settle, marked TBD.
- [`stage-cosyvoice.sh`](stage-cosyvoice.sh) — stages spell #1 from
  our fork (`eggie-admin/CosyVoice`): code + venv; stops before the
  GPU-node dependency install and the sealed model pull.
- [`SMOKE-RESULTS-2026-12-30.md`](SMOKE-RESULTS-2026-12-30.md) —
  what actually ran in the sandbox, verbatim, and what honestly
  didn't.
- Daemon unit: [`../deploy/cosyvoice.service.template`](../deploy/cosyvoice.service.template).

State: **STAGED** (Dec 30, 2026). The stack has not run; no tuned
voice exists yet. Term book #25 stays AMBER — see the proof,
`proofs/proof-2026-12-30-voice-spells-build.md`.
