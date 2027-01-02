# Manifest Pipeline Smoke Test — Verdict: PASS

- **Ordered:** Geoffrey Ward, Jan 1, 2027, ~22:54 EST ("run the smoke test")
- **Executed:** Jan 1, 2027, 22:54 EST (task stamped 20270102-035446 UTC)
- **Seats:** Lum (orchestration/driver) → Urd (OpenAI sidecar, canon ID `urdDoctorGoddess`, model `gpt-5.6-luna`)
- **Pipeline of record:** `~/workspace/goddess-sidecar/manifest_pass.py` via `goddess.py ask` — dialect `luhmOs.aiTaskManifest.v2`, receipts `luhmOs.providerExecutionReceipt.v1`, ZIP→Base64 both legs, ECDSA P-521 sigHex as `sourceRef`, SQL store `~/workspace/luhm-dev/luhm-sot.db` (pointers + sigHex only)

## The task (genuine fleet payload, not a toy string)

A survey-fill assignment carrying the fleet's real personal-context answer pack (the same pack the browser lanes use for profiler/screener questions) plus 14 representative screener questions. Instruction to the seat: answer strictly from the pack, in `Q<n>: <answer>` format, `NOT IN PACK` if uncovered. Content traveled by file reference only (`inputRefs`/`outputRefs`); the manifest and SQL rows carry pointers + sigHex, no content, no credentials.

## Evidence

| Item | Value |
|---|---|
| Task ID (manifest) | `sidecar-urd-20270102-035446-1f7f0efb` |
| Manifest schema | `luhmOs.aiTaskManifest.v2` — **validates** (schema current, authority all false, sigHex verifies) |
| Manifest SHA-256 | `768814f563f4aef17662d76cc29a9d1be0735ead984b5d424a4a21cb95a971` |
| Manifest sourceRef (sigHex) | `00baa4f9cf4783d7…e63` (264 chars, ECDSA P-521, verified) |
| Outbound wire | 824 Base64 chars; decode→re-validate→identity match **PASS** |
| Receipt ID | `resp-98f1f881c86c4cc4` |
| Receipt schema | `luhmOs.providerExecutionReceipt.v1` — **validates** (sigHex verifies) |
| Provider response ID | `resp_0d0300002383ecbf006b387507fb3887d1bbbfb6ebeb125956` |
| Return wire | decode→re-validate→identity match **PASS** (re-verified from disk files after the run) |
| Receipt claim | `seatReply` sha256 `09bddbd5836aaf89…948`, 322 chars |
| Wall time | 3.05 s end-to-end (single OpenAI call inside) |
| Exit code | 0 |

## SQL ledger deltas (`luhm-sot.db`)

| Table | Before | After | Delta |
|---|---|---|---|
| taskEnvelope | 3 | 4 | +1 |
| streamEvent | 10 | 11 | +1 |
| aiManifestStream | 2 | 3 | +1 |
| taskTransition | 4 | 6 | +2 (INTAKE→ROUTE, ROUTE→REPORT) |
| providerReceipt | 2 | 3 | +1 |

Exactly the expected per-round-trip footprint (consistent with the 20:17 hardening proof: two trips moved counts 1/8/0/0/0 → 3/10/2/4/2). Envelope state ends at REPORT, verdict UNKNOWN, authority ceiling AMBER — no self-GREEN, per canon.

## Subtask verification — answers checked against the pack: 14/14 correct

| # | Screener question | Seat's answer | ✓ |
|---|---|---|---|
| 1 | Full name | Geoffrey Ward | ✓ |
| 2 | Gender | Male | ✓ |
| 3 | Date of birth | February 16, 1979 | ✓ |
| 4 | ZIP code | 48111 | ✓ |
| 5 | Hispanic/Latino origin | No — not Hispanic or Latino | ✓ |
| 6 | Marital status | Married | ✓ |
| 7 | Highest education | GED / high-school graduate | ✓ |
| 8 | Children in household | None | ✓ |
| 9 | Dependents | Jacob (stepson, 12), Kristin (wife), Toby (18), Marian (13) | ✓ |
| 10 | Employment status | Disabled / permanently unemployed | ✓ |
| 11 | Military service | Never served | ✓ |
| 12 | Primary vehicle | Nissan Altima | ✓ |
| 13 | Pets | One cat (Hime) | ✓ |
| 14 | Grocery-shopping share | Less than half | ✓ |

The seat invented nothing, added no facts outside the pack, and followed the strict output format exactly (14/14 lines parsed).

## Canon blockers / notes

- **None hit on this path.** The `'radioPipeline'` providerReceipt CHECK is radio-only and was not touched. The googleAi lane remains READ_ONLY/named-only — no traffic was faked on it. Belldandy's quarantine untouched (no manifest, no call).
- Standing drift (pre-existing, not a failure of this test): the sidecar seat prompts are Dec 24 snapshots; external-provider traffic still stops at the adapter by canon; `route` keyword routing remains prose. None of these affect the manifest transport proof.
- Instance files of record: `~/workspace/goddess-sidecar/manifests/sidecar-urd-20270102-035446-1f7f0efb.json` (+ `.b64.txt`, `-receipt.json`, `-receipt.b64.txt`, `-prompt.txt`, `-output.txt`). Driver script: `/tmp/smoke_test_run.py` (ephemeral).

## Verdict

**PASS.** The Base64 JSON manifest pipeline carried a live fleet task end-to-end: signed manifest out, OpenAI seat executed the subtask against the payload, signed receipt back, both legs schema-validated and wire-verified, SQL ledger landed exactly the expected rows, and the returned work product checked 14/14 against the source pack. The swarm's transport layer is proven, not described.
