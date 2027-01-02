#!/usr/bin/env python3
"""Inline storage-adapter.js + batsu-core.js into the src/*.tmpl.html
templates and write finished single-file widgets next to this script:

    src/roller.tmpl.html -> batsu-roller.html
    src/chip.tmpl.html   -> batsu-chip.html
    src/omen.tmpl.html   -> batsu-omen.html

The shipped HTML files make zero external requests and run standalone
in any WebView. Re-run after editing the core, adapter, or templates.
"""
from pathlib import Path

HERE = Path(__file__).resolve().parent

STORAGE = (HERE / "storage-adapter.js").read_text(encoding="utf-8")
CORE = (HERE / "batsu-core.js").read_text(encoding="utf-8")

JOBS = {
    "roller.tmpl.html": "batsu-roller.html",
    "chip.tmpl.html": "batsu-chip.html",
    "omen.tmpl.html": "batsu-omen.html",
    "glass.tmpl.html": "batsu-glass-embed.html",
}


def _glass_extras(html: str) -> str:
    """Glass embed extras: inline the d20 face rotations (DiceForge,
    MIT) and a snapshot of clips/manifest.json as the offline fallback."""
    import json

    rotations = "[]"
    fr = HERE / "assets" / "face-rotations.json"
    if fr.exists():
        rotations = json.dumps(json.loads(fr.read_text(encoding="utf-8"))["d20"]["rotations"])
    manifest = '{"rungs":{},"backgrounds":[],"hero":[],"rewards":[],"embarrass":[]}'
    mf = HERE.parent / "clips" / "manifest.json"
    if mf.exists():
        manifest = mf.read_text(encoding="utf-8")
    return html.replace("/*__FACE_ROTATIONS__*/", rotations).replace(
        "/*__FALLBACK_MANIFEST__*/", manifest
    )


def build() -> None:
    for src_name, out_name in JOBS.items():
        html = (HERE / "src" / src_name).read_text(encoding="utf-8")
        assert "/*__STORAGE__*/" in html and "/*__CORE__*/" in html, src_name
        html = html.replace("/*__STORAGE__*/", STORAGE).replace("/*__CORE__*/", CORE)
        if src_name == "glass.tmpl.html":
            html = _glass_extras(html)
        (HERE / out_name).write_text(html, encoding="utf-8")
        print(f"built {out_name} ({len(html)} bytes)")


if __name__ == "__main__":
    build()
