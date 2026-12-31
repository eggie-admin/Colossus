# Smoke results — voice spells staging, Wed Dec 30, 2026

*What ran, verbatim, and what did not. Sandbox VM (this machine),
alongside the Professor's hangout, ~23:05 EST.*

## Fork verification (GitHub API, this run)

```text
eggie-admin/CosyVoice fork=true parent=QwenAudio/CosyVoice
eggie-admin/GPT-SoVITS fork=true parent=RVC-Boss/GPT-SoVITS
eggie-admin/Qwen3-TTS fork=true parent=QwenLM/Qwen3-TTS
eggie-admin/RealtimeTTS fork=true parent=KoljaB/RealtimeTTS
```

## Environment facts (this VM)

```text
$ nvidia-smi
/bin/bash: line 1: nvidia-smi: command not found
$ python3 --version
Python 3.12.3
$ df -h ~/workspace
/dev/mapper/rv  450G  245G  205G  55% /home/hatch
$ free -m  (total)  Mem: 7997
```

No GPU, ~8 GB RAM. Dependency install and synthesis are GPU-node
work by design, not sandbox work.

## Clone of spell #1 (the fork), sandbox staging

```text
$ git clone --depth 1 --recurse-submodules --shallow-submodules \
    https://github.com/eggie-admin/CosyVoice.git \
    ~/workspace/voice-spells-stage/CosyVoice
Submodule 'third_party/Matcha-TTS' (https://github.com/shivammehta25/Matcha-TTS.git) registered for path 'third_party/Matcha-TTS'
Submodule path 'third_party/Matcha-TTS': checked out 'dd9105b34bf2be2230f4aa1e4769fb586a3c824e'
exit=0
$ du -sh CosyVoice
7.3M	CosyVoice
```

## Read from the fork (plain text only)

- `requirements.txt` pins, load-bearing lines:
  `torch==2.3.1` + `torchaudio==2.3.1` (cu121 index),
  `fastapi==0.115.6`, `uvicorn==0.30.0`, `modelscope==1.20.0`,
  `onnxruntime-gpu==1.18.0; sys_platform == 'linux'`,
  `tensorrt-cu12==10.13.3.9; sys_platform == 'linux'`.
  A CUDA-shaped, multi-GB install — GPU node only.
- `runtime/python/fastapi/server.py` (the headless run model):
  `--port` default `50000`; `--model_dir` default
  `iic/CosyVoice2-0.5B`; `uvicorn.run(app, host="0.0.0.0", ...)`.
  No auth in the server itself — lane proxy + firewall govern.
- `runtime/python/grpc/` sits beside the FastAPI runtime
  (`server.py`, `cosyvoice.proto`) — the alternative serving mode,
  not chosen.
- No `pretrained_models/` directory — weights not pulled (by design).

## Package validation (this package's own files)

```text
$ python3 -m json.tool lum-voice-profile.json
JSON VALID: lum-voice-profile.json
$ bash -n stage-cosyvoice.sh
BASH OK: stage-cosyvoice.sh
$ (unit template section/placeholder check)
UNIT TEMPLATE OK: sections + ExecStart + WantedBy present
placeholders: ['__BASE__', '__MODEL_DIR__', '__PYTHON__', '__USER__', '__VOICEPORT__', '__WANTEDBY__']
```

## NOT run — stated plainly

- **No compile, import, install, or execution against the cloned
  fork.** The clone's content failed a runtime execution-risk check
  in this sandbox (repository content can run code during ordinary
  processing — hooks/filters). After the clone landed, the code was
  read as plain text only. Processing it here needs the Professor's
  explicit go-ahead (the C7 pattern).
- **No dependency install.** The pinned CUDA stack on a GPU-less,
  ~8 GB VM would prove nothing about the lane.
- **No model weights.** CosyVoice2-0.5B is a sealed step for the
  GPU node (runbook step 3); nothing multi-GB was downloaded into
  the sandbox on spec.
- **No synthesis, no render, nothing faked.** No tuned Lum voice
  exists yet. Term book #25's "finished" is not met.
