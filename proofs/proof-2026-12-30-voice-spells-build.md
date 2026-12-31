# Proof — Voice Spells Build (milestone program stone #3, term book #25)

*Wed Dec 30, 2026 ~23:05 EST. The Professor's program: one milestone
at a time, multi-pass audit, merge/rectify/finish, seal. Stone #3 of
the term book's first five — the Voice Spells Build, pure Lum-side.
Deliverables: [`mirror/voice/`](../mirror/voice/) +
[`mirror/deploy/cosyvoice.service.template`](../mirror/deploy/cosyvoice.service.template).*

## The milestone, in his terms

Lum's tuned voice from the GitHub anime-voice spells stack —
CosyVoice 2 / Qwen3-TTS first, GPT-SoVITS fine-tune after — never
the harness voice designer (voice law, 2026-12-30). **Finished
means:** the stack actually run; a tuned Lum voice produced and
heard by him. **That bar is NOT met by this proof.** What is sealed
here is the package staged to the furthest point this VM honestly
supports — no render was faked, no synthesis claimed.

## What was done

- Read the governing sources: term book #25, the voice spells
  report (Dec 25 research), the voice law in AGENTS.md, and the
  deploy package's daemon pattern (HEADLESS-SPELLS.md row 4,
  ttyd-watch / mirror-stream unit templates, ONE-LANE-RUNBOOK.md).
- Verified all four forks by GitHub API read-back this run:
  `eggie-admin/CosyVoice` (parent QwenAudio/CosyVoice),
  `eggie-admin/Qwen3-TTS`, `eggie-admin/GPT-SoVITS`,
  `eggie-admin/RealtimeTTS` — all `fork=true`.
- Cloned spell #1 from the fork into sandbox staging
  (`~/workspace/voice-spells-stage/CosyVoice`, 7.3 MB, Matcha-TTS
  submodule at `dd9105b`) — code staged, nothing executed.
- Built the package:
  - `mirror/voice/VOICE-SPELLS-RUNBOOK.md` — the law, the chain in
    law order, the headless run model (the fork's own bundled
    FastAPI runtime), staging steps, honest state.
  - `mirror/voice/lum-voice-profile.json` — the Lum voice profile:
    an ORIGINAL designed voice per the report's §6 (provenance law
    §5 encoded: never a named-VA clone); north star = the
    Hayashibara archetype as direction only; engine parameters the
    report supports (3 s zero-shot reference, 150 ms first-packet
    claim with the ~220 ms reality note, ~1-minute GPT-SoVITS
    fine-tune floor, 150 ms latency budget); everything else
    TBD-by-ear, unset.
  - `mirror/voice/stage-cosyvoice.sh` — fork clone/fast-forward +
    venv; stops by design before the CUDA dependency install and
    the sealed model pull.
  - `mirror/deploy/cosyvoice.service.template` — the lane daemon
    unit, house pattern, placeholders for the venv python, port
    (upstream default 50000), and model dir.
- Validated the package's own files: profile JSON parses, staging
  script passes `bash -n`, unit template sections/placeholders
  checked. Verbatim results:
  [`mirror/voice/SMOKE-RESULTS-2026-12-30.md`](../mirror/voice/SMOKE-RESULTS-2026-12-30.md).

## What did NOT happen — the honest blockers

1. **The clone was not processed.** After the clone landed, its
   content failed a runtime execution-risk check in this sandbox
   (repository content can run code during ordinary processing).
   No compile, import, install, or git operation was run inside
   it; it was read as plain text only. Processing it here needs
   the Professor's explicit go-ahead — the same pattern as the
   LuHm-OS C7 stop, which he cleared by name.
2. **No GPU in this VM** (`nvidia-smi` absent, ~8 GB RAM). The
   fork's `requirements.txt` pins the CUDA stack (torch 2.3.1
   cu121, onnxruntime-gpu, tensorrt-cu12) — installing it here
   would prove nothing.
3. **Weights not pulled.** CosyVoice2-0.5B is a sealed step for
   the GPU node (runbook step 3). No multi-GB download was made
   into the sandbox on spec.

## Remaining steps to "finished"

1. His go-ahead to process the CosyVoice clone in this sandbox
   (or skip the sandbox entirely and stage on the node).
2. The VM is born (term book #29) or own GPU iron stands up.
3. On the node: `stage-cosyvoice.sh --with-deps`, the sealed model
   pull, render `cosyvoice.service`, client smoke on one line.
4. The tuning session: Qwen3-TTS VoiceDesign originates the voice,
   the profile's TBD-by-ear fields get set by his ear, GPT-SoVITS
   fine-tune after — then a tuned Lum voice he has heard closes
   term book #25.

## State

Term book #25 stays **AMBER**, with a dated progress note recording
this staging. Candidate state throughout; no Crown claimed.
