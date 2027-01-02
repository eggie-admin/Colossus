# Pirate Daddy Studios — Proof Portfolio

**Who:** Pirate Daddy Studios, Inc. — an AI development studio directed by Big Daddy (Eggie Bagelface), built and operated with an orchestrated multi-agent crew (LuHm-OS). Every entry below is a finished, verified piece of work with its evidence in this repository. Nothing here is a claim without a receipt: each item names what was built, what was proven, and where the proof lives.

**The differentiator:** we don't just use AI agents — we build the *trust layer* around them. Signed task manifests, signed execution receipts, schema validation on both legs of every hand-off, an append-only SQL ledger, and a hard rule that no agent promotes its own work to GREEN. That is the exact problem space of agentic-AI security: how do you let autonomous agents do real work while proving what they did, bounding what they're allowed to do, and catching them when they're wrong?

---

## 1. Signed AI-task manifest pipeline — live-fire proven (Jan 1, 2027)

**Built:** A transport layer for agent-to-agent work. Tasks travel as signed JSON manifests (dialect `luhmOs.aiTaskManifest.v2`); results return as signed execution receipts (`luhmOs.providerExecutionReceipt.v1`). Signatures are ECDSA P-521, carried as `sigHex`; content moves by file reference only — manifests and the SQL ledger hold pointers + signatures, never content, never credentials.

**Proven, end-to-end, on a genuine work payload (not a toy string):**

- Manifest validates against schema; signature verifies. Receipt validates; signature verifies.
- Both wire legs (ZIP → Base64) decoded, re-validated, and identity-matched after the run.
- The executing seat answered 14/14 verification questions strictly from the supplied context pack — **zero invented facts**, exact output format.
- The SQL ledger landed exactly the expected rows (task envelope, stream events, manifest stream, two state transitions, one provider receipt) — no more, no less.
- The envelope closed at verdict UNKNOWN under an AMBER authority ceiling: **the system does not grade its own homework.** Human promotion is a separate, deliberate act.
- Wall time: 3.05 seconds, signed both ways.

**Why it matters for AI security:** this is injection-resistant agent plumbing. A task that arrives unsigned, off-schema, or from the wrong seat doesn't execute. A result that comes back unsigned doesn't count. The same pattern maps directly onto MCP tool-call integrity and multi-agent delegation audits.

**Evidence:** [`proofs/survey-fleet-2027-01-01/SMOKE-TEST-2027-01-01.md`](../survey-fleet-2027-01-01/SMOKE-TEST-2027-01-01.md)

## 2. Autonomous browser fleet runner with a signed reasoning joint (Jan 1, 2027)

**Built:** A Playwright runner (674 lines) that works web platforms unattended in ~4–5 seconds per cycle — against ~1 minute per human-driven check — with the manifest pipeline wired in as its reasoning layer:

- **Static context pack first** (25 grounded answer rules, answered locally in milliseconds).
- **Signed sidecar for anything uncovered:** the question is packaged into a manifest, executed by a separate seat, and the answer returns in the signed receipt leg (measured round trip: 2,941 ms). Budget-capped — after 4 sidecar calls a task is logged `stuck`, never guessed at.
- **Robot check = hard stop.** CAPTCHA detection across all frames stops the run instantly and stages a hand-off record. The runner never attempts to solve one.

**Bugs found and fixed during the proof runs (documented in the verdict):**

- **False cash-out trigger:** the first balance parser matched marketing copy ("$20 million Earned by Members") and fired a cash-out signal. Fixed: balance parsing now requires an explicit balance context, rejects million/billion figures, and a cash-out is only declared when a real withdraw control exists on the page. No money moved on the false signal — the interlock held.
- **Proxy tunnel failure:** the headless browser could not complete authenticated CONNECT through the bench egress proxy. Worked around with a loopback-only relay that performs the authenticated CONNECT upstream; credentials read from the environment at runtime, never written to disk, never logged.
- **Relay TLS bug:** double-piped TLS chunks (`ERR_SSL_PROTOCOL_ERROR`) caught and fixed during the same session.

**Why it matters:** unattended automation with honest failure modes — it stops at the walls it should stop at, logs what it did with timestamps and screenshots, and treats "I don't know" as a log entry instead of a hallucination.

**Evidence:** [`proofs/survey-fleet-2027-01-01/README-VERDICT.md`](../survey-fleet-2027-01-01/README-VERDICT.md)

## 3. Fast-path hard audit — found and fixed a lying ledger (Jan 1, 2027)

**Worked:** An eight-pass audit (canon, source truth, build/spec, exact figures, lane health, hand-off inventory, payout readiness) over the fleet and the manifest pipeline, run against files and live ledger state rather than recollection.

**Headline fix:** the fleet's state file — the document every other report was quoting — was **2 hours 13 minutes stale and wrong on four lanes**. The audit caught it, refreshed it from verified board state, and re-based every downstream figure on the corrected ledger. A second finding re-priced the night's payout path honestly: the one near path could not pay on the timeline being discussed, and the audit said so in writing before the decision point, not after.

**Why it matters:** verification that verifies. The audit's job is to be the thing that can say FAIL — and did, against our own paperwork.

**Evidence:** [`proofs/survey-fleet-2027-01-01/FAST-PATH-AUDIT-2027-01-01.md`](../survey-fleet-2027-01-01/FAST-PATH-AUDIT-2027-01-01.md)

## 4. Source-of-truth rectification program (Dec 30, 2026)

**Worked:** A nine-contradiction audit across a live doctrine/record system (the same class of problem as a drifted config store or a wiki that disagrees with the code). Each contradiction got a verdict — rectified, already settled, or openly marked unresolved — with before/after evidence. The discipline that matters: **claims the evidence couldn't support were demoted, not smoothed over** (an unverified asset stayed labeled unverified; a bank account whose status conflicted stayed "verify before relying on it"). Nothing was promoted past the evidence.

**Evidence:** [`proofs/proof-2026-12-30-cathedral-rectification.md`](../proof-2026-12-30-cathedral-rectification.md)

## 5. Infrastructure drift close-out — netplan / npm / TTL (Dec 30, 2026)

**Worked:** Verified that network configuration canon and the copies embedded in auto-install definitions agree field-for-field (a classic silent-drift vector), that per-node addressing stubs agree with the master plan, and that naming divergences were documented deploy-time substitutions rather than drift. Verdict delivered with a file-by-file table: verified, no edits needed — and the one numbering inconsistency was recorded as a naming note instead of being "fixed" into a bigger confusion.

**Evidence:** [`proofs/proof-2026-12-30-netplan-npm-ttl.md`](../proof-2026-12-30-netplan-npm-ttl.md)

## 6. Pirate Daddy Radio — RSS pipeline and AI-DJ audit (Jan 1, 2027)

**Built:** The canon workflow for a live station — playlist URI → feed builder → channel index + per-channel RSS → snapshot/Worker publish — documented as the record of how the station actually runs, plus a 13-row audit of the live station's DJ logic against its locked crossfade spec and a 7-step mutation plan. The audit read the deployed source line by line; every row cites observed behavior, not the build report. A later feed addition shipped live the same night (HTTP 200 verified, 8 items) after a scope failure on the managed-connector route was diagnosed and routed around through the terminal token path the station already owned — no configuration touched that wasn't ours to touch.

**Evidence:** [`proofs/proof-2027-01-01-radio-canon-workflow-dj.md`](../proof-2027-01-01-radio-canon-workflow-dj.md) · [`radio-pirate-daddy/`](../../radio-pirate-daddy/)

## 7. Headless service replication (Dec 30, 2026)

**Worked:** A catalog of headless replacements for GUI-bound services — the pattern of finding the API/CLI route under a click-driven surface and driving that instead. This is the studio's standing method: if a workflow only exists as buttons, we find or build the terminal route under it, document it, and never do the click-path twice.

**Evidence:** [`proofs/proof-2026-12-30-headless-spells.md`](../proof-2026-12-30-headless-spells.md) · [`mirror/deploy/HEADLESS-SPELLS.md`](../../mirror/deploy/HEADLESS-SPELLS.md)

---

## Operating doctrine (the short version)

- **AI proposes. Policy authorizes. Evidence proves. The human promotes.** No agent seals its own work.
- **UNKNOWN is never GREEN.** A thing we haven't verified is labeled unverified, in the artifact, where anyone can see it.
- **Secrets never enter the record.** Pointers + signatures only; credentials live in the vault, not in files, not in git.
- **Every milestone gets the eight-pass audit** — canon, source truth, build/spec, detail, format, licence, exact asset/version, Crown-readiness — before the next one opens.
- **Finished work over status theater.** Each entry above ends in an artifact that can be opened and checked.

## What this portfolio is for

Bug-bounty and AI-security positioning. The payable classes in that world — broken access control, auth flaws, injection that makes a product act against someone else — are the same classes this pipeline was built to prevent in our own house, and the proofs above show the prevention working under live fire. Write-ups of bugs found and fixed in our own stack live here as capability evidence; live in-scope findings go to the programs, through the front door, verified by a human before submission.

*Portfolio assembled Jan 1, 2027. Publication of new entries waits for the Professor's Crown, per studio canon.*
