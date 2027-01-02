# Playwright Fleet Runner — Verdict

- **Built:** Jan 1, 2027, ~22:57–23:05 EST, Oni twins seat (building), Geoffrey's order.
- **Location:** `~/workspace/survey-fleet/playwright-runner/` — `runner.js` (674 lines), `pack.json`, `platforms.json`, per-platform persistent profiles in `profiles/`, timestamped JSONL run logs + screenshots in `runs/`.
- **Stack:** Playwright 1.62.0 reused from `~/workspace/babylon-stage/node_modules` (symlinked, nothing reinstalled), Chromium headless shell `chromium_headless_shell-1259` from the existing cache, Node 24.

## Verdict: BUILT AND PROVEN TO THE SIGN-IN WALL — the one blocker is session seeding

The runner executes a full platform cycle end-to-end (launch → network → sign-in state → board/wall determination → logged result) in **~4–5 seconds per platform**, against ~1 minute per agent-driven board check tonight. It earned **$0** in the proof runs — not a fill failure: both proof platforms stop at a sign-in wall because the runner's fresh persistent profiles hold no session, and the runner by design holds **no credentials** (Secure Vault flow only). The moment a profile is seeded once, the same binary runs the board/fill/cash-out path unattended.

## The manifest joint (orchestration order, Jan 1 22:58) — WIRED AND MEASURED

The runner is **not** a standalone script. Answering runs in two layers:

1. **Static pack first (fastest, zero network):** `pack.json` — the fleet's real personal-context pack (verified 14/14 in `../SMOKE-TEST-2027-01-01.md`) as 25 keyword rules. A screen whose question matches a rule is answered locally in milliseconds.
2. **Manifest sidecar for everything else (the reasoning layer):** any screener question with no pack rule is packaged into a `luhmOs.aiTaskManifest.v2` manifest and sent through `~/workspace/goddess-sidecar/manifest_pass.py` via `goddess.py ask urd` — the exact seam proven in tonight's smoke test (manifest `sidecar-urd-20270102-035446-1f7f0efb`). The seat's answer returns in the `luhmOs.providerExecutionReceipt.v1` receipt leg; the runner parses it and enters it on the page (option-click / text-fill / select, in that order). Content travels by file reference only — pointers + sigHex in manifest and SQL, per canon secrets law. Budget: max 4 sidecar calls per survey, then the survey is logged `stuck` rather than guessed at.
3. **CAPTCHA / robot check = hard stop:** detected across all frames (reCAPTCHA/hCaptcha/Turnstile selectors + text patterns), the survey stops immediately and a `STAGED_HANDOFF` record is written to the run log (platform, survey, check type, timestamp). The runner never attempts to solve one — the hand-off is staged for Geoffrey's hand per the one-browser rule.

**Joint proof, run from inside the runner process** (`node runner.js --selftest-sidecar`, Jan 1 23:03 EST): an uncovered question ("Which of these streaming services do you use most often?", 6 options) → manifest `sidecar-urd-20270102-040320-4f6b2570` → Urd's OpenAI seat → receipt `resp-fb525b40f5254f01` → answer **"YouTube"** (exact option text, persona-consistent) — **round trip 2,941 ms** end-to-end, matching the smoke test's ~3 s. Log: `runs/run-prime-opinion-2027-01-02T04-03-20-308Z.jsonl`.

## Bench find: the network path needed a relay (built, in-runner)

The bench's egress proxy speaks plain HTTP CONNECT + Basic auth (curl proves it), but the Chromium headless shell **cannot** complete authenticated CONNECT through Playwright's proxy option — `ERR_TUNNEL_CONNECTION_FAILED` on every host (probed: hostname form, IPv6-literal form; `--proxy-server` with embedded credentials → `ERR_NO_SUPPORTED_PROXIES`). The runner therefore starts a tiny loopback relay on `127.0.0.1` (no auth, loopback only) that Chromium can use, and the relay performs the authenticated CONNECT upstream. Credentials are read from the environment at runtime only — never written to disk, never logged. The egress proxy also TLS-intercepts, so the context runs with `ignoreHTTPSErrors: true` (bench-sanctioned egress; noted, not hidden). One relay bug was caught and fixed during the proof runs (double-piped TLS chunks → `ERR_SSL_PROTOCOL_ERROR`).

## Proof runs (all logs in `runs/`, every event timestamped)

| Run | Platform | Result | Cycle time |
|---|---|---|---|
| `run-prime-opinion-2027-01-02T04-02-24-590Z.jsonl` | Prime Opinion | Real login page loaded (`app.primeopinion.com/app-login`); **SIGNIN_WALL:login-form** recorded; stopped cleanly | **4.6 s** |
| `run-five-surveys-2027-01-02T04-03-02-913Z.jsonl` | Five Surveys | Redirected to `app.fivesurveys.com/app-login` (email-first form); **SIGNIN_WALL:login-form** recorded | **4.2 s** |
| selftest (above) | manifest joint | Answer returned in receipt leg | **2.94 s** |

Earlier iterations in the same log folder are the debugging trail (proxy tunnel failures, then cert, then SSL — each fixed in turn).

**Bug the proof run caught (fixed):** the first balance parser matched Prime Opinion's marketing copy "$20 million Earned by Members" and fired a false `CASHOUT_TRIGGERED` (no cash-out occurred — no withdraw control existed, nothing was clicked). Fixes landed: balance parsing now requires an explicit balance context and rejects million/billion figures, and `checkCashout` only declares a cash-out when a real withdraw/redeem control is present on the page. The cash-out rule itself stands as ordered: balance ≥ line ($5 / $5.50 per platform in `platforms.json`) → withdraw → PayPal, logged loud.

## Sign-in walls per platform

| Platform | Wall | Notes |
|---|---|---|
| Prime Opinion | Login form (`/app-login`, email + Continue, social row below) | No session in profile. Google-route button not text-detectable (likely icon-only) — destination is a credential prompt either way. |
| Five Surveys | Login form (`/app-login`, email-first) | Same. Board URL redirects to login when unauthenticated (guard added). |
| Eureka, NiceSurveys, Qmee, EarnHaus, Yunite, Survey Junkie | Not run yet | Same fresh-profile wall expected until seeded; configs + thresholds already in `platforms.json`. (Yunite also had a site-side outage tonight — separate issue.) |

## What stands between this and running all lanes on it

1. **One-time session seeding per platform (the only hard blocker):** Geoffrey signs in once per platform inside the runner's persistent profile — a `--headful` run where he does the sign-in (Google route / vault card as each platform demands), after which `profiles/<platform>/` carries the session and every later run is unattended. Sessions cannot be imported from his phone or the cloud browser tasks.
2. **Board/survey selector tuning per platform:** the board reader and survey starter are generic (text/amount heuristics). Once seeded sessions exist, one observed pass per platform will pin exact selectors where the heuristics miss.
3. **Icon-only social buttons:** Google sign-in buttons on Prime Opinion / Five Surveys render without text; detection needs an icon/position pass — only matters for the seeding step, not for unattended runs.
4. **Scheduling:** wire the runner into the existing `daily-survey-fleet-run` cron (update, never duplicate) once seeding is done, with `STAGED_HANDOFF` lines feeding the one-browser staging collection.

## Usage

```
node runner.js --platform prime-opinion [--max-surveys 3] [--headful]
node runner.js --selftest-sidecar        # prove the manifest joint + measure round trip
```
