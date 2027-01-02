#!/usr/bin/env python3
"""LuHm-OS manifest pass — the hardened Base64 pipeline for the goddess sidecar.

Implements the canon transport dialect exactly as written in canon, without
rewriting any doctrine:

  - Dialect law: ~/workspace/canon/aiManifestFormatV1.json
    (only current schema: luhmOs.aiTaskManifest.v2; instance filenames
    kebab-case .json; machine keys lowerCamelHump).
  - Field contract: ~/workspace/canon/CANON_BRIEF.md section 4 and
    ~/workspace/canon/aiTaskManifestV2.template.json.
  - Wire format (mirrors luhm-clone/tools/canonCompatibilityTransportAudit.py):
    canonical JSON (sort_keys, separators (",", ":"), ensure_ascii=False)
    -> ZIP/Deflate, single member "manifest.json", fixed 1980-01-01 stamp
    -> RFC 4648 Base64. Decode reverses it and re-validates.
  - Validation mirrors luhm-clone/tools/typedSqlStub.py putManifest:
    schema must be current, authority mutation/green/crown all false,
    manifest identity (taskId/sourceRef/scopeId) must match its ledger event.
  - Signing: the established tier pattern (luhm-dev/keys/sign_ebt_seal.py) —
    Tier 3 "SHA key", ECDSA P-521 with SHA-512, raw r||s sigHex
    (264 lowercase hex chars, inside the SQL 128..264 window).
    A manifest's sourceRef IS its sigHex: the signature is taken over the
    canonical bytes of the manifest with the sourceRef slot replaced by the
    sentinel "PENDING-SIGNATURE"; verify_manifest() reconstructs that body.
  - Secrets law: manifests and SQL rows carry pointers + sigHex only.
    Task content travels by file reference (inputRefs/outputRefs);
    no prompt text, reply text, key, token or password is ever embedded
    in a manifest or a SQL row.
  - SQL state: ~/workspace/luhm-dev/luhm-sot.db (candidate operational DB) —
    taskEnvelope / streamEvent / aiManifestStream / taskTransition /
    providerReceipt. Authority ceiling AMBER; verdict never self-GREENs
    (the DB CHECK enforces GREEN => crownStop = 1; this module never sets
    crownStop and never writes a GREEN verdict).

CLI:
  manifest_pass.py validate <manifest.json>
  manifest_pass.py encode   <manifest.json>          -> Base64 wire form
  manifest_pass.py decode   <wire.txt|->              -> canonical JSON
"""
from __future__ import annotations

import base64
import hashlib
import io
import json
import re
import sqlite3
import stat
import sys
import uuid
import zipfile
from datetime import datetime
from pathlib import Path

from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import ec
from cryptography.hazmat.primitives.asymmetric.utils import (
    decode_dss_signature,
    encode_dss_signature,
)

HERE = Path(__file__).resolve().parent
WORKSPACE = Path.home() / "workspace"
CANON_DIR = WORKSPACE / "canon"
DB_PATH = WORKSPACE / "luhm-dev" / "luhm-sot.db"
KEYS_DIR = WORKSPACE / "luhm-dev" / "keys" / "ecdsa-tiers-2026-12-24"
SIGN_KEY = KEYS_DIR / "private" / "tier3-sha-key.key.pem"
VERIFY_KEY = KEYS_DIR / "public" / "tier3-sha-key.pub.pem"
MANIFEST_DIR = HERE / "manifests"

TASK_SCHEMA = "luhmOs.aiTaskManifest.v2"
RECEIPT_SCHEMA = "luhmOs.providerExecutionReceipt.v1"
SIG_SENTINEL = "PENDING-SIGNATURE"
STOP_CONDITIONS = ("scopeComplete", "evidenceConflict", "sourceMismatch", "budgetExhausted")
RESPONSE_REQUIRED = ("providerId", "taskId", "sourceRef", "scopeId",
                     "responseId", "outputRefs", "claims", "timestamp")
HEX_RE = re.compile(r"^[0-9a-f]+$")
KEBAB_JSON_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*\.json$")


class ManifestError(ValueError):
    pass


# --------------------------------------------------------------------------
# Canonical form + signing
# --------------------------------------------------------------------------

def canonical_json(obj) -> bytes:
    return json.dumps(obj, sort_keys=True, ensure_ascii=False,
                      allow_nan=False, separators=(",", ":")).encode("utf-8")


def sha256_hex(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def _load_sign_key():
    return serialization.load_pem_private_key(SIGN_KEY.read_bytes(), password=None)


def _load_verify_key():
    return serialization.load_pem_public_key(VERIFY_KEY.read_bytes())


def sign_hex(data: bytes) -> str:
    """ECDSA P-521 / SHA-512, raw r||s hex (264 chars)."""
    key = _load_sign_key()
    der = key.sign(data, ec.ECDSA(hashes.SHA512()))
    r, s = decode_dss_signature(der)
    return (r.to_bytes(66, "big") + s.to_bytes(66, "big")).hex()


def verify_hex(data: bytes, sig_hex: str) -> bool:
    if not HEX_RE.match(sig_hex or "") or len(sig_hex) != 264:
        return False
    raw = bytes.fromhex(sig_hex)
    r = int.from_bytes(raw[:66], "big")
    s = int.from_bytes(raw[66:], "big")
    der = encode_dss_signature(r, s)
    try:
        _load_verify_key().verify(der, data, ec.ECDSA(hashes.SHA512()))
        return True
    except Exception:
        return False


def _sign_slot(manifest: dict, slot: str) -> dict:
    body = dict(manifest)
    body[slot] = SIG_SENTINEL
    return body


def sign_manifest(manifest: dict) -> str:
    """Return the sigHex that belongs in manifest['sourceRef']."""
    return sign_hex(canonical_json(_sign_slot(manifest, "sourceRef")))


def verify_manifest(manifest: dict) -> bool:
    sig = manifest.get("sourceRef", "")
    return verify_hex(canonical_json(_sign_slot(manifest, "sourceRef")), sig)


def sign_receipt(receipt: dict) -> str:
    return sign_hex(canonical_json(_sign_slot(receipt, "receiptSigHex")))


def verify_receipt(receipt: dict) -> bool:
    sig = receipt.get("receiptSigHex", "")
    return verify_hex(canonical_json(_sign_slot(receipt, "receiptSigHex")), sig)


# --------------------------------------------------------------------------
# Validation (mirrors typedSqlStub.putManifest + the v2 template contract)
# --------------------------------------------------------------------------

def _current_schemas() -> list:
    law = json.loads((CANON_DIR / "aiManifestFormatV1.json").read_text(encoding="utf-8"))
    return law["currentSchemas"]


def validate_manifest(m) -> None:
    if type(m) is not dict:
        raise ManifestError("manifest must be a JSON object")
    if m.get("schema") != TASK_SCHEMA or m.get("schema") not in _current_schemas():
        raise ManifestError(f"schema must be current dialect {TASK_SCHEMA}")
    for field in ("providerId", "capabilityId", "taskId", "scopeId"):
        v = m.get(field)
        if not isinstance(v, str) or not v or v == "UNKNOWN":
            raise ManifestError(f"{field} must be a non-empty resolved string")
    ref = m.get("sourceRef")
    if not isinstance(ref, str) or not HEX_RE.match(ref) or not (128 <= len(ref) <= 264):
        raise ManifestError("sourceRef must be 128..264 lowercase hex (ECDSA sigHex)")
    if not verify_manifest(m):
        raise ManifestError("sourceRef sigHex does not verify against the manifest body")
    refs = m.get("inputRefs")
    if not isinstance(refs, list) or not all(isinstance(x, str) and x for x in refs):
        raise ManifestError("inputRefs must be a list of non-empty reference strings")
    if m.get("requiredOutputSchema") != RECEIPT_SCHEMA:
        raise ManifestError(f"requiredOutputSchema must be {RECEIPT_SCHEMA}")
    budget = m.get("budget")
    if type(budget) is not dict or set(budget) != {"maxRequests", "maxParallel", "maxPasses"} \
            or any(type(v) is not int or v < 1 for v in budget.values()):
        raise ManifestError("budget must be {maxRequests,maxParallel,maxPasses} positive ints")
    stops = m.get("stopConditions")
    if not isinstance(stops, list) or not stops or not set(stops) <= set(STOP_CONDITIONS):
        raise ManifestError("stopConditions must be a non-empty subset of the canon set")
    authority = m.get("authority")
    if type(authority) is not dict or any(authority.get(k) is not False
                                          for k in ("mutation", "green", "crown")):
        raise ManifestError("authority mutation/green/crown must all be false (no self-approval)")


def validate_receipt(r) -> None:
    if type(r) is not dict:
        raise ManifestError("receipt must be a JSON object")
    if r.get("schema") != RECEIPT_SCHEMA:
        raise ManifestError(f"receipt schema must be {RECEIPT_SCHEMA}")
    for field in RESPONSE_REQUIRED:
        if field not in r:
            raise ManifestError(f"receipt missing required field {field}")
    if not isinstance(r["outputRefs"], list) or not all(
            isinstance(x, str) and x for x in r["outputRefs"]):
        raise ManifestError("receipt outputRefs must be non-empty reference strings")
    if not isinstance(r["claims"], list):
        raise ManifestError("receipt claims must be a list")
    sig = r.get("receiptSigHex")
    if not isinstance(sig, str) or not HEX_RE.match(sig) or len(sig) != 264:
        raise ManifestError("receiptSigHex must be a 264-char ECDSA sigHex")
    if not verify_receipt(r):
        raise ManifestError("receiptSigHex does not verify against the receipt body")


# --------------------------------------------------------------------------
# Wire transport: canonical JSON -> ZIP/Deflate -> RFC 4648 Base64
# --------------------------------------------------------------------------

def encode_transport(payload: dict) -> str:
    data = canonical_json(payload)
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w") as zf:
        info = zipfile.ZipInfo("manifest.json", date_time=(1980, 1, 1, 0, 0, 0))
        info.compress_type = zipfile.ZIP_DEFLATED
        info.external_attr = (stat.S_IFREG | 0o644) << 16
        zf.writestr(info, data)
    return base64.b64encode(buf.getvalue()).decode("ascii")


def decode_transport(wire: str) -> dict:
    try:
        raw = base64.b64decode(wire.strip(), validate=True)
    except Exception as e:
        raise ManifestError(f"base64 decode failed: {e}")
    if raw[:4] != b"PK\x03\x04":
        raise ManifestError("decoded payload is not a ZIP archive")
    with zipfile.ZipFile(io.BytesIO(raw)) as zf:
        names = zf.namelist()
        if names != ["manifest.json"]:
            raise ManifestError(f"archive must hold exactly ['manifest.json'], got {names}")
        if zf.testzip() is not None:
            raise ManifestError("ZIP integrity check failed")
        data = zf.read("manifest.json")
    payload = json.loads(data.decode("utf-8"))
    if canonical_json(payload) != data:
        raise ManifestError("payload is not in canonical (sorted) JSON form")
    if encode_transport(payload) != wire.strip():
        raise ManifestError("wire form is not the canonical encoding of its payload")
    return payload


# --------------------------------------------------------------------------
# Builders
# --------------------------------------------------------------------------

def now_iso() -> str:
    return datetime.now().astimezone().isoformat()


def new_task_id(seat_key: str) -> str:
    stamp = datetime.now().strftime("%Y%m%d-%H%M%S")
    return f"sidecar-{seat_key}-{stamp}-{uuid.uuid4().hex[:8]}"


def build_task_manifest(*, provider_id: str, capability_id: str, task_id: str,
                        scope_id: str, input_refs: list,
                        budget: dict | None = None) -> dict:
    m = {
        "schema": TASK_SCHEMA,
        "providerId": provider_id,
        "capabilityId": capability_id,
        "taskId": task_id,
        "sourceRef": SIG_SENTINEL,
        "scopeId": scope_id,
        "inputRefs": list(input_refs),
        "requiredOutputSchema": RECEIPT_SCHEMA,
        "budget": budget or {"maxRequests": 1, "maxParallel": 1, "maxPasses": 1},
        "stopConditions": list(STOP_CONDITIONS),
        "authority": {"mutation": False, "green": False, "crown": False},
    }
    m["sourceRef"] = sign_manifest(m)
    validate_manifest(m)
    return m


def build_receipt(*, provider_id: str, capability_id: str, task_manifest: dict,
                  output_refs: list, claims: list, model: str,
                  provider_response_id: str | None) -> dict:
    r = {
        "schema": RECEIPT_SCHEMA,
        "providerId": provider_id,
        "capabilityId": capability_id,
        "taskId": task_manifest["taskId"],
        "sourceRef": task_manifest["sourceRef"],
        "scopeId": task_manifest["scopeId"],
        "responseId": f"resp-{uuid.uuid4().hex[:16]}",
        "outputRefs": list(output_refs),
        "claims": claims,
        "timestamp": now_iso(),
        "model": model,
        "providerResponseId": provider_response_id,
        "receiptSigHex": SIG_SENTINEL,
    }
    r["receiptSigHex"] = sign_receipt(r)
    validate_receipt(r)
    return r


# --------------------------------------------------------------------------
# SQL ledger (candidate operational DB; pointers + sigHex only)
# --------------------------------------------------------------------------

class Ledger:
    def __init__(self, db_path: Path = DB_PATH):
        self.con = sqlite3.connect(db_path)
        self.con.execute("PRAGMA foreign_keys=ON")

    def close(self):
        self.con.close()

    def counts(self) -> dict:
        out = {}
        for t in ("taskEnvelope", "streamEvent", "aiManifestStream",
                  "taskTransition", "providerReceipt"):
            out[t] = self.con.execute(f"SELECT COUNT(*) FROM {t}").fetchone()[0]
        return out

    def _next_sequence(self) -> int:
        return self.con.execute(
            "SELECT COALESCE(MAX(sequenceId), -1) + 1 FROM streamEvent").fetchone()[0]

    def _transition(self, task_id, from_state, to_state, actor_id, evidence_ref, note):
        self.con.execute(
            "INSERT INTO taskTransition(taskId, fromState, toState, actorId,"
            " evidenceRef, note, at) VALUES (?,?,?,?,?,?,?)",
            (task_id, from_state, to_state, actor_id, evidence_ref, note, now_iso()))

    def open_task(self, manifest: dict, intent: str, worker_id: str = "lum") -> str:
        """Write envelope + stream event + manifest row + INTAKE->ROUTE.
        Returns the eventId. One transaction; fail-closed on any error."""
        validate_manifest(manifest)
        task_id = manifest["taskId"]
        event_id = f"evt-{task_id}"
        seq = self._next_sequence()
        packed = canonical_json(manifest).decode("utf-8")
        with self.con:
            self.con.execute(
                "INSERT INTO taskEnvelope(taskId, sourceRef, scopeId, intent,"
                " requestedBy, authorityCeiling, state, verdict, crownStop,"
                " envelopeJson, createdAt, updatedAt)"
                " VALUES (?,?,?,?,'professor','AMBER','INTAKE','UNKNOWN',0,?,?,?)",
                (task_id, manifest["sourceRef"], manifest["scopeId"], intent,
                 packed, now_iso(), now_iso()))
            self.con.execute(
                "INSERT INTO streamEvent(eventId, taskId, sourceRef, scopeId,"
                " workerId, sequenceId, eighthNote, observedAt, evidenceRef)"
                " VALUES (?,?,?,?,?,?,?,?,?)",
                (event_id, task_id, manifest["sourceRef"], manifest["scopeId"],
                 worker_id, seq, (seq % 8) + 1, now_iso(),
                 f"manifests/{task_id}.json"))
            self.con.execute(
                "INSERT INTO aiManifestStream(eventId, manifestJson, manifestSchema,"
                " providerId, capabilityId) VALUES (?,?,?,?,?)",
                (event_id, packed, manifest["schema"], manifest["providerId"],
                 manifest["capabilityId"]))
            self._transition(task_id, "INTAKE", "ROUTE", "lum",
                             f"manifests/{task_id}.b64.txt",
                             "manifest pass: outbound leg encoded, validated, ledgered")
            self.con.execute(
                "UPDATE taskEnvelope SET state='ROUTE', updatedAt=? WHERE taskId=?",
                (now_iso(), task_id))
        return event_id

    def record_receipt(self, receipt: dict, seat_agent_id: str) -> None:
        """Write providerReceipt + ROUTE->REPORT transition. One transaction."""
        validate_receipt(receipt)
        task_id = receipt["taskId"]
        row = self.con.execute(
            "SELECT sourceRef, scopeId FROM taskEnvelope WHERE taskId=?",
            (task_id,)).fetchone()
        if row is None:
            raise ManifestError(f"receipt for unknown taskId {task_id}")
        if row[0] != receipt["sourceRef"] or row[1] != receipt["scopeId"]:
            raise ManifestError("receipt identity does not match its task envelope")
        with self.con:
            self.con.execute(
                "INSERT INTO providerReceipt(receiptId, taskId, providerId,"
                " capabilityId, receiptJson, receivedAt) VALUES (?,?,?,?,?,?)",
                (receipt["responseId"], task_id, receipt["providerId"],
                 receipt["capabilityId"], canonical_json(receipt).decode("utf-8"),
                 receipt["timestamp"]))
            self._transition(task_id, "ROUTE", "REPORT", seat_agent_id,
                             f"manifests/{task_id}-receipt.json",
                             "manifest pass: return leg decoded, validated, receipted")
            self.con.execute(
                "UPDATE taskEnvelope SET state='REPORT', updatedAt=? WHERE taskId=?",
                (now_iso(), task_id))


# --------------------------------------------------------------------------
# Instance files (kebab-case law) under goddess-sidecar/manifests/
# --------------------------------------------------------------------------

def write_instance_files(task_id: str, manifest: dict, wire: str,
                         receipt: dict | None = None, receipt_wire: str | None = None):
    if not KEBAB_JSON_RE.match(f"{task_id}.json"):
        raise ManifestError(f"taskId {task_id} breaks kebab-case instance filename law")
    MANIFEST_DIR.mkdir(parents=True, exist_ok=True)
    (MANIFEST_DIR / f"{task_id}.json").write_bytes(canonical_json(manifest) + b"\n")
    (MANIFEST_DIR / f"{task_id}.b64.txt").write_text(wire + "\n", encoding="utf-8")
    if receipt is not None:
        (MANIFEST_DIR / f"{task_id}-receipt.json").write_bytes(
            canonical_json(receipt) + b"\n")
    if receipt_wire is not None:
        (MANIFEST_DIR / f"{task_id}-receipt.b64.txt").write_text(
            receipt_wire + "\n", encoding="utf-8")


def write_ref_file(task_id: str, suffix: str, text: str) -> str:
    """Write task content to a file and return its workspace-relative ref.
    Content lives in files; manifests/SQL carry only the pointer."""
    MANIFEST_DIR.mkdir(parents=True, exist_ok=True)
    name = f"{task_id}-{suffix}"
    (MANIFEST_DIR / name).write_text(text, encoding="utf-8")
    return f"goddess-sidecar/manifests/{name}"


def read_ref(ref: str) -> str:
    return (WORKSPACE / ref).read_text(encoding="utf-8")


# --------------------------------------------------------------------------
# CLI
# --------------------------------------------------------------------------

def main(argv):
    if len(argv) < 2:
        print(__doc__)
        return 2
    cmd = argv[0]
    if cmd == "validate":
        m = json.loads(Path(argv[1]).read_text(encoding="utf-8"))
        validate_manifest(m)
        print(f"VALID {m['schema']} taskId={m['taskId']} sigHex verified")
        return 0
    if cmd == "encode":
        m = json.loads(Path(argv[1]).read_text(encoding="utf-8"))
        validate_manifest(m)
        print(encode_transport(m))
        return 0
    if cmd == "decode":
        wire = sys.stdin.read() if argv[1] == "-" else Path(argv[1]).read_text(encoding="utf-8")
        payload = decode_transport(wire)
        if payload.get("schema") == TASK_SCHEMA:
            validate_manifest(payload)
        elif payload.get("schema") == RECEIPT_SCHEMA:
            validate_receipt(payload)
        print(canonical_json(payload).decode("utf-8"))
        return 0
    print(f"unknown command: {cmd}", file=sys.stderr)
    return 2


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
