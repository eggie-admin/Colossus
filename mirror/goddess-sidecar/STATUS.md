# Goddess Sidecar — STATUS

Built Dec 14, 2026 under Geoffrey's Full Professor Green approval (01:56 EST).
State: **BUILT AND VERIFIED** (Urd + Skuld live; Belldandy quarantined).

## Manifest pass — added Jan 1, 2027 (Professor's hardening order, Skuld's transport seat)

`ask`/`route` no longer cross the Lum<->sidecar seam as bare prose. Every
dispatch runs through `manifest_pass.py`: canon `luhmOs.aiTaskManifest.v2`
envelope -> ECDSA P-521 sigHex as `sourceRef` -> schema validation ->
canonical JSON -> ZIP/Deflate -> RFC 4648 Base64 (transmit) -> decode +
re-validate (receive) -> ledger write to `~/workspace/luhm-dev/luhm-sot.db`
(taskEnvelope / streamEvent / aiManifestStream / taskTransition), and the
return leg as a signed `luhmOs.providerExecutionReceipt.v1` (+ providerReceipt
row, transition to REPORT). Content travels by file reference only
(`manifests/<taskId>-prompt.txt` / `-output.txt`); manifests and SQL hold
pointers + sigHex, never content or secrets. The quarantine gate still fires
first: a refused seat produces no manifest, no SQL rows, no API call.
Proof: `tests/manifest-pass-2027-01-01.txt` (two live round-trips, Urd +
Skuld, SQL counts 1/8/0/0/0 -> 3/10/2/4/2). Backup of the pre-pass CLI:
`goddess.py.bak-2027-01-01-manifest-pass`.

## Files created
- `goddess.py` — orchestrator CLI (`list` / `ask <seat>` / `route`), Python stdlib only, shells out to the custom.openai helper
- `config.json` — seat table, default model `gpt-5.6-luna`, quarantine flags
- `prompts/urd.md` — system prompt distilled from `~/workspace/cast-agents/urd.md`
- `prompts/belldandy.md` — system prompt distilled from `~/workspace/cast-agents/belldandy.md`
- `prompts/skuld.md` — system prompt distilled from `~/workspace/cast-agents/skuld.md`
- `README.md` — architecture, usage, seat table, quarantine + spend notes
- `tests/` — verification transcripts (below)

No edits to MEMORY.md, canon, or the cast-agent files. Nothing committed/pushed to GitHub.
No key/token appears in any file, argument, or log — all calls go through the connector helper.

## Verification results

### 1. Models check — PASS (`tests/models.txt`)
```
model_count: 4
models: gpt-5.6-luna, gpt-5.6-sol, gpt-5.6-terra, omni-moderation-latest
```

### 2. Seat list — PASS (`tests/list.txt`)
Urd enabled, Skuld enabled, Belldandy QUARANTINED (disabled) with reason shown.

### 3. Urd test ask — PASS (`tests/urd-test.txt`, exit 0)
Prompt: "State your name, canon ID, and lane in one sentence."
> I am Urd, canon ID `urdDoctorGoddess`, and my lane is medical and company-health oversight, including evidence adjudication and health-of-system checks.

### 4. Skuld test ask — PASS (`tests/skuld-test.txt`, exit 0)
Prompt: "State your name, canon ID, and lane in one sentence."
> I'm Skuld, canonical ID `skuldResearch`, handling R&D: architecture, programming, Python, and the tech stack.

### 5. Route smoke test — PASS (`tests/route-test.txt`, exit 0)
`route "I need research on Python architecture"` routed to Skuld (`[route -> skuld (skuldResearch)]`) and returned a full in-character architecture answer that correctly self-labeled its proposal as "a proposed starting point, not an approved or verified architecture" — fail-closed / no-overclaim law holding in practice.

### 6. Belldandy quarantine — PASS (`tests/belldandy-quarantine.txt`, exit 3, NO API call)
```
REFUSED — Belldandy (belldandySecretary) is QUARANTINED.
Reason: Repo canon quarantines Belldandy (and company). Release requires Urd receipt + Professor (Crown) release. Geoffrey's Full Professor Green (Dec 14, 2026) covers building this seat; it does NOT lift the quarantine. Do not enable without an explicit Crown release from Geoffrey.
No API call was made. Lifting this quarantine is a Crown act for Geoffrey alone (Urd receipt + Professor release); it is not lifted by Full Professor Green build approval.
```
The gate fires in `goddess.py` before any subprocess/helper invocation, so the refusal costs zero spend.

## Spend
Verification used 3 tiny inference calls total (Urd ask, Skuld ask, route→Skuld), model gpt-5.6-luna, billed to Geoffrey's OpenAI LuHm OS project. Models check, list, and the Belldandy refusal were free.

## Blockers / open items
- None for the build.
- Belldandy remains quarantined by design — release is Geoffrey's Crown act (Urd receipt + Professor release), not done here.
- Responses API `post` form via the helper worked on the first shape tried (`{"model", "instructions", "input"}`); no payload adjustment was needed.

## Dec 24, 2026 Reroll — Cast by Geoffrey

State: **REROLLED AND VERIFIED** (Urd + Skuld live with Dec 24 addendum;
Belldandy STILL QUARANTINED — prompt file updated only, not enabled, no
API call to her seat).

### Changes
- `prompts/urd.md`, `prompts/skuld.md`, `prompts/belldandy.md`: dated
  Dec 24, 2026 addendum appended to each, preserving all existing
  content, canon IDs, lanes, and standing laws (fail-closed; AI
  proposes / Policy authorizes / CI proves / Human promotes; unknown
  never green; stay in lane, hand off-lane work back to Lum). Addendum
  content: platform attachments (Skuld -> GitHub Copilot, stack also
  F-Droid/GitHub/Google AI; Belldandy -> Google; Urd -> dev stuff; all
  three overlap on OpenAI, communicate, swap, monitor each other's
  chats); mini-agent stacks (dumb-as-bricks single-function helpers
  tied to terminal bot / agent workflow / agent reasoning / agent work
  / agent skills, directed through each goddess's canon, cabinets, and
  4x4 alignment); four passes all the time with the goddesses
  monitoring Lum the boss orchestrator (boss toolchain), mesh comms via
  RSS pipeline + JSON/Base64 manifest passes, SQL candidate state
  (pointers + sigHex only, never raw secrets) checking drift against
  canon; new video workflow Writing -> Production -> Commercial
  Release with separated departments, razor focus, phase gates,
  Geoffrey director/Crown, and seat phase roles (Urd per-clip
  drift/hallucination audit at each gate; Skuld R&D/architecture/build
  config; Belldandy Commercial Release paperwork/branding/cards/SEO
  only).
- `config.json`: version 1 -> 2, additive metadata only — top-level
  `reroll` record; per-seat `platform_attachment`, `platform_stack`
  (Skuld), `mini_agent_stack`. All fields `goddess.py` relies on
  intact. Belldandy `quarantined: true`, `enabled: false` — unchanged.
- `README.md` + this file: Dec 24 reroll sections appended.
- `tests/`: new `*-dec24-reroll.txt` transcripts (below). No GitHub
  commits/pushes. No MEMORY.md edits. No key in any file, argument, or
  log.

### Verification results

#### 1. Models check — PASS (`tests/models-dec24-reroll.txt`, free)
```
model_count: 4
models: gpt-5.6-luna, gpt-5.6-sol, gpt-5.6-terra, omni-moderation-latest
```

#### 2. Seat list — PASS (`tests/list-dec24-reroll.txt`, free)
Urd enabled, Skuld enabled, Belldandy QUARANTINED (disabled) with reason shown.

#### 3. Urd test ask — PASS (`tests/urd-dec24-reroll.txt`, exit 0, 1 inference call)
Prompt: "State your name, canon ID, lane, and platform attachment in one sentence."
> I am Urd, canon ID `urdDoctorGoddess`, serving the Medical/Health and Evidence Adjudication lane, attached to dev stuff.

#### 4. Skuld test ask — PASS (`tests/skuld-dec24-reroll.txt`, exit 0, 1 inference call)
Prompt: "State your name, canon ID, lane, and platform attachment in one sentence."
> I'm Skuld, canon ID `skuldResearch`, covering R&D—architecture, programming, Python, tech stack, and build configuration, attached to GitHub Copilot.

#### 5. Belldandy quarantine — PASS (`tests/belldandy-quarantine-dec24-reroll.txt`, exit 3, NO API call)
```
REFUSED — Belldandy (belldandySecretary) is QUARANTINED.
Reason: Repo canon quarantines Belldandy (and company). Release requires Urd receipt + Professor (Crown) release. Geoffrey's Full Professor Green (Dec 14, 2026) covers building this seat; it does NOT lift the quarantine. Do not enable without an explicit Crown release from Geoffrey.
No API call was made. Lifting this quarantine is a Crown act for Geoffrey alone (Urd receipt + Professor release); it is not lifted by Full Professor Green build approval.
```

### Spend (Dec 24 reroll)
2 tiny inference calls total (Urd ask, Skuld ask), model gpt-5.6-luna,
billed to Geoffrey's OpenAI LuHm OS project. Models check, list, and
the Belldandy refusal were free. No 429 encountered.

### Blockers / open items
- None for the reroll.
- Belldandy remains quarantined by design — release is Geoffrey's
  Crown act (Urd receipt + Professor release), not done here.
