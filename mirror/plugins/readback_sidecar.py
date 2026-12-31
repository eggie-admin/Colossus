#!/usr/bin/env python3
"""Read-back Sidecar — chat text in, a spoken voice note out.

The Blue Mage absorption of the read-back spell, proven live on
Wed Dec 30, 2026: a 4-minute-21-second voice note of the Professor's
notes, synthesized from a speaker-labeled script through the tts CLI's
synthesize-script route with the default (speaking) voice. This module
makes that capability a first-class plugin of the witching-hour plugin
system (schema luhm.plugin/1, id `readback-sidecar`, seat lum).

What it does:
  - takes plain chat text (or a ready script file),
  - chunks the text into speaker turns sized for synthesize-script
    (the CLI chunks at 1200 chars; turns here cap at 1100 so a turn
    never straddles a chunk boundary),
  - renders through `/opt/hatch/bin/tts synthesize-script` with
    `--speaker <Name>=default` — the speaking voice, never a
    substitute — to a uniquely named MP3 in the output dir,
  - returns the artifact path plus the byte count and duration the
    tts CLI reports.

Stdlib only; the only external call is the tts CLI via subprocess.

Honest platform note (also in PLUGIN-SYSTEM.md): inside our own shell
surfaces, autoplay is our design choice. Inside the Muse app, an
attached voice note still starts on the listener's tap — no sidecar
can override the host app's playback gesture. This module produces
the note; where it plays from is the surface's law.

Run:
  python3 plugins/readback_sidecar.py --text "Read this back to me."
  python3 plugins/readback_sidecar.py --script notes.txt --dry-run
  python3 plugins/readback_sidecar.py --text-file chat.txt --out-dir DIR
"""

import argparse
import hashlib
import json
import re
import subprocess
import sys
from datetime import datetime
from pathlib import Path

TTS = "/opt/hatch/bin/tts"
DEFAULT_SPEAKER = "Lum"
DEFAULT_VOICE = "default"
MAX_TURN_CHARS = 1100  # under the CLI's 1200-char chunk size
DEFAULT_OUT_DIR = Path.home() / "workspace/your_files/readback"

_SENTENCE_END = re.compile(r"(?<=[.!?…])\s+")


def split_sentences(text: str) -> list:
    """Split prose into sentences, keeping hard newlines as breaks."""
    out = []
    for para in text.split("\n"):
        para = para.strip()
        if not para:
            continue
        out.extend(s.strip() for s in _SENTENCE_END.split(para) if s.strip())
    return out


def chunk_turns(text: str, max_chars: int = MAX_TURN_CHARS) -> list:
    """Pack sentences into speaker turns of at most max_chars each.

    A single sentence longer than the cap is hard-split on word
    boundaries — never mid-word, never silently dropped.
    """
    turns = []
    buf = ""
    for sent in split_sentences(text):
        while len(sent) > max_chars:
            cut = sent.rfind(" ", 0, max_chars)
            if cut <= 0:
                cut = max_chars
            head, sent = sent[:cut].strip(), sent[cut:].strip()
            if buf:
                turns.append(buf)
                buf = ""
            turns.append(head)
        if not buf:
            buf = sent
        elif len(buf) + 1 + len(sent) <= max_chars:
            buf = f"{buf} {sent}"
        else:
            turns.append(buf)
            buf = sent
    if buf:
        turns.append(buf)
    return turns


def build_script(text: str, speaker: str = DEFAULT_SPEAKER,
                 max_chars: int = MAX_TURN_CHARS) -> tuple:
    """Chat text -> (script text, turns) in synthesize-script format."""
    turns = chunk_turns(text, max_chars)
    script = "".join(f"{speaker}: {turn}\n" for turn in turns)
    return script, turns


def unique_out_path(out_dir: Path, text: str) -> Path:
    stamp = datetime.now().strftime("%Y%m%d-%H%M%S")
    tag = hashlib.sha256(text.encode()).hexdigest()[:6]
    return out_dir / f"readback-{stamp}-{tag}.mp3"


def render(text: str = None, script_file: str = None,
           speaker: str = DEFAULT_SPEAKER, voice: str = DEFAULT_VOICE,
           out_dir: Path = None, dry_run: bool = False) -> dict:
    """Render chat text (or a script file) to a spoken voice note.

    Returns {path, bytes, duration_secs, turns, dry_run}. With
    dry_run=True nothing is synthesized: the chunking is reported
    (and printed by the CLI) so the shape can be checked first.
    """
    if script_file:
        raw = Path(script_file).read_text(encoding="utf-8")
        if text is None:
            # A script file already carrying speaker labels is used
            # as-is; a plain-text file is chunked like chat text.
            if re.search(r"^\S[^:\n]{0,40}: ", raw, re.M):
                script, turns = raw, [ln for ln in raw.splitlines() if ln.strip()]
            else:
                script, turns = build_script(raw, speaker)
        else:
            script, turns = build_script(text, speaker)
    elif text is not None:
        script, turns = build_script(text, speaker)
    else:
        raise ValueError("render needs text or script_file")

    out_dir = Path(out_dir) if out_dir else DEFAULT_OUT_DIR
    out_path = unique_out_path(out_dir, script)

    if dry_run:
        return {"path": str(out_path), "bytes": 0, "duration_secs": None,
                "turns": turns, "script": script, "dry_run": True}

    out_dir.mkdir(parents=True, exist_ok=True)
    script_path = out_path.with_suffix(".script.txt")
    script_path.write_text(script, encoding="utf-8")
    r = subprocess.run(
        [TTS, "synthesize-script", "--script", str(script_path),
         "--speaker", f"{speaker}={voice}", "--output", str(out_path)],
        capture_output=True, text=True,
    )
    if r.returncode != 0:
        raise RuntimeError(f"tts synthesize-script FAILED: {r.stdout} {r.stderr}")
    info = json.loads(r.stdout.strip().splitlines()[-1])
    return {"path": info.get("path", str(out_path)),
            "bytes": info.get("bytes", out_path.stat().st_size),
            "duration_secs": info.get("duration_secs"),
            "turns": turns, "script": script, "dry_run": False}


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    src = ap.add_mutually_exclusive_group(required=True)
    src.add_argument("--text", help="chat text to read back")
    src.add_argument("--text-file", help="file of chat text to read back")
    src.add_argument("--script", help="script file (labeled or plain)")
    ap.add_argument("--speaker", default=DEFAULT_SPEAKER)
    ap.add_argument("--voice", default=DEFAULT_VOICE)
    ap.add_argument("--out-dir", default=str(DEFAULT_OUT_DIR))
    ap.add_argument("--dry-run", action="store_true",
                    help="print the chunking; synthesize nothing")
    a = ap.parse_args()

    text = a.text
    script_file = a.script
    if a.text_file:
        text = Path(a.text_file).read_text(encoding="utf-8")

    result = render(text=text, script_file=script_file, speaker=a.speaker,
                    voice=a.voice, out_dir=Path(a.out_dir),
                    dry_run=a.dry_run)
    if a.dry_run:
        print(f"DRY RUN — {len(result['turns'])} turn(s), speaker {a.speaker}:")
        for i, turn in enumerate(result["turns"], 1):
            body = turn.split(": ", 1)[-1] if ": " in turn else turn
            print(f"  turn {i}: {len(body)} chars — {body[:72]}…")
        print(f"would render to: {result['path']}")
    else:
        print(f"rendered: {result['path']}")
        print(f"bytes: {result['bytes']}  duration_secs: {result['duration_secs']}")
        print(f"turns: {len(result['turns'])}")


if __name__ == "__main__":
    main()
