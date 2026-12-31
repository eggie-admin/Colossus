#!/usr/bin/env python3
"""Self-test for the LuHm plugin system (mirror/plugin_system.py).

Proves, with plain asserts and printed evidence:
  1. A well-formed plugin manifest builds, encodes, decodes, verifies.
  2. Fail-closed schema: unknown field, bad kind, bad semver, empty
     entry points, unknown entry-point key, malformed sigHex, and a
     tampered digest are each rejected.
  3. Swap happy path: a package built by seat A is accepted by seat B
     against the real registry index + the real SoT sigHex index, and
     the ACCEPT lands in the audit log.
  4. Swap rejects, each with its audit line: tampered plugin digest,
     sigHex absent from the SoT, sigHex mismatch against the registry,
     a downgrade against the registry version, and a self-swap.

Run:  python3 test_plugin_system.py     (exit 0 = all pass)
The SoT check uses the live luhm-sot.db READ-ONLY when present; the
registry index is plugins/registry.json (generated at registration).
"""

import json
import sys
import tempfile
from pathlib import Path

import manifest_pass as mp
import plugin_system as ps

HERE = Path(__file__).resolve().parent
SOT_DB = Path.home() / "workspace/luhm-dev/luhm-sot.db"
REGISTRY = HERE / "plugins" / "registry.json"

FAILURES = []


def check(label, fn):
    try:
        fn()
    except Exception as exc:  # noqa: BLE001 — the test reports, not hides
        FAILURES.append(label)
        print(f"FAIL  {label}: {exc}")
    else:
        print(f"PASS  {label}")


SIGHEX = "cd" * 132  # 264 hex — receipt shape, synthetic for schema tests

GOOD = dict(
    id="test-widget", name="Test Widget", seat="lum", kind="widget",
    version="1.0.0",
    entry_points={"javascript": "git:Colossus/widgets/test-widget.html"},
    capabilities=["widget:overlay"],
    sot={"ref": "sot:hexRegistry/test", "sigHex": SIGHEX},
)


def t_build_roundtrip():
    m = ps.build_plugin_manifest(**GOOD)
    assert ps.decode_plugin(ps.encode_plugin(m)) == m


def _rejected(**overrides):
    fields = dict(GOOD)
    fields.update(overrides)
    try:
        ps.build_plugin_manifest(**fields)
    except ps.PluginError:
        return
    raise AssertionError(f"accepted bad manifest: {overrides}")


def t_unknown_field():
    m = ps.build_plugin_manifest(**GOOD)
    m["surprise"] = "field"
    m["sha256"] = ps._digest({k: v for k, v in m.items() if k != "sha256"})
    try:
        ps.validate_plugin_manifest(m)
    except ps.PluginError:
        return
    raise AssertionError("unknown field was accepted")


def t_bad_kind():
    _rejected(kind="daemon")


def t_bad_semver():
    _rejected(version="1.0")


def t_empty_entry_points():
    _rejected(entry_points={})


def t_bad_entry_key():
    _rejected(entry_points={"rust": "git:Colossus/x.rs"})


def t_bad_sighex():
    _rejected(sot={"ref": "sot:hexRegistry/test", "sigHex": "zz" * 40})


def t_tampered_digest():
    m = ps.build_plugin_manifest(**GOOD)
    m["name"] = "Renamed In Transit"
    try:
        ps.decode_plugin(ps.encode_plugin(m))
    except ps.PluginError:
        return
    raise AssertionError("tampered plugin manifest decoded without error")


# ------------------------------------------------------------- swap tests

def _registry_and_sot():
    registry = ps.load_registry(REGISTRY)
    sot_index = ps.sot_sighex_index(SOT_DB) if SOT_DB.exists() else None
    return registry, sot_index


def _real_plugin(plugin_id):
    path = HERE / "plugins" / f"{plugin_id}.plugin.json"
    return json.loads(path.read_text(encoding="utf-8"))


def t_swap_accept():
    registry, sot_index = _registry_and_sot()
    plugin = _real_plugin("dice-3d")
    package = ps.build_swap_package("lum", plugin, ts="2026-12-31T03:45:00Z")
    with tempfile.NamedTemporaryFile("r", suffix=".jsonl") as audit:
        accepted = ps.accept_swap(package, "local-ai", registry,
                                  sot_index=sot_index, audit_path=audit.name)
        assert accepted == plugin
        lines = [json.loads(x) for x in Path(audit.name).read_text().splitlines()]
    assert lines[-1]["verdict"] == "ACCEPT" and lines[-1]["plugin_id"] == "dice-3d"


def _swap_rejected(mutate, label):
    registry, sot_index = _registry_and_sot()
    plugin = _real_plugin("dice-3d")
    package = ps.build_swap_package("lum", plugin, ts="2026-12-31T03:45:00Z")
    mutate(package, plugin)
    with tempfile.NamedTemporaryFile("r", suffix=".jsonl") as audit:
        try:
            ps.accept_swap(package, "local-ai", registry,
                           sot_index=sot_index, audit_path=audit.name)
        except ps.PluginError:
            lines = [json.loads(x) for x in Path(audit.name).read_text().splitlines()]
            assert lines[-1]["verdict"] == "REJECT", label
            return
    raise AssertionError(f"{label}: bad swap was accepted")


def t_swap_tampered_plugin():
    def mutate(package, plugin):
        other = _real_plugin("task-list")
        package["plugin"] = ps.encode_plugin(other)  # envelope vouches for dice
    _swap_rejected(mutate, "tampered plugin")


def t_swap_sighex_not_in_sot():
    def mutate(package, plugin):
        forged = dict(plugin)
        forged["sot"] = {"ref": plugin["sot"]["ref"], "sigHex": "ef" * 132}
        body = {k: v for k, v in forged.items() if k != "sha256"}
        forged["sha256"] = ps._digest(body)
        package["plugin"] = ps.encode_plugin(forged)
        env = mp.decode(package["envelope"])
        env["payload_refs"][0]["sha256"] = forged["sha256"]
        body = {k: v for k, v in env.items() if k != "sha256"}
        env["sha256"] = mp._digest(body)
        package["envelope"] = mp.encode(env)
    _swap_rejected(mutate, "sigHex absent from SoT")


def t_swap_registry_mismatch():
    registry, sot_index = _registry_and_sot()
    plugin = _real_plugin("dice-3d")
    package = ps.build_swap_package("lum", plugin, ts="2026-12-31T03:45:00Z")
    registry = dict(registry)
    registry["dice-3d"] = dict(registry["dice-3d"], sigHex="ef" * 132)
    try:
        ps.accept_swap(package, "local-ai", registry, sot_index=sot_index)
    except ps.PluginError:
        return
    raise AssertionError("registry sigHex mismatch was accepted")


def t_swap_downgrade():
    registry, sot_index = _registry_and_sot()
    plugin = _real_plugin("dice-3d")
    package = ps.build_swap_package("lum", plugin, ts="2026-12-31T03:45:00Z")
    registry = dict(registry)
    registry["dice-3d"] = dict(registry["dice-3d"], version="9.9.9")
    try:
        ps.accept_swap(package, "local-ai", registry, sot_index=sot_index)
    except ps.PluginError:
        return
    raise AssertionError("downgrade swap was accepted")


def t_swap_self():
    registry, sot_index = _registry_and_sot()
    plugin = _real_plugin("dice-3d")
    package = ps.build_swap_package("lum", plugin, ts="2026-12-31T03:45:00Z")
    try:
        ps.accept_swap(package, "lum", registry, sot_index=sot_index)
    except ps.PluginError:
        return
    raise AssertionError("self-swap was accepted")


check("plugin manifest build/encode/decode round-trip", t_build_roundtrip)
check("fail-closed — unknown field rejected", t_unknown_field)
check("fail-closed — bad kind rejected", t_bad_kind)
check("fail-closed — bad semver rejected", t_bad_semver)
check("fail-closed — empty entry_points rejected", t_empty_entry_points)
check("fail-closed — unknown entry-point key rejected", t_bad_entry_key)
check("fail-closed — malformed sigHex rejected", t_bad_sighex)
check("fail-closed — tampered digest rejected", t_tampered_digest)
check("swap ACCEPT — real plugin, real registry, real SoT index", t_swap_accept)
check("swap REJECT — plugin swapped under a vouching envelope", t_swap_tampered_plugin)
check("swap REJECT — sigHex absent from the SoT", t_swap_sighex_not_in_sot)
check("swap REJECT — sigHex mismatch against registry", t_swap_registry_mismatch)
check("swap REJECT — downgrade against registry version", t_swap_downgrade)
check("swap REJECT — self-swap", t_swap_self)

print()
if FAILURES:
    print(f"PLUGIN SYSTEM SELF-TEST: FAIL ({len(FAILURES)} failing)")
    sys.exit(1)
print("PLUGIN SYSTEM SELF-TEST: PASS (14/14)")
