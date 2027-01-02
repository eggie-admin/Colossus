# RUNBOOK-READY — first GPU window renders Lum's voice, zero prep left

*Audit + staging pass, Fri Jan 1, 2027. Companion to the runbook of
record (`~/workspace/colossus-repo/mirror/voice/VOICE-SPELLS-RUNBOOK.md`)
and the profile (`lum-voice-profile.json`, same folder). Tuning config:
`tuning/lum-tuning-config.json` in this stage. Reference spec:
`reference/README-REFERENCE-SPEC.md`.*

## What this VM already finished (verified in the Dec 31 build pass)

- CosyVoice fork (`eggie-admin/CosyVoice`, HEAD `06becc8`, Matcha-TTS
  submodule in place) cloned at `~/workspace/voice-spells-stage/CosyVoice`.
- Whole `cosyvoice/` package byte-compiles clean on Python 3.12.3.
- Venv at `venvs/cosyvoice` with the web layer installed and importing
  (fastapi 0.115.6, uvicorn 0.30.0, numpy 1.26.4, pydantic 2.7.0,
  HyperPyYAML 1.2.3). Import ladder walks to `cosyvoice/cli/cosyvoice.py`
  line 19–20 and stops — exactly at the GPU-gated wall below.

## The exact remaining GPU-gated set (nothing else is left)

1. **CUDA dependency stack — NOT installed, GPU node only.**
   `modelscope` plus `torch==2.3.1` (cu121 index), `onnxruntime-gpu`,
   `tensorrt-cu12*`, `deepspeed` from the fork's `requirements.txt`.
   Deliberately never installed here: multi-GB, CUDA-shaped, pointless
   on a GPU-less box (runbook step 2).
2. **Weights pull — NOT done, sealed to the GPU node.**
   `iic/CosyVoice2-0.5B` via modelscope (runbook step 3). No
   `pretrained_models/` exists in the stage; weights are never pulled
   into this sandbox on spec.
3. **Qwen3-TTS (spell #2) — NOT STAGED AT ALL.**
   No clone, no venv, no weights for `eggie-admin/Qwen3-TTS` exist in
   this stage. It originates the voice, so the tuning session needs
   its clone + deps + weights pulled on the node too (same pattern as
   CosyVoice steps 1–3).
4. **The reference clip — DOES NOT EXIST yet.**
   Created by ear in the tuning session (VoiceDesign candidates →
   Professor picks → `reference/lum-reference.wav` + exact transcript).
   This is HARD-BLOCK #7 (the by-ear session) and it can only happen
   after items 1–3 run on a node.
5. **Render / inference itself** — needs 1+2. No test render exists
   and none was faked; no CPU render of the full model was attempted
   as a substitute.

**Not GPU-gated and now done:** tuning config staged
(`tuning/lum-tuning-config.json`), reference format spec written,
test lines for the session written (in the config), this runbook.

## GPU window — exact command sequence

Run on the GPU node (Oracle VM once it stands, or own iron).
`$BASE` = the stage root on the node (rsync this stage there first —
sync, never hand-upload).

```bash
# 0. Stage the code (skip for CosyVoice if $BASE already carries this stage)
bash ~/workspace/colossus-repo/mirror/voice/stage-cosyvoice.sh "$BASE"

# 1. CUDA deps into the node venv (runbook step 2)
bash ~/workspace/colossus-repo/mirror/voice/stage-cosyvoice.sh "$BASE" --with-deps

# 2. Weights pull — the sealed step, on the node only (runbook step 3)
"$BASE/venvs/cosyvoice/bin/modelscope" download --model iic/CosyVoice2-0.5B \
  --local_dir "$BASE/models/CosyVoice2-0.5B"

# 3. Qwen3-TTS (spell #2) — clone + deps + its weights, same pattern
git clone https://github.com/eggie-admin/Qwen3-TTS "$BASE/src/Qwen3-TTS"
#    then its README install into "$BASE/venvs/qwen3-tts" and its model pull,
#    per that repo's own instructions, on the node.

# 4. Start the CosyVoice server (port 50000, node-local)
cd "$BASE/src/CosyVoice"
PYTHONPATH="$BASE/src/CosyVoice:$BASE/src/CosyVoice/third_party/Matcha-TTS" \
  "$BASE/venvs/cosyvoice/bin/python" runtime/python/fastapi/server.py \
  --port 50000 --model_dir "$BASE/models/CosyVoice2-0.5B"

# 5. TUNING SESSION (by ear — HARD-BLOCK #7, the Professor present)
#    a. Qwen3-TTS VoiceDesign: generate candidates from the design prompt
#       (prompt text is an ear parameter — set it in session, save the final
#        text into tuning/lum-tuning-config.json).
#    b. Professor picks the take -> reference/lum-reference.wav
#       + reference/lum-reference.txt (exact transcript).
#    c. Smoke + first real lines through the CosyVoice client:
"$BASE/venvs/cosyvoice/bin/python" runtime/python/fastapi/client.py
#       zero-shot, prompt = reference/lum-reference.wav,
#       lines = the test_lines_for_tuning_session in the tuning config.
#    d. Set the remaining ear fields in the tuning config (instruct string,
#       speed/pitch trims, Aqua amount) from what his ear approves.

# 6. Only after the voice exists: GPT-SoVITS fine-tune (spell #3),
#    on ~1 min+ of clean material in the designed voice.
```

## Readiness verdict (Jan 1, 2027)

| Item | Verdict |
|---|---|
| Megumi reference audio set | **ABSENT — and must stay absent as data.** Megumi is direction/archetype only by law (report §5/§6). No Lum reference clip exists yet; spec for the original clip is written (`reference/README-REFERENCE-SPEC.md`). |
| Tuning config / params | **STAGED (fixed this pass).** `tuning/lum-tuning-config.json`: engine order, CosyVoice2 zero-shot settings, 24 kHz, prompt-text law, register spec, session test lines. Ear parameters explicitly null — they are the Professor's, set in session. |
| GPU run command sequence | **DOCUMENTED (this file).** Zero prep left beyond the node itself. |
| GPU-gated remainder | CUDA deps install · CosyVoice2 weights pull · Qwen3-TTS full staging (clone+deps+weights) · reference-clip creation (by-ear session) · render. Exactly those five, nothing else. |
