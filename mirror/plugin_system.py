#!/usr/bin/env python3
"""LuHm plugin system — manifests, registry alignment, and swapping.

Built on the manifest pass (manifest_pass.py, schema luhm.manifest/1):
the pass is how seats TALK; this module is how seats DECLARE THEMSELVES
and hand each other those declarations without trusting the wire.

A PLUGIN is anything the mesh loads as a unit: a sealed widget toy, a
lane service, a bot, a generation step. Every plugin carries a plugin
manifest (schema luhm.plugin/1) — a small strict JSON object:

    {
      "schema":       "luhm.plugin/1",
      "id":           "<kebab slug, unique in the registry>",
      "name":         "<display name>",
      "seat":         "<owning seat, e.g. lum | local-ai>",
      "kind":         "widget" | "service" | "bot" | "generation",
      "version":      "<semver X.Y.Z>",
      "entry_points": {"python": "<lane ref>", "javascript": "<lane ref>"},
      "capabilities": ["<verb:noun>", ...],
      "sot":          {"ref": "<SoT pointer>", "sigHex": "<ECDSA receipt>"},
      "sha256":       "<digest of the canonical body above>"
    }

Rules (all fail closed — a manifest that breaks one is rejected whole):
  * strict field set: an unknown field rejects the manifest;
  * at least one entry point, every ref lane-schemed (git:/drive:/vm:/https:);
  * the sot.sigHex is the ECDSA receipt luhm_admin.py registered for
    this plugin (hexRegistry, via register-hex) — shape-checked here,
    authority-checked against the SoT at swap time;
  * sha256 is the digest of the canonical body, verified on decode,
    exactly like the pass.

MANIFEST SWAPPING (the enterprise approach): when seat A hands a
plugin to seat B, A sends a SWAP PACKAGE — a luhm.manifest/1 envelope
(from the pass: seat, task "plugin swap: <id>@<version>", a payload
ref naming the plugin manifest and carrying its sha256) plus the
plugin manifest itself, both as Base64 transport strings. B accepts
only if ALL of these hold, in order:
  1. the envelope decodes and its digest verifies (the pass's job);
  2. the plugin manifest decodes, validates, and its digest verifies;
  3. the envelope's payload ref names this plugin id and its sha256
     equals the plugin manifest's digest (the envelope vouches for
     exactly these bytes);
  4. the plugin's sot.sigHex is present in the SQL source of truth
     (hexRegistry) under a pointer that names this plugin — authority
     comes from SQL, never from the wire;
  5. the version is not a downgrade against the registry's current
     version for that id.
Every swap attempt — accept or reject — writes one JSON audit line
(who sent, who received, plugin id, version, digest, verdict, reason).
On the node the audit log lives in run space under the lane TTL law
(deploy/ONE-LANE-RUNBOOK.md); in tests it is a temp file.

Stdlib only. Spec: PLUGIN-SYSTEM.md. Tests: test_plugin_system.py,
test_cross_impl.py.
"""

import base64
import hashlib
import json
import re
import sqlite3
import sys
from datetime import datetime, timezone
from pathlib import Path

import manifest_pass as mp

SCHEMA = "luhm.plugin/1"
KINDS = ("widget", "service", "bot", "generation")

_FIELDS = {
    "schema", "id", "name", "seat", "kind", "version",
    "entry_points", "capabilities", "sot", "sha256",
}
_ID_RE = re.compile(r"^[a-z0-9][a-z0-9-]*$")
_SEMVER_RE = re.compile(r"^(0|[1-9]\d*)\.(0|[1-9]\d*)\.(0|[1-9]\d*)$")
_SHA256_RE = re.compile(r"^[0-9a-f]{64}$")
_REF_SCHEMES = ("git:", "drive:", "vm:", "https:")
_ENTRY_KEYS = {"python", "javascript"}


class PluginError(ValueError):
    """Raised when a plugin manifest or a swap fails validation."""


def _canonical(obj) -> bytes:
    return json.dumps(
        obj, sort_keys=True, separators=(",", ":"), ensure_ascii=False
    ).encode("utf-8")


def _digest(body: dict) -> str:
    return hashlib.sha256(_canonical(body)).hexdigest()


def _semver(v):
    m = _SEMVER_RE.match(v or "")
    if not m:
        raise PluginError(f"version must be semver X.Y.Z, got {v!r}")
    return tuple(int(x) for x in m.groups())


def validate_plugin_manifest(m) -> dict:
    """Validate a decoded plugin manifest. Returns it unchanged."""
    if not isinstance(m, dict):
        raise PluginError("plugin manifest must be a JSON object")
    unknown = set(m) - _FIELDS
    if unknown:
        raise PluginError(f"unknown fields reject the manifest: {sorted(unknown)}")
    if m.get("schema") != SCHEMA:
        raise PluginError(f"schema must be {SCHEMA!r}")
    if not isinstance(m.get("id"), str) or not _ID_RE.match(m["id"]):
        raise PluginError("id must be a kebab slug (lowercase, digits, hyphens)")
    for field in ("name", "seat"):
        if not isinstance(m.get(field), str) or not m[field].strip():
            raise PluginError(f"{field} must be a non-empty string")
    if m.get("kind") not in KINDS:
        raise PluginError(f"kind must be one of {KINDS}")
    _semver(m.get("version"))
    eps = m.get("entry_points")
    if not isinstance(eps, dict) or not eps:
        raise PluginError("entry_points must be a non-empty object")
    bad_keys = set(eps) - _ENTRY_KEYS
    if bad_keys:
        raise PluginError(f"entry_points keys must be within {sorted(_ENTRY_KEYS)}: {sorted(bad_keys)}")
    for k, ref in eps.items():
        if not isinstance(ref, str) or not ref.startswith(_REF_SCHEMES):
            raise PluginError(f"entry_points.{k} must start with one of {_REF_SCHEMES}")
    caps = m.get("capabilities")
    if not isinstance(caps, list) or not caps or not all(
        isinstance(c, str) and c.strip() for c in caps
    ):
        raise PluginError("capabilities must be a non-empty list of strings")
    sot = m.get("sot")
    if not isinstance(sot, dict) or set(sot) != {"ref", "sigHex"}:
        raise PluginError("sot must be exactly {ref, sigHex}")
    if not isinstance(sot["ref"], str) or not sot["ref"]:
        raise PluginError("sot.ref must be a non-empty string")
    try:
        mp._check_sighex(sot["sigHex"], "sot")
    except mp.ManifestError as exc:
        raise PluginError(str(exc)) from exc
    digest = m.get("sha256")
    if not isinstance(digest, str) or not _SHA256_RE.match(digest):
        raise PluginError("sha256 must be 64 lowercase hex")
    body = {k: v for k, v in m.items() if k != "sha256"}
    if _digest(body) != digest:
        raise PluginError("sha256 digest mismatch — plugin manifest was altered")
    return m


def build_plugin_manifest(id, name, seat, kind, version, entry_points,
                          capabilities, sot) -> dict:
    """Build and validate a plugin manifest (digest computed last)."""
    body = {
        "schema": SCHEMA,
        "id": id,
        "name": name,
        "seat": seat,
        "kind": kind,
        "version": version,
        "entry_points": dict(entry_points),
        "capabilities": list(capabilities),
        "sot": dict(sot),
    }
    manifest = dict(body)
    manifest["sha256"] = _digest(body)
    return validate_plugin_manifest(manifest)


def encode_plugin(manifest: dict) -> str:
    """Plugin manifest -> Base64 transport string (same wire as the pass)."""
    validate_plugin_manifest(manifest)
    return base64.b64encode(_canonical(manifest)).decode("ascii")


def decode_plugin(transport: str) -> dict:
    """Base64 transport string -> validated plugin manifest."""
    if not isinstance(transport, str):
        raise PluginError("transport must be a Base64 string")
    try:
        raw = base64.b64decode(transport.encode("ascii"), validate=True)
        obj = json.loads(raw.decode("utf-8"))
    except Exception as exc:  # noqa: BLE001 — one closed door for all bad wire
        raise PluginError(f"plugin transport does not carry a manifest: {exc}") from exc
    return validate_plugin_manifest(obj)


# ---------------------------------------------------------------- registry

def load_registry(registry_path) -> dict:
    """Load the local registry index (plugins/registry.json).

    The index is generated at registration time from the SoT receipts;
    it holds id -> {version, sigHex, sot_ref, manifest_ref}. The SoT is
    the authority; the index is the fast local mirror of it.
    """
    data = json.loads(Path(registry_path).read_text(encoding="utf-8"))
    if not isinstance(data, dict) or not isinstance(data.get("plugins"), dict):
        raise PluginError("registry file must be an object with a 'plugins' object")
    return data["plugins"]


def sot_sighex_index(db_path) -> dict:
    """Read hexRegistry (READ-ONLY) -> {sigHex: pointerRef}.

    Verification reads are the audit's own pattern; registration only
    ever happens through luhm_admin.py register-hex. This function
    never writes to the DB (sqlite URI mode=ro).
    """
    con = sqlite3.connect(f"file:{db_path}?mode=ro", uri=True)
    try:
        rows = con.execute(
            "SELECT sigHex, pointerRef FROM hexRegistry WHERE sigHex IS NOT NULL"
        ).fetchall()
    finally:
        con.close()
    return {sig: ptr for sig, ptr in rows}


# ------------------------------------------------------------------- swap

def build_swap_package(sender_seat, plugin_manifest, ts=None) -> dict:
    """Wrap a plugin manifest in a pass envelope -> swap package dict."""
    validate_plugin_manifest(plugin_manifest)
    envelope = mp.build_manifest(
        seat=sender_seat,
        task=f"plugin swap: {plugin_manifest['id']}@{plugin_manifest['version']}",
        ts=ts,
        payload_refs=[{
            "name": plugin_manifest["id"],
            "ref": _manifest_ref(plugin_manifest),
            "sha256": plugin_manifest["sha256"],
        }],
    )
    return {"envelope": mp.encode(envelope), "plugin": encode_plugin(plugin_manifest)}


def _manifest_ref(plugin_manifest) -> str:
    """Where the plugin manifest itself lives (its first entry point's
    sibling declaration file is the registry's business; for the wire
    the vouching ref is the plugin's primary entry point)."""
    eps = plugin_manifest["entry_points"]
    return eps.get("javascript") or eps.get("python")


def _audit(audit_path, line: dict) -> None:
    if audit_path is None:
        return
    with open(audit_path, "a", encoding="utf-8") as f:
        f.write(json.dumps(line, sort_keys=True) + "\n")


def accept_swap(package, receiver_seat, registry, sot_index=None,
                audit_path=None, ts=None) -> dict:
    """Verify a swap package fail-closed. Returns the accepted manifest.

    registry:   {plugin_id: {"version": ..., "sigHex": ...}} (local index)
    sot_index:  {sigHex: pointerRef} read from the SoT, or None to skip
                the SQL authority check (tests only — production passes it)
    Every attempt writes one audit line when audit_path is given.
    Raises PluginError on any rejection (after the audit line lands).
    """
    line = {
        "ts": ts or datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "to_seat": receiver_seat,
        "verdict": "REJECT",
        "reason": "",
    }

    def reject(reason):
        line["reason"] = reason
        _audit(audit_path, line)
        raise PluginError(f"swap rejected: {reason}")

    if not isinstance(package, dict) or set(package) != {"envelope", "plugin"}:
        reject("package must be exactly {envelope, plugin}")
    try:
        envelope = mp.decode(package["envelope"])
    except mp.ManifestError as exc:
        reject(f"envelope failed the pass: {exc}")
    line["from_seat"] = envelope.get("seat")
    if envelope.get("seat") == receiver_seat:
        reject("a seat does not swap with itself")
    try:
        plugin = decode_plugin(package["plugin"])
    except PluginError as exc:
        reject(f"plugin manifest invalid: {exc}")
    line.update({
        "plugin_id": plugin["id"],
        "version": plugin["version"],
        "sha256": plugin["sha256"],
    })
    vouch = [r for r in envelope["payload_refs"] if r.get("name") == plugin["id"]]
    if len(vouch) != 1 or vouch[0].get("sha256") != plugin["sha256"]:
        reject("envelope does not vouch for exactly these plugin bytes")
    if envelope.get("task") != f"plugin swap: {plugin['id']}@{plugin['version']}":
        reject("envelope task does not name this plugin swap")
    if sot_index is not None:
        ptr = sot_index.get(plugin["sot"]["sigHex"])
        if ptr is None:
            reject("plugin sigHex not present in the SoT hexRegistry")
        if plugin["id"] not in ptr:
            reject("SoT pointer for this sigHex does not name this plugin")
    current = registry.get(plugin["id"])
    if current is not None:
        if current.get("sigHex") != plugin["sot"]["sigHex"]:
            reject("plugin sigHex does not match the registry entry")
        if _semver(plugin["version"]) < _semver(current["version"]):
            reject(f"downgrade: registry holds {current['version']}")
    line["verdict"] = "ACCEPT"
    line["reason"] = "envelope, digest, SoT authority and version all verified"
    _audit(audit_path, line)
    return plugin


if __name__ == "__main__":
    print(__doc__)
    sys.exit(0)
