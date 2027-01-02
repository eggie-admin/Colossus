#!/bin/bash
# Finalize the Boss Dice clip library:
#  1. mux house-TTS voice lines into reward / embarrassment scenes (dub-after)
#  2. write manifest.json from whatever clips actually landed
set -u
cd "$(dirname "$0")"

mux() { # mux <clip> <line.mp3> <delay_ms>
  local clip="$1" line="$2" delay="$3"
  [ -f "$clip" ] && [ -f "$line" ] || return 0
  local tmp="${clip%.mp4}-dub.mp4"
  ffmpeg -y -v error -i "$clip" -i "$line" \
    -filter_complex "[1:a]adelay=${delay}|${delay},apad[a]" \
    -map 0:v -map "[a]" -c:v copy -c:a aac -shortest "$tmp" \
    && mv "$tmp" "$clip" && echo "dubbed $clip <- $line"
}
mux roll-reward-01.mp4    voice/line-reward-01.mp3    1500
mux roll-reward-02.mp4    voice/line-reward-02.mp3    1500
mux roll-reward-03.mp4    voice/line-reward-03.mp3    1500
mux roll-embarrass-01.mp4 voice/line-embarrass-01.mp3 1200
mux roll-embarrass-02.mp4 voice/line-embarrass-02.mp3 1200
mux roll-embarrass-03.mp4 voice/line-embarrass-03.mp3 1200

python3 - <<'PY'
import json, glob, os
def names(pat):
    return sorted(os.path.basename(p) for p in glob.glob(pat))
generic = names("roll-generic-*.mp4")
bar     = names("roll-bar-0*.mp4")
nat20   = names("roll-nat20-*.mp4") + names("roll-bar-nat20-*.mp4")
nat1    = names("roll-nat1-*.mp4")  + names("roll-bar-nat1-*.mp4")
middle  = generic + bar
manifest = {
  "version": 1,
  "note": "Boss Dice FMV library. Rungs map to clip file lists; the glass embed picks a random clip per rung. Generic + bar tumbles serve all middle rungs; backgrounds are generic tumbles shown blurred behind the live WebGL die.",
  "backgrounds": (generic[:3] if len(generic) >= 3 else generic),
  "hero": names("roll-hero-grin-*.mp4"),
  "rewards": names("roll-reward-*.mp4"),
  "embarrass": names("roll-embarrass-*.mp4"),
  "rungs": {
    "nat20": nat20,
    "17-19": middle,
    "11-16": middle,
    "5-10": middle,
    "2-4": middle,
    "nat1": nat1
  },
  "voice": {
    "roll-reward-01.mp4": "voice/line-reward-01.mp3",
    "roll-reward-02.mp4": "voice/line-reward-02.mp3",
    "roll-reward-03.mp4": "voice/line-reward-03.mp3",
    "roll-embarrass-01.mp4": "voice/line-embarrass-01.mp3",
    "roll-embarrass-02.mp4": "voice/line-embarrass-02.mp3",
    "roll-embarrass-03.mp4": "voice/line-embarrass-03.mp3"
  }
}
with open("manifest.json", "w") as f:
    json.dump(manifest, f, indent=2)
print("manifest written:",
      f"generic={len(generic)} bar={len(bar)} nat20={len(nat20)} nat1={len(nat1)}",
      f"hero={len(manifest['hero'])} rewards={len(manifest['rewards'])} embarrass={len(manifest['embarrass'])}")
PY
