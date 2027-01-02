#!/usr/bin/env python3
"""Register the mirror's real plugins in the SQL source of truth.

For each plugin below (every fact taken from its actual files — the
widget INDEX, the stream server's own docstring, the dispatcher's own
header, the mirror package.json version):
  1. hash the artifact the plugin wraps (SHA-256 of the real bytes);
  2. write a candidate-state statement naming the plugin, its version,
     and the artifact hash, and sign it with the Tier-3 SHA key
     (ECDSA P-521 / SHA-512 via the openssl CLI — the same route as
     luhm-dev/keys/sign_button_up_2026_12_30.py; statement + DER sig
     land in ~/workspace/luhm-dev/plugin-system-2026-12-30-sigs/);
  3. build the plugin manifest (mirror/plugin_system.py) carrying the
     SoT pointer + that sigHex, and write it to plugins/<id>.plugin.json;
  4. register pointer + sigHex in the SoT through luhm_admin.py
     register-hex — the ONLY write path used; this script never touches
     the DB itself;
  5. regenerate plugins/registry.json, the local index of what the SoT
     holds (id -> version, sigHex, sot ref, manifest ref, artifact hash).

Re-running re-signs (ECDSA is randomised) and re-registers with
INSERT OR REPLACE semantics; the registry index is rewritten to match.
Candidate state only; no Crown, no promotion.

Run:  python3 plugins/build_registry.py
"""

import hashlib
import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent          # mirror/plugins/
MIRROR = HERE.parent                            # mirror/
REPO = MIRROR.parent                            # Colossus repo root
LUHM_DEV = Path.home() / "workspace/luhm-dev"
KEYS = LUHM_DEV / "keys/ecdsa-tiers-2026-12-24"
PRIV = KEYS / "private/tier3-sha-key.key.pem"
PUB = KEYS / "public/tier3-sha-key.pub.pem"
SIGS = LUHM_DEV / "plugin-system-2026-12-30-sigs"

sys.path.insert(0, str(MIRROR))
import plugin_system as ps  # noqa: E402

# id, name, seat, kind, version, entry_points, capabilities, artifact path
PLUGINS = [
    (
        "dice-3d", "Boss Dice — the white d20", "lum", "widget", "1.1.0",
        {"javascript": "git:Colossus/widgets/boss-dice-stage.html"},
        ["dice:roll-d20", "widget:overlay"],
        REPO / "widgets/boss-dice-stage.html",
    ),
    (
        "task-list", "Task List — the handwritten sheet", "lum", "widget", "1.0.0",
        {"javascript": "git:Colossus/widgets/task-list.html"},
        ["task:list", "state:persist", "widget:overlay"],
        REPO / "widgets/task-list.html",
    ),
    (
        "task-list-mini", "Task List Mini — the glance", "lum", "widget", "1.0.0",
        {"javascript": "git:Colossus/widgets/task-list-mini.html"},
        ["task:list", "glance:mini", "state:persist"],
        REPO / "widgets/task-list-mini.html",
    ),
    (
        "mirror-stream", "LuHm Mirror — custom stream server", "local-ai",
        "service", "0.2.0",
        {"python": "git:Colossus/mirror/service/stream_server.py"},
        ["stream:serve", "hub:serve", "widget:shim-inject"],
        MIRROR / "service/stream_server.py",
    ),
    (
        "generation-dispatcher", "ComfyUI generation dispatcher", "local-ai",
        "generation", "0.2.0",
        {"python": "git:Colossus/mirror/generation/comfyui/dispatcher/dispatch.py"},
        ["generation:dispatch", "comfyui:prompt", "ceiling:enforce"],
        MIRROR / "generation/comfyui/dispatcher/dispatch.py",
    ),
    (
        "readback-sidecar", "Read-back Sidecar — chat text, spoken back",
        "lum", "service", "1.0.0",
        {"python": "git:Colossus/mirror/plugins/readback_sidecar.py"},
        ["voice:read-back", "tts:synthesize-script", "chat:voice-note"],
        HERE / "readback_sidecar.py",
    ),
]


def der_to_raw(der: bytes) -> str:
    assert der[0] == 0x30
    i = 2
    if der[1] & 0x80:
        i = 2 + (der[1] & 0x7F)
    vals = []
    for _ in range(2):
        assert der[i] == 0x02
        ln = der[i + 1]
        v = der[i + 2:i + 2 + ln]
        vals.append(v.lstrip(b"\x00").rjust(66, b"\x00"))
        i += 2 + ln
    return (vals[0] + vals[1]).hex()


def main():
    SIGS.mkdir(exist_ok=True)
    registry = {}
    for pid, name, seat, kind, version, eps, caps, artifact in PLUGINS:
        artifact_sha = hashlib.sha256(artifact.read_bytes()).hexdigest()
        manifest_ref = f"git:Colossus/mirror/plugins/{pid}.plugin.json"
        summary = (
            f"2026-12-30 plugin registered: {pid} v{version} ({kind}, seat {seat}), "
            f"artifact sha256={artifact_sha}, manifest at mirror/plugins/{pid}.plugin.json. "
            f"CANDIDATE, Crown STOP."
        )
        stmt = (
            "LUHM-PLUGIN-REGISTRY-CANDIDATE-STATE\n"
            "date: 2026-12-30\n"
            f"slug: plugin-{pid}\n"
            f"summary: {summary}\n"
            f"pointer: {manifest_ref}\n"
            "signer: tier3-sha-key (P-521/SHA-512)\n"
            "promotion: false\ncrownStop: STOP\n"
        )
        data = stmt.encode()
        txt = SIGS / f"plugin-{pid}.txt"
        derp = SIGS / f"plugin-{pid}.sig.der"
        txt.write_bytes(data)
        subprocess.run(["openssl", "dgst", "-sha512", "-sign", str(PRIV),
                        "-out", str(derp), str(txt)], check=True, capture_output=True)
        v = subprocess.run(["openssl", "dgst", "-sha512", "-verify", str(PUB),
                            "-signature", str(derp), str(txt)],
                           capture_output=True, text=True)
        if "Verified OK" not in v.stdout:
            sys.exit(f"verify FAILED for {pid}: {v.stdout} {v.stderr}")
        sig_hex = der_to_raw(derp.read_bytes())
        assert len(sig_hex) == 264, (pid, len(sig_hex))
        hex_key = hashlib.sha256(data).hexdigest()
        sot_ref = f"sot:hexRegistry/{hex_key}"

        manifest = ps.build_plugin_manifest(
            id=pid, name=name, seat=seat, kind=kind, version=version,
            entry_points=eps, capabilities=caps,
            sot={"ref": sot_ref, "sigHex": sig_hex},
        )
        (HERE / f"{pid}.plugin.json").write_text(
            json.dumps(manifest, indent=2, ensure_ascii=False) + "\n",
            encoding="utf-8",
        )
        pointer = f"{manifest_ref}; summary={summary}"
        # hexRegistry.kind carries a CHECK constraint (ECDSA_RECEIPT,
        # SSL_CERT, FIRMWARE_DRIVER, OTHER): plugin receipts register as
        # OTHER, with the pointer naming them as plugin manifests.
        r = subprocess.run(
            ["python3", str(LUHM_DEV / "luhm_admin.py"), "register-hex",
             hex_key, "OTHER", sig_hex, pointer],
            capture_output=True, text=True,
        )
        if r.returncode != 0:
            sys.exit(f"register-hex FAILED for {pid}: {r.stdout} {r.stderr}")
        registry[pid] = {
            "version": version,
            "sigHex": sig_hex,
            "sot_ref": sot_ref,
            "manifest_ref": manifest_ref,
            "artifact_sha256": artifact_sha,
        }
        print(f"registered {pid} v{version} — hexKey {hex_key[:16]}…")

    index = {
        "schema": "luhm.plugin-registry/1",
        "generated": "2026-12-30",
        "authority": "SQL source of truth (luhm-sot.db hexRegistry, via luhm_admin.py register-hex)",
        "plugins": registry,
    }
    (HERE / "registry.json").write_text(
        json.dumps(index, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    print(f"registry index written: {len(registry)} plugins")
    print("verify: OK all (openssl, ECDSA-with-SHA512 over P-521, self-verified)")


if __name__ == "__main__":
    main()
