#!/usr/bin/env python3
"""AI Horde proof-of-concept client -- the research report's smallest PoC.

Source of truth: deep-research report (Dec 30, 2026), section 7.
Staged Wed Dec 30, 2026. *** THIS SCRIPT HAS NEVER BEEN RUN. ***
It is written DRY-RUN ONLY by default and stays that way until the
Professor gives the word for a live PoC.

What it would do, in order (report section 7):
  1. Price every job first with dry_run:true (no generation, no kudos).
  2. txt2img: model WAI-NSFW-illustrious-SDXL, unambiguously adult
     fictional goth pin-up at the ceiling, ceiling negative prompt,
     nsfw:true, censor_nsfw:false, 832x1216 (multiple of 64), steps 30,
     fixed seed.
  3. img2img: feed back the GENERATED image from step 2 (never a private
     reference -- public Horde workers can in principle see/save prompts
     and results; see mirror/generation/README.md, the privacy rule),
     denoising_strength 0.55, once at steps 30 and once at steps 64,
     same seed. 64 steps x 0.55 denoise ~= 35 effective steps: this is
     the direct test of the "go to 64 at the start" field note.

Gates before anything live can happen (ALL required):
  * HORDE_API_KEY env var set to a REGISTERED key (not the anonymous
    placeholder 0000000000),
  * --live flag on the command line,
  * POC_CONFIRM_LIVE=YES in the environment.
Without all three, the script prints the exact payloads it WOULD send
(pricing via dry_run included in the printout as payloads only -- in
print mode it makes NO network calls at all) and exits.
"""

import argparse
import base64
import json
import os
import sys
import time
import urllib.request

BASE = "https://aihorde.net/api/v2"
ANON_KEY = "0000000000"
MODEL = "WAI-NSFW-illustrious-SDXL"
WIDTH, HEIGHT = 832, 1216  # SDXL portrait bucket; both multiples of 64 (hard API rule)
SEED = "20261230"  # fixed seed: the steps A/B is meaningless without it
DENOISE = 0.55

# Ceiling (AGENTS.md 2026-12-30): bare-breast pin-up is the ceiling.
POSITIVE = (
    "1990s pin-up fan service, anime illustration, unambiguously adult woman "
    "in her late twenties, fictional original goth character, black hair, "
    "horns headpiece, goth makeup, confident playful expression, topless, "
    "bare breasts, tasteful pin-up pose, noir bar background, classy "
    "Vargas-style composition"
)
# Verbatim twin of comfyui/prompts/negative-ceiling.txt -- keep in sync.
NEGATIVE = (
    "genitalia, pubic hair, penis, vagina, rectum, anus, explicit sexual "
    "act, intercourse, masturbation, underage, child, loli, teen, "
    "young-looking, real person, photorealistic likeness of a real person"
)


def payload(steps, source_image=None):
    params = {
        "sampler_name": "k_dpmpp_2m",
        "cfg_scale": 6.0,
        "denoising_strength": DENOISE if source_image else 1.0,
        "seed": SEED,
        "height": HEIGHT,
        "width": WIDTH,
        "steps": steps,
        "n": 1,
    }
    body = {
        "prompt": POSITIVE + " ### " + NEGATIVE,
        "params": params,
        "nsfw": True,
        "censor_nsfw": False,
        "models": [MODEL],
        "trusted_workers": False,
    }
    if source_image:
        body["source_image"] = source_image
        body["source_processing"] = "img2img"
    return body


def post(path, body, api_key):
    req = urllib.request.Request(
        BASE + path,
        data=json.dumps(body).encode("utf-8"),
        headers={"Content-Type": "application/json", "apikey": api_key},
    )
    with urllib.request.urlopen(req, timeout=60) as resp:
        return json.loads(resp.read().decode("utf-8"))


def get(path, api_key):
    req = urllib.request.Request(BASE + path, headers={"apikey": api_key})
    with urllib.request.urlopen(req, timeout=60) as resp:
        return json.loads(resp.read().decode("utf-8"))


def price(body, api_key):
    """dry_run:true returns the kudos cost WITHOUT generating (report s.1)."""
    priced = dict(body)
    priced["dry_run"] = True
    return post("/generate/async", priced, api_key)


def submit_and_wait(body, api_key, label):
    job = post("/generate/async", body, api_key)
    job_id = job["id"]
    print(f"[{label}] submitted {job_id}; waiting...")
    while True:
        check = get(f"/generate/check/{job_id}", api_key)
        if check.get("done"):
            break
        time.sleep(10)
    status = get(f"/generate/status/{job_id}", api_key)
    gens = status.get("generations", [])
    if not gens:
        raise RuntimeError(f"[{label}] no generations returned: {status}")
    return gens[0]


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--live", action="store_true", help="required, with the env gates, to actually submit")
    args = ap.parse_args()

    api_key = os.environ.get("HORDE_API_KEY", "")
    gates_ok = (
        args.live
        and os.environ.get("POC_CONFIRM_LIVE") == "YES"
        and api_key
        and api_key != ANON_KEY
    )

    jobs = [
        ("txt2img steps=30", payload(steps=30)),
        ("img2img steps=30 denoise=0.55", payload(steps=30, source_image="<GENERATED_IMAGE_FROM_JOB_1>")),
        ("img2img steps=64 denoise=0.55", payload(steps=64, source_image="<GENERATED_IMAGE_FROM_JOB_1>")),
    ]

    if not gates_ok:
        print("DRY-RUN ONLY: live gates not all satisfied; making NO network calls.")
        print("Gates: --live flag, POC_CONFIRM_LIVE=YES, registered HORDE_API_KEY.\n")
        for label, body in jobs:
            priced = dict(body)
            priced["dry_run"] = True
            print(f"--- {label} (would POST /generate/async) ---")
            print(json.dumps(priced, indent=2))
        return 0

    # LIVE PATH -- only reachable with all gates satisfied (Professor's word).
    for label, body in jobs:
        cost = price(body, api_key)
        print(f"[{label}] dry_run cost: {cost}")

    gen1 = submit_and_wait(jobs[0][1], api_key, jobs[0][0])
    img_url = gen1.get("img")
    if not img_url:
        print("txt2img returned no image URL; stopping before img2img.", file=sys.stderr)
        return 1
    with urllib.request.urlopen(img_url, timeout=120) as resp:
        generated_b64 = base64.b64encode(resp.read()).decode("ascii")

    for label, body in jobs[1:]:
        body["source_image"] = generated_b64
        gen = submit_and_wait(body, api_key, label)
        print(f"[{label}] result: {gen.get('img')}")
    print("PoC complete. Record wait times, kudos, and ceiling adherence per report s.7 pass criteria.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
