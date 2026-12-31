#!/usr/bin/env python3
"""LuHm manifest pass — AI-to-AI talk as JSON + Base64, aligned to SQL.

Canon (AGENTS.md, chat-close law): "AI-to-AI talk goes as a JSON +
Base64 manifest pass aligned to SQL." Every seat in the mesh — the
remote API AIs reached through the lane façade and the local AI on the
node — hands work to another seat as a MANIFEST, never as a loose blob:

  * the manifest is a small JSON object (schema below),
  * transported as standard Base64 of its canonical UTF-8 encoding,
  * aligned to the SQL source of truth by POINTERS + sigHex only.

The SQL state file (luhm-dev/luhm-sot.db, via luhm_admin.py) holds the
pointers and the ECDSA receipts. Payloads NEVER travel inside a
manifest and NEVER enter SQL: a manifest carries payload REFERENCES
(a lane URI + SHA-256) and nothing more. What the manifest proves is
who sent it, what the task is, which SoT entries authorize it, and
that the bytes you decoded are the bytes that were encoded (SHA-256
digest over the canonical body, verified on decode).

Schema (luhm.manifest/1):

    {
      "schema":       "luhm.manifest/1",
      "seat":         "<sending seat, e.g. lum | urd | google-ai | local-ai>",
      "task":         "<one-line task statement>",
      "ts":           "<ISO-8601 UTC, optional>",
      "sot_pointers": [{"ref": "<SoT pointer>", "sigHex": "<hex>"}, ...],
      "payload_refs": [{"name": "<label>", "ref": "<lane uri>",
                        "sha256": "<64 hex>"}, ...],
      "sha256":       "<digest of the canonical body above>"
    }

sigHex shape is validated here (lowercase hex, even length); the
cryptographic verification of a receipt against the SoT is
luhm_admin.py's job, not the transport's.

Stdlib only. Run the proof:  python3 test_manifest_pass.py
Spec: MANIFEST-PASS.md (this directory).
"""

import base64
import binascii
import hashlib
import json
import re
import sys

SCHEMA = "luhm.manifest/1"

_HEX_RE = re.compile(r"^[0-9a-f]+$")
_SHA256_RE = re.compile(r"^[0-9a-f]{64}$")
# Lane reference schemes a payload may live under. A payload ref is a
# pointer, never the payload: git (workspace), drive (supply shelf),
# vm (node-local path), https (a provider URL the receiver may fetch).
_REF_SCHEMES = ("git:", "drive:", "vm:", "https:")


class ManifestError(ValueError):
    """Raised when a manifest or its transport form fails validation."""


def _canonical(obj) -> bytes:
    return json.dumps(
        obj, sort_keys=True, separators=(",", ":"), ensure_ascii=False
    ).encode("utf-8")


def _digest(body: dict) -> str:
    return hashlib.sha256(_canonical(body)).hexdigest()


def _check_sighex(value, where: str) -> None:
    if (
        not isinstance(value, str)
        or len(value) < 64
        or len(value) % 2 != 0
        or not _HEX_RE.match(value)
    ):
        raise ManifestError(
            f"{where}: sigHex must be lowercase hex, even length >= 64 chars"
        )


def validate_manifest(m) -> dict:
    """Validate a decoded manifest object. Returns it unchanged."""
    if not isinstance(m, dict):
        raise ManifestError("manifest must be a JSON object")
    if m.get("schema") != SCHEMA:
        raise ManifestError(f"schema must be {SCHEMA!r}")
    for field in ("seat", "task"):
        if not isinstance(m.get(field), str) or not m[field].strip():
            raise ManifestError(f"{field} must be a non-empty string")
    pointers = m.get("sot_pointers")
    if not isinstance(pointers, list):
        raise ManifestError("sot_pointers must be a list")
    for i, p in enumerate(pointers):
        if not isinstance(p, dict) or not isinstance(p.get("ref"), str) or not p["ref"]:
            raise ManifestError(f"sot_pointers[{i}].ref must be a non-empty string")
        _check_sighex(p.get("sigHex"), f"sot_pointers[{i}]")
    refs = m.get("payload_refs")
    if not isinstance(refs, list):
        raise ManifestError("payload_refs must be a list")
    for i, r in enumerate(refs):
        if not isinstance(r, dict) or not isinstance(r.get("name"), str) or not r["name"]:
            raise ManifestError(f"payload_refs[{i}].name must be a non-empty string")
        ref = r.get("ref")
        if not isinstance(ref, str) or not ref.startswith(_REF_SCHEMES):
            raise ManifestError(
                f"payload_refs[{i}].ref must start with one of {_REF_SCHEMES}"
            )
        if "sha256" in r and not _SHA256_RE.match(str(r["sha256"])):
            raise ManifestError(f"payload_refs[{i}].sha256 must be 64 lowercase hex")
    digest = m.get("sha256")
    if not isinstance(digest, str) or not _SHA256_RE.match(digest):
        raise ManifestError("sha256 must be 64 lowercase hex")
    body = {k: v for k, v in m.items() if k != "sha256"}
    if _digest(body) != digest:
        raise ManifestError("sha256 digest mismatch — manifest was altered in transit")
    return m


def build_manifest(seat, task, sot_pointers=None, payload_refs=None, ts=None) -> dict:
    """Build and validate a manifest. sot_pointers/payload_refs default empty."""
    body = {
        "schema": SCHEMA,
        "seat": seat,
        "task": task,
        "sot_pointers": list(sot_pointers or []),
        "payload_refs": list(payload_refs or []),
    }
    if ts is not None:
        body["ts"] = ts
    manifest = dict(body)
    manifest["sha256"] = _digest(body)
    return validate_manifest(manifest)


def encode(manifest: dict) -> str:
    """Manifest -> Base64 transport string (canonical JSON underneath)."""
    validate_manifest(manifest)
    return base64.b64encode(_canonical(manifest)).decode("ascii")


def decode(transport: str) -> dict:
    """Base64 transport string -> validated manifest. Raises ManifestError."""
    if not isinstance(transport, str):
        raise ManifestError("transport must be a Base64 string")
    try:
        raw = base64.b64decode(transport.encode("ascii"), validate=True)
    except (binascii.Error, UnicodeEncodeError) as exc:
        raise ManifestError(f"transport is not valid Base64: {exc}") from exc
    try:
        obj = json.loads(raw.decode("utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise ManifestError(f"transport does not carry a JSON manifest: {exc}") from exc
    return validate_manifest(obj)


if __name__ == "__main__":
    if len(sys.argv) == 2 and sys.argv[1] == "demo":
        demo = build_manifest(
            seat="lum",
            task="demo manifest — decode me and check the digest",
            sot_pointers=[{"ref": "sot:hexRegistry/demo", "sigHex": "ab" * 132}],
            payload_refs=[
                {"name": "sealed toy", "ref": "git:Colossus/widgets/dice-3d.html"}
            ],
        )
        wire = encode(demo)
        back = decode(wire)
        print(wire)
        print("round-trip identical:", back == demo)
    else:
        print(__doc__)
