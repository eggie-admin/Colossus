#!/usr/bin/env python3
"""Clone = canon checker — prove a VM clone IS the doctrine, byte for byte.

A mirror node is a clone of the GitHub workspace (deploy/node-layout.md):
if it isn't in the repo, it isn't on the node. This checker is the proof
instrument for that law. It compares every doctrine file in a clone's
working tree against clone-manifest.json — the SHA-256 set generated
from the canonical repo state — and reports, per file: OK, DIFF, or
MISSING, plus files present in the clone that canon does not name
(EXTRA — a clone may hold runtime state, but no doctrine file may
appear from nowhere).

Doctrine set (what a clone must match exactly):
    mirror/**        the mirror package: stream, deploy, generation, lane law
    widgets/**       the sealed toys — the stream's content root
    luhm-shell/**    the shell source the APK builds from

Self-reference exclusions (named in the manifest header): this checker
and clone-manifest.json cannot hash themselves, and Python bytecode
(__pycache__) is a runtime artifact, not doctrine.

Usage:
    check-clone.py [--root PATH]            verify (default: the repo this
                                            file lives in, two levels up)
    check-clone.py --generate [--root PATH] regenerate clone-manifest.json
                                            from the tree at --root
                                            (maintainer action, canon side
                                            only — a clone never generates)

Exit code: 0 = clone is canon, exactly. 1 = any DIFF/MISSING, or a
manifest problem. EXTRA files are reported but do not fail the check —
runtime state is legal; altered doctrine is not.
"""

import argparse
import hashlib
import json
import os
import subprocess
import sys

DOCTRINE_DIRS = ("mirror", "widgets", "luhm-shell")
EXCLUDED_FILES = {
    "mirror/deploy/clone-manifest.json",
    "mirror/deploy/check-clone.py",
}
MANIFEST_REL = "mirror/deploy/clone-manifest.json"


def iter_doctrine_files(root):
    for top in DOCTRINE_DIRS:
        base = os.path.join(root, top)
        if not os.path.isdir(base):
            continue
        for dirpath, dirnames, filenames in os.walk(base):
            dirnames[:] = [d for d in dirnames if d != "__pycache__"]
            for name in filenames:
                full = os.path.join(dirpath, name)
                rel = os.path.relpath(full, root).replace(os.sep, "/")
                if rel not in EXCLUDED_FILES:
                    yield rel, full


def sha256_of(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def git_head(root):
    try:
        out = subprocess.run(
            ["git", "-C", root, "rev-parse", "HEAD"],
            capture_output=True, text=True, timeout=10,
        )
        return out.stdout.strip() if out.returncode == 0 else None
    except Exception:
        return None


def generate(root):
    files = [
        {"path": rel, "sha256": sha256_of(full), "bytes": os.path.getsize(full)}
        for rel, full in sorted(iter_doctrine_files(root))
    ]
    manifest = {
        "schema": "luhm.clone-manifest/1",
        "generated_from": "eggie-admin/Colossus",
        "git_head_at_generation": git_head(root),
        "doctrine_dirs": list(DOCTRINE_DIRS),
        "excluded_self_reference": sorted(EXCLUDED_FILES),
        "note": (
            "SHA-256 set of the doctrine files a clone must match exactly. "
            "The checker and this manifest exclude themselves (self-reference) "
            "and __pycache__ (runtime artifact). LuHm-OS is cloned alongside "
            "Colossus by clone-workspace.sh but is NOT in this set: it has no "
            "canonical source in this workspace to hash from — its fidelity "
            "is its git commit, verified by clone-workspace.sh's ff-only pull."
        ),
        "files": files,
    }
    out = os.path.join(root, MANIFEST_REL)
    with open(out, "w") as fh:
        json.dump(manifest, fh, indent=2)
        fh.write("\n")
    print(f"clone manifest written: {MANIFEST_REL} ({len(files)} files)")
    return 0


def verify(root):
    manifest_path = os.path.join(root, MANIFEST_REL)
    if not os.path.isfile(manifest_path):
        print(f"FAIL  manifest missing: {MANIFEST_REL}")
        return 1
    with open(manifest_path) as fh:
        manifest = json.load(fh)
    listed = {f["path"]: f for f in manifest["files"]}
    ok = diff = missing = 0
    for rel, entry in sorted(listed.items()):
        full = os.path.join(root, rel)
        if not os.path.isfile(full):
            print(f"MISSING  {rel}")
            missing += 1
        elif sha256_of(full) != entry["sha256"]:
            print(f"DIFF     {rel}")
            diff += 1
        else:
            ok += 1
    extra = [rel for rel, _ in iter_doctrine_files(root) if rel not in listed]
    for rel in sorted(extra):
        print(f"EXTRA    {rel} (present in clone, not named by canon)")
    head = git_head(root)
    print()
    print(f"files checked: {len(listed)}  ok: {ok}  diff: {diff}  missing: {missing}  extra: {len(extra)}")
    if head:
        print(f"git HEAD: {head}")
        gen = manifest.get("git_head_at_generation")
        if gen:
            print(f"git HEAD at manifest generation: {gen}")
    if diff or missing:
        print("CLONE CHECK: FAIL — the clone is not canon")
        return 1
    print("CLONE CHECK: PASS — clone is canon, exactly")
    return 0


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--root", default=os.path.abspath(
        os.path.join(os.path.dirname(__file__), "..", "..")))
    ap.add_argument("--generate", action="store_true",
                    help="regenerate the manifest (canon side only)")
    args = ap.parse_args()
    return generate(args.root) if args.generate else verify(args.root)


if __name__ == "__main__":
    sys.exit(main())
