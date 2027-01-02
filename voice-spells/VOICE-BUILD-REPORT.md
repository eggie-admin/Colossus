# Voice Build Report — CosyVoice processing pass

*Thu Dec 31, 2026. Gate cleared by the Professor's informed go-ahead in
main chat ("I understand — process the CosyVoice repo anyway"), given
with plain knowledge that the clone's content twice tripped a runtime
execution-risk check. This pass processed the clone under that approval.
Runbook of record: `~/workspace/colossus-repo/mirror/voice/VOICE-SPELLS-RUNBOOK.md`;
voice profile: `lum-voice-profile.json` (same folder). No execution-risk
stop occurred during this pass.*

## What was processed

- **Clone verified in place:** `~/workspace/voice-spells-stage/CosyVoice`
  (fork `eggie-admin/CosyVoice`), HEAD `06becc8` — matches the staging
  record. Matcha-TTS submodule present at `dd9105b`, as staged.
  Working tree left clean (byte-compile residue removed after the pass).
- **Byte-compile pass (processing without executing module code):**
  `runtime/python/fastapi/server.py` and `client.py` compile OK; the
  entire `cosyvoice/` package compiles with exit 0. The fork's code is
  intact and syntactically sound on this box's Python 3.12.3.
- **Venv created:** `~/workspace/voice-spells-stage/venvs/cosyvoice`
  (system Python untouched; nothing installed system-wide).
- **Web layer installed and importing** (the runbook's own pinned
  versions where they exist): fastapi 0.115.6, uvicorn 0.30.0,
  numpy 1.26.4, pydantic 2.7.0, HyperPyYAML 1.2.3, tqdm 4.70.2,
  python-multipart. `import fastapi, uvicorn, numpy` verified.
- **Import ladder walked** against `runtime/python/fastapi/server.py`
  with the runbook's path layout (repo root + `third_party/Matcha-TTS`):
  tqdm → hyperpyyaml → **wall** (below). The server module itself gets
  as far as its line 27, `from cosyvoice.cli.cosyvoice import AutoModel`.

## The wall — exact, and twofold

`cosyvoice/cli/cosyvoice.py`, consecutive lines:

1. **Line 19 — `from modelscope import snapshot_download`.**
   Modelscope is the weights-fetch machinery: `AutoModel.__init__`
   calls `snapshot_download(model_dir)` to pull `iic/CosyVoice2-0.5B`.
   The runbook (step 3) seals the weights pull to the GPU node and
   states weights are never pulled into the sandbox on spec — so this
   pass did **not** install modelscope and did **not** pull weights,
   per the runbook, not per improvisation.
2. **Line 20 — `import torch`.** The fork's `requirements.txt` pins
   `torch==2.3.1` from the cu121 CUDA index, plus `onnxruntime-gpu`,
   `tensorrt-cu12*`, and `deepspeed` — a multi-GB CUDA-shaped stack.
   Runbook step 2 marks the dependency install **GPU node only**
   ("pointless on a GPU-less box"). This VM has no GPU (`nvidia-smi`
   absent) and ~8 GB RAM total. The CUDA stack was not installed.

## What runs / what does not

- **Runs:** the clone's full codebase byte-compiles; the FastAPI web
  layer imports clean in the venv; the server code is verified sound
  up to the model layer.
- **Does not run:** the server cannot finish importing, cannot start,
  and cannot synthesize — blocked by modelscope+weights (sealed) and
  torch/CUDA deps (GPU-node step), above.
- **Test render: NOT produced.** A CPU render of even one line is not
  feasible here: inference needs torch and the CosyVoice2-0.5B weights,
  both walled. No render was faked and no substitute voice was used —
  the harness voice designer is not this lane (voice law), so no
  stand-in sample exists or should.

## Exact next step that unblocks a first real render

On the GPU node (the Oracle VM once it stands, term book #29, or own
iron), in order — these are runbook steps 2–4, unchanged:

1. `stage-cosyvoice.sh [BASE] --with-deps` — installs the CUDA
   requirements into the node venv.
2. `modelscope download --model iic/CosyVoice2-0.5B --local_dir $BASE/models/CosyVoice2-0.5B`
   — the sealed weights pull, on the node.
3. Render `cosyvoice.service` (port 50000, that model dir), start it,
   smoke with the fork's `runtime/python/fastapi/client.py` on one
   test line.
4. Then the tuning session: spell #2 (Qwen3-TTS VoiceDesign)
   originates the Lum voice, the profile's `tbd_by_ear` fields are set
   by the Professor's ear, and zero-shot mode gets its ~3 s reference
   clip. Until that session, there is no Lum voice to render *with* —
   only the engine to render *through*.

## State after this pass

Term book #25 moves from STAGED to **PROCESSED, NODE-PENDING**: every
step this GPU-less VM can honestly perform is done and verified; the
remaining steps are the runbook's own GPU-node steps, gated on a node
standing — not on any further approval. The CosyVoice approval the
Professor gave is spent on exactly what it covered: processing this
clone.
