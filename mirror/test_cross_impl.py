#!/usr/bin/env python3
"""Cross-implementation test: Python <-> JavaScript manifest pass.

The enterprise claim of the plugin system is that the pass is ONE
contract spoken identically by the Python authority and the JS layer.
This test proves it on the wire, in both directions, for both manifest
kinds (luhm.manifest/1 envelopes and luhm.plugin/1 plugin manifests):

  1. Python encodes a pass manifest  -> Node decodes + verifies digest,
     and the decoded object equals the Python original.
  2. Node encodes the same manifest  -> the wire is BYTE-IDENTICAL to
     Python's wire, and Python decodes it back to the original.
  3. Python encodes a real plugin manifest (dice-3d, from plugins/)
     -> Node decodes + verifies.
  4. Node encodes it                  -> byte-identical wire, Python
     decodes it back to the original.
  5. A tampered wire is rejected by the OTHER implementation
     (Node rejects Python's tampered wire and vice versa).

Run:  python3 test_cross_impl.py     (exit 0 = all pass)
Requires: node on PATH (stdlib only on the JS side — no npm install).
"""

import json
import subprocess
import sys
import tempfile
from pathlib import Path

import manifest_pass as mp
import plugin_system as ps

HERE = Path(__file__).resolve().parent
FAILURES = []


def check(label, fn):
    try:
        fn()
    except Exception as exc:  # noqa: BLE001
        FAILURES.append(label)
        print(f"FAIL  {label}: {exc}")
    else:
        print(f"PASS  {label}")


def node(*args):
    return subprocess.run(
        ["node", *args], capture_output=True, text=True, cwd=HERE, check=False
    )


SIGHEX = "ab" * 132
MANIFEST = mp.build_manifest(
    seat="google-ai",
    task="cross-implementation check: the pass is one contract",
    ts="2026-12-31T03:50:00Z",
    sot_pointers=[{"ref": "sot:hexRegistry/plugin-system", "sigHex": SIGHEX}],
    payload_refs=[
        {"name": "plugin spec", "ref": "git:Colossus/mirror/PLUGIN-SYSTEM.md"}
    ],
)
PLUGIN = json.loads(
    (HERE / "plugins" / "dice-3d.plugin.json").read_text(encoding="utf-8")
)


def _tmp_pair(tmp, stem):
    return Path(tmp) / f"{stem}.json", Path(tmp) / f"{stem}.wire"


def t_py_encodes_js_decodes_manifest():
    with tempfile.TemporaryDirectory() as tmp:
        src, wire = _tmp_pair(tmp, "m")
        out = Path(tmp) / "m.out.json"
        src.write_text(json.dumps(MANIFEST), encoding="utf-8")
        wire.write_text(mp.encode(MANIFEST) + "\n", encoding="utf-8")
        r = node("manifest_pass.js", "decode", str(wire), str(out))
        assert r.returncode == 0, r.stderr
        assert json.loads(out.read_text(encoding="utf-8")) == MANIFEST


def t_js_encodes_py_decodes_manifest():
    with tempfile.TemporaryDirectory() as tmp:
        src, wire = _tmp_pair(tmp, "m")
        src.write_text(json.dumps(MANIFEST), encoding="utf-8")
        r = node("manifest_pass.js", "encode", str(src), str(wire))
        assert r.returncode == 0, r.stderr
        js_wire = wire.read_text(encoding="utf-8").strip()
        assert js_wire == mp.encode(MANIFEST), "JS wire differs from Python wire"
        assert mp.decode(js_wire) == MANIFEST


def t_py_encodes_js_decodes_plugin():
    with tempfile.TemporaryDirectory() as tmp:
        wire = Path(tmp) / "p.wire"
        out = Path(tmp) / "p.out.json"
        wire.write_text(ps.encode_plugin(PLUGIN) + "\n", encoding="utf-8")
        r = node("plugin_system.js", "decode", str(wire), str(out))
        assert r.returncode == 0, r.stderr
        assert json.loads(out.read_text(encoding="utf-8")) == PLUGIN


def t_js_encodes_py_decodes_plugin():
    with tempfile.TemporaryDirectory() as tmp:
        src, wire = _tmp_pair(tmp, "p")
        src.write_text(json.dumps(PLUGIN), encoding="utf-8")
        r = node("plugin_system.js", "encode", str(src), str(wire))
        assert r.returncode == 0, r.stderr
        js_wire = wire.read_text(encoding="utf-8").strip()
        assert js_wire == ps.encode_plugin(PLUGIN), "JS wire differs from Python wire"
        assert ps.decode_plugin(js_wire) == PLUGIN


def t_cross_tamper_rejected():
    with tempfile.TemporaryDirectory() as tmp:
        wire = Path(tmp) / "bad.wire"
        good = mp.encode(MANIFEST)
        bad = ("A" if good[12] != "A" else "B")
        wire.write_text(good[:12] + bad + good[13:] + "\n", encoding="utf-8")
        r = node("manifest_pass.js", "verify", str(wire))
        assert r.returncode != 0, "Node accepted a tampered Python wire"
        # and the other way: Node encodes, Python rejects the tamper
        src, jwire = _tmp_pair(tmp, "j")
        src.write_text(json.dumps(MANIFEST), encoding="utf-8")
        r = node("manifest_pass.js", "encode", str(src), str(jwire))
        assert r.returncode == 0, r.stderr
        jgood = jwire.read_text(encoding="utf-8").strip()
        jbad = jgood[:20] + ("A" if jgood[20] != "A" else "B") + jgood[21:]
        try:
            mp.decode(jbad)
        except mp.ManifestError:
            return
        raise AssertionError("Python accepted a tampered JS wire")


check("manifest pass — Python encodes, Node decodes + verifies", t_py_encodes_js_decodes_manifest)
check("manifest pass — Node encodes (byte-identical), Python decodes", t_js_encodes_py_decodes_manifest)
check("plugin manifest — Python encodes, Node decodes + verifies", t_py_encodes_js_decodes_plugin)
check("plugin manifest — Node encodes (byte-identical), Python decodes", t_js_encodes_py_decodes_plugin)
check("tamper rejected across implementations, both directions", t_cross_tamper_rejected)

print()
if FAILURES:
    print(f"CROSS-IMPLEMENTATION TEST: FAIL ({len(FAILURES)} failing)")
    sys.exit(1)
print("CROSS-IMPLEMENTATION TEST: PASS (5/5)")
