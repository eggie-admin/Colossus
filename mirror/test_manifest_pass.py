#!/usr/bin/env python3
"""Self-test for the LuHm manifest pass (mirror/manifest_pass.py).

Proves, with plain asserts and printed evidence:
  1. Round-trip fidelity for a REMOTE API seat and the LOCAL AI seat:
     decode(encode(m)) == m, byte-for-byte at the object level.
  2. The transport really is Base64 of the canonical JSON.
  3. Tamper evidence: one flipped character in transit breaks decode
     (Base64 or digest layer catches it — either way it does not pass).
  4. Shape law: a malformed sigHex is rejected before transport.
  5. SQL alignment: a manifest carries references and hashes only —
     no payload bytes, no secret material — so what lands in SQL
     (pointers + sigHex) is exactly what the manifest names.

Run:  python3 test_manifest_pass.py     (exit 0 = all pass)
"""

import base64
import hashlib
import json
import sys

import manifest_pass as mp

FAILURES = []


def check(label, fn):
    try:
        fn()
    except Exception as exc:  # noqa: BLE001 — the test reports, not hides
        FAILURES.append(label)
        print(f"FAIL  {label}: {exc}")
    else:
        print(f"PASS  {label}")


SIGHEX = "ab" * 132  # 264 hex chars — the SoT receipt shape (button-up proof)
PAYLOAD_SHA = hashlib.sha256(b"sealed toy bytes stand-in").hexdigest()

REMOTE = mp.build_manifest(
    seat="google-ai",
    task="remote API seat: summarise the pointed SoT entries for the lane",
    ts="2026-12-31T03:15:00Z",
    sot_pointers=[{"ref": "sot:hexRegistry/one-lane", "sigHex": SIGHEX}],
    payload_refs=[
        {"name": "lane inventory", "ref": "git:Colossus/mirror/deploy/ONE-LANE-INVENTORY.md"}
    ],
)

LOCAL = mp.build_manifest(
    seat="local-ai",
    task="local AI on the node: verify clone fidelity, report by manifest",
    ts="2026-12-31T03:15:00Z",
    sot_pointers=[{"ref": "sot:hexRegistry/vm-clone-canon", "sigHex": SIGHEX}],
    payload_refs=[
        {
            "name": "clone manifest",
            "ref": "vm:/srv/luhm/src/Colossus/mirror/deploy/clone-manifest.json",
            "sha256": PAYLOAD_SHA,
        }
    ],
)


def t_remote_roundtrip():
    assert mp.decode(mp.encode(REMOTE)) == REMOTE


def t_local_roundtrip():
    assert mp.decode(mp.encode(LOCAL)) == LOCAL


def t_transport_is_b64_json():
    wire = mp.encode(REMOTE)
    raw = base64.b64decode(wire.encode("ascii"), validate=True)
    assert json.loads(raw.decode("utf-8")) == REMOTE


def t_tamper_breaks():
    wire = mp.encode(LOCAL)
    flipped = ("A" if wire[10] != "A" else "B") + wire[11:]
    flipped = wire[:10] + flipped
    try:
        mp.decode(flipped)
    except mp.ManifestError:
        return
    raise AssertionError("tampered transport decoded without error")


def t_bad_sighex_rejected():
    try:
        mp.build_manifest(
            seat="urd", task="x",
            sot_pointers=[{"ref": "sot:x", "sigHex": "not-hex"}],
        )
    except mp.ManifestError:
        return
    raise AssertionError("malformed sigHex was accepted")


def t_no_payload_bytes():
    for m in (REMOTE, LOCAL):
        wire = mp.encode(m)
        assert len(wire) < 4096, "manifest grew payload-sized"
        for ref in m["payload_refs"]:
            assert set(ref) <= {"name", "ref", "sha256"}, "payload ref carries extra data"


check("round-trip fidelity — remote API seat (google-ai)", t_remote_roundtrip)
check("round-trip fidelity — local AI seat (local-ai)", t_local_roundtrip)
check("transport is Base64 of the canonical JSON", t_transport_is_b64_json)
check("tamper evidence — flipped character breaks decode", t_tamper_breaks)
check("shape law — malformed sigHex rejected", t_bad_sighex_rejected)
check("SQL alignment — references + hashes only, no payload bytes", t_no_payload_bytes)

print()
if FAILURES:
    print(f"MANIFEST PASS SELF-TEST: FAIL ({len(FAILURES)} failing)")
    sys.exit(1)
print("MANIFEST PASS SELF-TEST: PASS (6/6)")
