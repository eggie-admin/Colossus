#!/usr/bin/env python3
"""Dispatcher for the self-host generation lane (ComfyUI backend).

Pattern (deep-research report, Dec 30 2026, section 4):
    upload source asset -> POST /prompt -> poll GET /history -> GET /view
    -> write outputs to a PRIVATE output directory.

Staged Dec 30, 2026. This script has never been run against a live
ComfyUI. It is stdlib-only on purpose (no pip dependencies on the node).

Safety rails:
  * ComfyUI has no auth. This dispatcher defaults to 127.0.0.1:8188 and
    REFUSES any other host unless --allow-remote is passed explicitly
    (intended only for an SSH-tunnelled port that still presents as a
    non-local address -- think before you use it).
  * The negative prompt defaults to ../prompts/negative-ceiling.txt and
    is the ceiling enforcement (AGENTS.md 2026-12-30): bare-breast pin-up
    is the ceiling, nothing past it. Do not weaken it here.
  * Outputs go only to the --out-dir given (point it at the private
    bucket mount / private shelf). Nothing is published by this script.
  * --dry-run prints the exact /prompt payload and makes NO calls.
"""

import argparse
import json
import sys
import time
import urllib.parse
import urllib.request
import uuid
from pathlib import Path

HERE = Path(__file__).resolve().parent
COMFY_ROOT = HERE.parent
DEFAULT_WORKFLOW = COMFY_ROOT / "workflows" / "avatar-img2img.api.json"
DEFAULT_POSITIVE = COMFY_ROOT / "prompts" / "positive-avatar-pinup.template.txt"
DEFAULT_NEGATIVE = COMFY_ROOT / "prompts" / "negative-ceiling.txt"


def http_json(url, payload=None, timeout=30):
    data = None
    headers = {}
    if payload is not None:
        data = json.dumps(payload).encode("utf-8")
        headers["Content-Type"] = "application/json"
    req = urllib.request.Request(url, data=data, headers=headers)
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.loads(resp.read().decode("utf-8"))


def upload_image(base, image_path):
    """POST /upload/image with a minimal multipart body (stdlib only)."""
    boundary = "----luhm-dispatch-" + uuid.uuid4().hex
    body = b""
    body += f"--{boundary}\r\n".encode()
    body += b'Content-Disposition: form-data; name="image"; filename="'
    body += image_path.name.encode() + b'"\r\n'
    body += b"Content-Type: application/octet-stream\r\n\r\n"
    body += image_path.read_bytes() + b"\r\n"
    body += f"--{boundary}--\r\n".encode()
    req = urllib.request.Request(
        base + "/upload/image",
        data=body,
        headers={"Content-Type": f"multipart/form-data; boundary={boundary}"},
    )
    with urllib.request.urlopen(req, timeout=60) as resp:
        return json.loads(resp.read().decode("utf-8"))["name"]


def substitute(node, mapping):
    """Recursively replace string slots and numeric sampler fields."""
    if isinstance(node, dict):
        return {k: substitute(v, mapping) for k, v in node.items()}
    if isinstance(node, list):
        return [substitute(v, mapping) for v in node]
    if isinstance(node, str) and node in mapping:
        return mapping[node]
    return node


def set_sampler(workflow, seed, steps, denoise, cfg):
    for node in workflow.values():
        if isinstance(node, dict) and node.get("class_type") == "KSampler":
            node["inputs"].update(
                {"seed": seed, "steps": steps, "denoise": denoise, "cfg": cfg}
            )
    return workflow


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--image", required=True, help="source asset for img2img (private shelf path)")
    ap.add_argument("--checkpoint", required=True, help="checkpoint filename on the node (see models/manifest.yaml)")
    ap.add_argument("--host", default="127.0.0.1")
    ap.add_argument("--port", type=int, default=8188)
    ap.add_argument("--allow-remote", action="store_true", help="permit a non-localhost host (tunnel only)")
    ap.add_argument("--workflow", default=str(DEFAULT_WORKFLOW))
    ap.add_argument("--positive-file", default=str(DEFAULT_POSITIVE))
    ap.add_argument("--negative-file", default=str(DEFAULT_NEGATIVE))
    ap.add_argument("--character-tags", default="", help="fills {{CHARACTER_TAGS}} in the positive template")
    ap.add_argument("--scene-tags", default="", help="fills {{SCENE_TAGS}} in the positive template")
    ap.add_argument("--seed", type=int, default=20261230)
    ap.add_argument("--steps", type=int, default=30)
    ap.add_argument("--denoise", type=float, default=0.55)
    ap.add_argument("--cfg", type=float, default=6.0)
    ap.add_argument("--out-dir", required=True, help="PRIVATE output directory")
    ap.add_argument("--dry-run", action="store_true", help="print payload, make no calls")
    args = ap.parse_args()

    if args.host not in ("127.0.0.1", "localhost") and not args.allow_remote:
        print("REFUSED: ComfyUI has no auth; localhost only unless --allow-remote.", file=sys.stderr)
        return 2

    positive = Path(args.positive_file).read_text(encoding="utf-8").strip()
    positive = positive.replace("{{CHARACTER_TAGS}}", args.character_tags)
    positive = positive.replace("{{SCENE_TAGS}}", args.scene_tags)
    negative = Path(args.negative_file).read_text(encoding="utf-8").strip()

    workflow = json.loads(Path(args.workflow).read_text(encoding="utf-8"))
    workflow.pop("_comment", None)
    # __SOURCE_IMAGE__ is only known after upload; in dry-run show the local name.
    mapping = {
        "__CHECKPOINT__": args.checkpoint,
        "__POSITIVE__": positive,
        "__NEGATIVE__": negative,
        "__SOURCE_IMAGE__": Path(args.image).name,
    }
    workflow = set_sampler(substitute(workflow, mapping), args.seed, args.steps, args.denoise, args.cfg)
    payload = {"prompt": workflow, "client_id": uuid.uuid4().hex}

    if args.dry_run:
        print(json.dumps(payload, indent=2))
        return 0

    base = f"http://{args.host}:{args.port}"
    uploaded_name = upload_image(base, Path(args.image))
    # Re-substitute with the server-side filename and re-post cleanly.
    mapping["__SOURCE_IMAGE__"] = uploaded_name
    workflow = json.loads(Path(args.workflow).read_text(encoding="utf-8"))
    workflow.pop("_comment", None)
    workflow = set_sampler(substitute(workflow, mapping), args.seed, args.steps, args.denoise, args.cfg)
    payload = {"prompt": workflow, "client_id": uuid.uuid4().hex}

    result = http_json(base + "/prompt", payload)
    prompt_id = result["prompt_id"]
    print(f"queued: {prompt_id}")

    while True:
        history = http_json(base + f"/history/{prompt_id}")
        if prompt_id in history:
            entry = history[prompt_id]
            if entry.get("status", {}).get("status_str") == "error":
                print("ComfyUI reported an execution error; see node log.", file=sys.stderr)
                return 1
            break
        time.sleep(2)

    out_dir = Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    for node_out in entry.get("outputs", {}).values():
        for img in node_out.get("images", []):
            q = urllib.parse.urlencode(
                {"filename": img["filename"], "subfolder": img.get("subfolder", ""), "type": img.get("type", "output")}
            )
            with urllib.request.urlopen(base + "/view?" + q, timeout=120) as resp:
                data = resp.read()
            dest = out_dir / img["filename"]
            dest.write_bytes(data)
            print(f"wrote (private): {dest}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
