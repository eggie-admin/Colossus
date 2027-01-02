#!/usr/bin/env python3
"""Goddess Sidecar orchestrator CLI.

Lum (Muse, orchestrator) routes to the three goddesses running on the
OpenAI API sidecar, fed from canon seat prompts in ./prompts/.

All API calls go through the existing custom.openai helper, which handles
the credential surrogate. No key/token ever appears in this file, in
arguments as a credential, in logs, or in output.

Usage:
  goddess.py list
  goddess.py ask <urd|belldandy|skuld> "<prompt>" [--model MODEL]
  goddess.py route "<prompt>" [--model MODEL]

Belldandy ships QUARANTINED (config.json). `ask belldandy` refuses before
any API call until Geoffrey explicitly lifts the quarantine (a Crown act).
"""
import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
CONFIG_PATH = HERE / "config.json"
HELPER = Path.home() / "workspace/custom-connectors/custom.openai/bin/openai_api.py"

# Manifest pass (hardened 2027-01-01, Skuld's transport seat, Professor's
# order): every ask crosses the Lum<->sidecar seam as a canon
# luhmOs.aiTaskManifest.v2 envelope — canonical JSON -> ZIP/Deflate ->
# RFC 4648 Base64 on transmit AND receive, validated to schema both ways,
# signed (ECDSA P-521 sigHex as sourceRef), and ledgered to the candidate
# SQL state (taskEnvelope/streamEvent/aiManifestStream/taskTransition/
# providerReceipt; pointers + sigHex only, never content or secrets).
# The quarantine gate still fires FIRST: a refused seat produces no
# manifest, no SQL rows, and no API call.
sys.path.insert(0, str(HERE))
import manifest_pass as mp

# Simple keyword routing for `route`. First matching lane wins;
# order matters: skuld and belldandy are checked before urd's broad
# health terms only where keywords are unambiguous. Default = urd (senior).
ROUTES = [
    ("skuld", ["research", "architecture", "code", "coding", "program", "python",
               "config", "yaml", "build", "system design", "stack", "api",
               "debug", "software", "tech", "engineering", "documentation"]),
    ("belldandy", ["schedule", "scheduling", "calendar", "admin", "paperwork",
                   "legal", "license", "licensing", "branding", "ledger",
                   "money", "invoice", "correspondence", "filing", "irs", "tax"]),
    ("urd", ["medical", "health", "doctor", "diagnos", "evidence", "adjudicat",
             "audit", "wellbeing", "sick", "symptom", "medication", "clinical",
             "past", "record"]),
]
DEFAULT_SEAT = "urd"


def load_config():
    return json.loads(CONFIG_PATH.read_text(encoding="utf-8"))


def seat_or_die(config, seat_name):
    seat_name = seat_name.lower()
    seats = config["seats"]
    if seat_name not in seats:
        print(f"error: unknown seat '{seat_name}'. Known seats: {', '.join(seats)}",
              file=sys.stderr)
        raise SystemExit(2)
    return seat_name, seats[seat_name]


def check_gate(seat_name, seat):
    """Return a refusal message if the seat may not be called, else None."""
    if seat.get("quarantined"):
        return (
            f"REFUSED — {seat['name']} ({seat['canon_id']}) is QUARANTINED.\n"
            f"Reason: {seat.get('quarantine_reason', 'quarantine flag set in config.json')}\n"
            "No API call was made. Lifting this quarantine is a Crown act for "
            "Geoffrey alone (Urd receipt + Professor release); it is not "
            "lifted by Full Professor Green build approval."
        )
    if not seat.get("enabled", False):
        return f"REFUSED — {seat['name']} ({seat['canon_id']}) is disabled in config.json. No API call was made."
    return None


def extract_text(resp):
    if isinstance(resp.get("output_text"), str) and resp["output_text"]:
        return resp["output_text"]
    parts = []
    for item in resp.get("output", []) or []:
        for chunk in item.get("content", []) or []:
            if chunk.get("type") in ("output_text", "text") and chunk.get("text"):
                parts.append(chunk["text"])
    return "\n".join(parts).strip()


def call_openai(config, seat, prompt, model):
    instructions = (HERE / seat["prompt_file"]).read_text(encoding="utf-8")
    payload = {"model": model, "instructions": instructions, "input": prompt}
    cmd = ["python3", str(HELPER), "post", "/v1/responses",
           "--json", json.dumps(payload)]
    proc = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
    if proc.returncode != 0:
        print(f"error: OpenAI helper failed (exit {proc.returncode})", file=sys.stderr)
        if proc.stderr:
            print(proc.stderr.strip(), file=sys.stderr)
        if proc.stdout:
            print(proc.stdout.strip(), file=sys.stderr)
        raise SystemExit(1)
    try:
        resp = json.loads(proc.stdout)
    except json.JSONDecodeError:
        print("error: helper returned non-JSON output:", file=sys.stderr)
        print(proc.stdout, file=sys.stderr)
        raise SystemExit(1)
    text = extract_text(resp)
    if not text:
        print("error: no text in Responses API reply. Raw response:", file=sys.stderr)
        print(json.dumps(resp, indent=2), file=sys.stderr)
        raise SystemExit(1)
    return text, resp.get("id")


def cmd_list(config):
    print("Goddess Sidecar — seats")
    print(f"Default model: {config.get('default_model', 'gpt-5.6-luna')}")
    print(f"Helper: {HELPER}")
    print()
    for key, seat in config["seats"].items():
        if seat.get("quarantined"):
            status = "QUARANTINED (disabled)"
        elif seat.get("enabled"):
            status = "enabled"
        else:
            status = "disabled"
        print(f"- {key:10s} {seat['name']} [{seat['canon_id']}] — {status}")
        print(f"           seat: {seat['seat']}")
        print(f"           lane: {seat['lane']}")
        if seat.get("quarantined"):
            print(f"           quarantine: {seat.get('quarantine_reason', '')}")
    return 0


def cmd_ask(config, seat_name, prompt, model):
    seat_name, seat = seat_or_die(config, seat_name)
    refusal = check_gate(seat_name, seat)
    if refusal:
        print(refusal, file=sys.stderr)
        return 3
    try:
        text = manifest_dispatch(config, seat_name, seat, prompt, model)
    except mp.ManifestError as e:
        print(f"error: manifest pass refused the dispatch: {e}", file=sys.stderr)
        return 1
    except Exception as e:
        print(f"error: manifest pass failed ({type(e).__name__}): {e}", file=sys.stderr)
        return 1
    print(text)
    return 0


def manifest_dispatch(config, seat_name, seat, prompt, model):
    """Run one ask across the seam as a signed manifest round-trip.

    Outbound: task content -> file ref -> luhmOs.aiTaskManifest.v2 ->
    sign (sourceRef = sigHex) -> validate -> Base64 wire -> decode ->
    validate -> ledger (envelope/event/stream/transition).
    The seat is then called with the prompt read back from its inputRef.
    Return: reply -> file ref -> luhmOs.providerExecutionReceipt.v1 ->
    sign -> validate -> Base64 wire -> decode -> validate -> ledger
    (providerReceipt + transition to REPORT). Returns the reply text.
    """
    task_id = mp.new_task_id(seat_name)
    prompt_ref = mp.write_ref_file(task_id, "prompt.txt", prompt)
    manifest = mp.build_task_manifest(
        provider_id="openAi",
        capability_id=seat["canon_id"],
        task_id=task_id,
        scope_id="goddess-sidecar",
        input_refs=[prompt_ref],
    )
    wire = mp.encode_transport(manifest)
    received = mp.decode_transport(wire)
    if received != manifest:
        raise mp.ManifestError("outbound round-trip identity mismatch")
    ledger = mp.Ledger()
    try:
        ledger.open_task(manifest, intent=f"goddess sidecar ask ({seat_name})")
        mp.write_instance_files(task_id, manifest, wire)
        task_prompt = mp.read_ref(received["inputRefs"][0])
        text, provider_response_id = call_openai(config, seat, task_prompt, model)
        output_ref = mp.write_ref_file(task_id, "output.txt", text)
        receipt = mp.build_receipt(
            provider_id="openAi",
            capability_id=seat["canon_id"],
            task_manifest=received,
            output_refs=[output_ref],
            claims=[{"kind": "seatReply",
                     "sha256": mp.sha256_hex(text.encode("utf-8")),
                     "chars": len(text)}],
            model=model,
            provider_response_id=provider_response_id,
        )
        receipt_wire = mp.encode_transport(receipt)
        received_receipt = mp.decode_transport(receipt_wire)
        if received_receipt != receipt:
            raise mp.ManifestError("return round-trip identity mismatch")
        ledger.record_receipt(received_receipt, seat["canon_id"])
        mp.write_instance_files(task_id, manifest, wire,
                                receipt=received_receipt,
                                receipt_wire=receipt_wire)
    finally:
        ledger.close()
    print(f"[manifest-pass] taskId={task_id} manifestSha256="
          f"{mp.sha256_hex(mp.canonical_json(manifest))} wireChars={len(wire)} "
          f"receiptId={receipt['responseId']} ledgered=taskEnvelope+streamEvent"
          f"+aiManifestStream+taskTransition+providerReceipt",
          file=sys.stderr)
    return text


def pick_route(prompt):
    low = f" {prompt.lower()} "
    for seat_name, keywords in ROUTES:
        for kw in keywords:
            if kw in low:
                return seat_name
    return DEFAULT_SEAT


def cmd_route(config, prompt, model):
    seat_name = pick_route(prompt)
    seat = config["seats"][seat_name]
    print(f"[route -> {seat_name} ({seat['canon_id']})]", file=sys.stderr)
    return cmd_ask(config, seat_name, prompt, model)


def parse_model(argv, config):
    model = config.get("default_model", "gpt-5.6-luna")
    rest = []
    i = 0
    while i < len(argv):
        if argv[i] == "--model" and i + 1 < len(argv):
            model = argv[i + 1]
            i += 2
        else:
            rest.append(argv[i])
            i += 1
    return model, rest


def main(argv):
    if not argv:
        print(__doc__)
        return 2
    config = load_config()
    cmd = argv[0]
    if cmd == "list":
        return cmd_list(config)
    if cmd == "ask":
        model, rest = parse_model(argv[1:], config)
        if len(rest) < 2:
            print('usage: goddess.py ask <seat> "<prompt>" [--model MODEL]', file=sys.stderr)
            return 2
        return cmd_ask(config, rest[0], " ".join(rest[1:]), model)
    if cmd == "route":
        model, rest = parse_model(argv[1:], config)
        if not rest:
            print('usage: goddess.py route "<prompt>" [--model MODEL]', file=sys.stderr)
            return 2
        return cmd_route(config, " ".join(rest), model)
    print(f"unknown command: {cmd}", file=sys.stderr)
    print(__doc__, file=sys.stderr)
    return 2


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
