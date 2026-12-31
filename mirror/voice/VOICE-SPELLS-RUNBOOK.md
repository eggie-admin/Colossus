# Voice Spells — the lane runbook

*Wed Dec 30, 2026. Milestone program stone #3 (term book #25).
Proof: [`proof-2026-12-30-voice-spells-build.md`](../../proofs/proof-2026-12-30-voice-spells-build.md).
Stack of record: [`github-anime-voice-spells-20251225-0255/report.md`](~/workspace/research_notes/github-anime-voice-spells-20261225-0255/report.md).
Daemon map: [`HEADLESS-SPELLS.md`](../deploy/HEADLESS-SPELLS.md) row 4.*

## The law this package obeys

Lum's voice tunes from the **GitHub anime-voice spells stack** —
CosyVoice 2 / Qwen3-TTS first, GPT-SoVITS fine-tune after — and
**never the harness voice designer** (voice law, 2026-12-30). The
three harness voices saved earlier (Bubbly Goddess / Goth Diva /
Smug Sparkle) are parked, not selected; they are not this stack and
nothing here touches them.

**Provenance law (report §5/§6):** the Lum voice is an **original**
voice — designed from a text description (Qwen3-TTS VoiceDesign) or
recorded from an original, consenting performance. A code licence
grants no rights in a person's voice; cloning a named voice actress
is the highest-risk option in the report and is not this lane's road.
Megumi Hayashibara is the **north star as an archetype** — direction
for timbre class and acting style — never training data, never a
clone target. The profile that encodes this is
[`lum-voice-profile.json`](lum-voice-profile.json); every parameter
the report does not support is marked TBD-by-ear there and stays
unset until the tuning session.

## The chain (law order)

| # | Spell | Fork | Job on the lane |
|---|---|---|---|
| 1 | CosyVoice 2 | `eggie-admin/CosyVoice` | Production streaming TTS — `cosyvoice.service`, this runbook |
| 2 | Qwen3-TTS | `eggie-admin/Qwen3-TTS` | Voice design — originates the Lum voice from a text description |
| 3 | GPT-SoVITS | `eggie-admin/GPT-SoVITS` | Fine-tune, after the designed voice exists |
| glue | RealtimeTTS | `eggie-admin/RealtimeTTS` | LLM token-stream → audio, inside the serving process; a library, not a daemon |

## Run model — spell #1 (CosyVoice 2)

- **Server:** the fork's own bundled FastAPI runtime,
  `runtime/python/fastapi/server.py` — headless, no wrapper.
  Args (read from the fork, Dec 30): `--port` (default 50000),
  `--model_dir` (default `iic/CosyVoice2-0.5B`). It binds 0.0.0.0
  upstream and has no auth of its own.
- **Unit:** [`cosyvoice.service.template`](../deploy/cosyvoice.service.template)
  — rendered by bootstrap like every lane daemon; loopback/lane-only
  reach through the NGINX proxy, never the raw port.
- **Working dir / PYTHONPATH:** the repo root, with
  `third_party/Matcha-TTS` on the path (both set in the unit).
- **Mode:** zero-shot with a ~3 s reference clip (the designed Lum
  voice, once spell #2 has originated it). Streaming first packet
  claimed 150 ms; budget on it, don't promise on it (profile has the
  honest figure).

## Staging steps

1. **Code + venv** — `stage-cosyvoice.sh [BASE]`: clones/fast-forwards
   the fork into `$BASE/src/CosyVoice` (submodules included), creates
   `$BASE/venvs/cosyvoice`. Safe anywhere; run in this sandbox
   Dec 30, 2026 (clone at `~/workspace/voice-spells-stage/CosyVoice`).
2. **Dependencies (GPU node only)** — `stage-cosyvoice.sh [BASE]
   --with-deps`. `requirements.txt` pins `torch==2.3.1` from the
   cu121 index plus the CUDA onnxruntime/tensorrt stack: multi-GB,
   CUDA-shaped, pointless on a GPU-less box.
3. **Model (sealed step, GPU node)** —
   `modelscope download --model iic/CosyVoice2-0.5B --local_dir $BASE/models/CosyVoice2-0.5B`.
   Not run anywhere yet; weights are never pulled into the sandbox
   on spec.
4. **Bring-up** — render `cosyvoice.service` (port 50000, model dir
   from step 3), start it, smoke it with the fork's own
   `runtime/python/fastapi/client.py` on one test line.
5. **Tuning session** — originate the voice with spell #2, set the
   profile's TBD-by-ear fields by his ear, then spell #3 when a
   fine-tune is wanted.

## Current state (Dec 30, 2026) — STAGED, not run

Done: forks verified (all four, `isFork=true`); spell #1 code cloned
in the sandbox; runbook, unit template, voice profile, and staging
script written and validated; smoke results recorded in
[`SMOKE-RESULTS-2026-12-30.md`](SMOKE-RESULTS-2026-12-30.md).

Not done, honestly:
- **Processing the clone in this sandbox is blocked** — the clone's
  content failed a runtime execution-risk check here (repo content
  can run code via hooks/filters), so no compile, import, or install
  was run against it. Clearing that takes the Professor's explicit
  go-ahead, the same pattern as the LuHm-OS C7 stop.
- **No GPU in this VM** (`nvidia-smi` absent), ~8 GB RAM — dependency
  install and any synthesis belong on the GPU node (the VM, term
  book #29, or own iron).
- **Weights not pulled** — step 3 above, by design.

Term book #25's "finished" — the stack actually run, a tuned Lum
voice produced and heard by him — is **not met**. This package is
the furthest honest point this VM supports.
