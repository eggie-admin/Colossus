#!/usr/bin/env bash
# stage-cosyvoice.sh — stage voice spell #1 (CosyVoice 2) from OUR fork.
#
# Voice law (2026-12-30): Lum's voice tunes from the GitHub anime-voice
# spells stack — CosyVoice 2 / Qwen3-TTS first, GPT-SoVITS fine-tune
# after — NEVER the harness voice designer. The fork is the vendor-rule
# pin: eggie-admin/CosyVoice (parent QwenAudio/CosyVoice, Apache-2.0).
#
# What this script does:
#   1. Clones (or fast-forwards) the fork into $BASE/src/CosyVoice,
#      submodules included (third_party/Matcha-TTS).
#   2. Creates the venv at $BASE/venvs/cosyvoice (uv if present, else
#      python3 -m venv).
#   3. STOPS before the dependency install unless --with-deps is given.
#      The fork's requirements.txt pins the CUDA build of torch
#      (cu121 index) — that install belongs on the GPU node, not on
#      whatever machine happens to run the staging step.
#   4. STOPS before the model pull. CosyVoice2-0.5B weights are a
#      separate sealed step (see VOICE-SPELLS-RUNBOOK.md).
#
# Usage: stage-cosyvoice.sh [BASE] [--with-deps]
#   BASE defaults to $HOME/luhm (the lane layout: src/, venvs/).
set -euo pipefail

BASE="${1:-$HOME/luhm}"
WITH_DEPS=0
for arg in "$@"; do
  [ "$arg" = "--with-deps" ] && WITH_DEPS=1
done

SRC="$BASE/src/CosyVoice"
VENV="$BASE/venvs/cosyvoice"
FORK_URL="https://github.com/eggie-admin/CosyVoice.git"

mkdir -p "$BASE/src" "$BASE/venvs"

if [ -d "$SRC/.git" ]; then
  echo "== fork present, fast-forwarding: $SRC"
  git -C "$SRC" pull --ff-only
  git -C "$SRC" submodule update --init --recursive
else
  echo "== cloning fork: $FORK_URL -> $SRC"
  git clone --recurse-submodules "$FORK_URL" "$SRC"
fi

if [ ! -x "$VENV/bin/python" ]; then
  echo "== creating venv: $VENV"
  if command -v uv >/dev/null 2>&1; then
    uv venv "$VENV"
  else
    python3 -m venv "$VENV"
  fi
else
  echo "== venv present: $VENV"
fi

if [ "$WITH_DEPS" = "1" ]; then
  echo "== installing dependencies (GPU-node step): $SRC/requirements.txt"
  "$VENV/bin/pip" install -r "$SRC/requirements.txt"
else
  echo "== STOP (by design): dependency install not run."
  echo "   On the GPU node, re-run with --with-deps:"
  echo "     $0 $BASE --with-deps"
  echo "   requirements.txt pins torch==2.3.1 from the cu121 index —"
  echo "   do not run that install on a GPU-less box and call it staging."
fi

echo "== STOP (by design): model weights not pulled."
echo "   Sealed model step (GPU node, see VOICE-SPELLS-RUNBOOK.md):"
echo "     modelscope download --model iic/CosyVoice2-0.5B --local_dir $BASE/models/CosyVoice2-0.5B"
echo "== staged: code at $SRC, venv at $VENV"
