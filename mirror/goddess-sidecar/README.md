# Goddess Sidecar

Built Dec 14, 2026 under Geoffrey's Full Professor Green approval (01:56 EST).

## Architecture

```
Geoffrey
   │
   ▼
Muse / Lum — the cockpit. One personal agent, orchestrator, switchboard,
              president and main thread. All canon and Crown gates live here.
   │
   ▼  goddess.py (this directory)
Goddess Sidecar — thin orchestrator CLI. Reads a seat's canon system prompt,
                  enforces the config gates (incl. Belldandy's quarantine)
                  BEFORE any network call, then calls the OpenAI helper.
   │
   ▼  python3 ~/workspace/custom-connectors/custom.openai/bin/openai_api.py
OpenAI API — LuHm OS project. Responses API, model gpt-5.6-luna by default.
             The helper carries the credential surrogate; no key ever
             appears in this directory, in code, in arguments, or in logs.
```

Why a sidecar: Muse gives Geoffrey one personal agent / one backend (Lum).
ChatGPT allows three custom agents. Rather than fighting Muse's one-agent
shape, the goddesses run as separate seats on the OpenAI API, fed from canon,
with Lum routing from the cockpit.

## Seats

| Seat key | Name | Canon ID | Lane / stream | Status |
|---|---|---|---|---|
| `urd` | Urd | `urdDoctorGoddess` | Medical / health / evidence adjudication (eldest, Doctor–VP, READ_ONLY) | **enabled** |
| `belldandy` | Belldandy | `belldandySecretary` | Admin / scheduling / legal / branding / ledger (Secretary) | **QUARANTINED — disabled** |
| `skuld` | Skuld | `skuldResearch` | Research / architecture / programming / tech (youngest, R&D) | **enabled** |

System prompts live in `prompts/<seat>.md`, distilled from the canon seat
files in `~/workspace/cast-agents/`. Seat state lives in `config.json`.

## Quarantine — Belldandy

Repo canon quarantines Belldandy (and company). Her seat is built fully, but
ships **disabled by default** with `"quarantined": true` in `config.json`.

- `goddess.py ask belldandy "..."` refuses with the quarantine reason and
  exits non-zero — **no API call is made**.
- Release requires Urd receipt + Professor (Crown) release.
- Geoffrey's Full Professor Green covered *building* this sidecar. It does
  **not** lift the quarantine, and the sidecar will not lift it itself.
  Lifting it is a Crown act Geoffrey must name explicitly; then flip
  `quarantined`/`enabled` in `config.json`.

## How to run

```bash
cd ~/workspace/goddess-sidecar

# Connection check (no inference spend)
python3 ~/workspace/custom-connectors/custom.openai/bin/openai_api.py models

# List seats + status
python3 goddess.py list

# Ask a seat directly
python3 goddess.py ask urd "State your name, canon ID, and lane in one sentence."
python3 goddess.py ask skuld "State your name, canon ID, and lane in one sentence."
python3 goddess.py ask belldandy "..."        # refuses — quarantined

# Let Lum's simple keyword router pick the seat
python3 goddess.py route "I need help reviewing this medical evidence"
python3 goddess.py route "Research the best architecture for this Python config system"
python3 goddess.py route "Help me schedule this paperwork"   # routes to Belldandy -> refused by quarantine gate

# Override the model (default gpt-5.6-luna)
python3 goddess.py ask urd "..." --model gpt-5.6-sol
```

Routing rules (`route`): medical / health / evidence → Urd;
schedule / admin / paperwork → Belldandy; research / architecture / code →
Skuld; no keyword match → Urd (senior sister, default).

## Spend note

Every `ask` / `route` that passes the gates makes one OpenAI Responses API
call. **Inference bills to Geoffrey's OpenAI project (LuHm OS)** — it is not
covered by his Muse subscription. Keep test calls tiny; confirm with
Geoffrey before any large or recurring spend. The `models` check and the
Belldandy refusal cost nothing.

## Standing laws baked into every seat prompt

Fail-closed · AI proposes / Policy authorizes / CI proves / Human promotes ·
no overclaiming green (unknown never becomes green) · canon names only ·
each goddess stays in her lane and hands off-lane work back to Lum.

## Files

- `goddess.py` — orchestrator CLI (Python stdlib only; shells out to the helper)
- `config.json` — seat table, model default, quarantine flags
- `prompts/urd.md`, `prompts/belldandy.md`, `prompts/skuld.md` — canon system prompts
- `tests/` — verification transcripts
- `STATUS.md` — build/verification status

## Dec 24, 2026 Reroll (Cast by Geoffrey)

Additive reroll under Geoffrey's Cast in the "video production workflow
notes and using AI with assisted creation" chat. Config version bumped
1 -> 2 (additive metadata only; every field `goddess.py` relies on is
intact).

What changed:
- A dated Dec 24, 2026 addendum was appended to all three seat prompts
  (`prompts/urd.md`, `prompts/skuld.md`, `prompts/belldandy.md`),
  preserving all existing prompt content, canon IDs, lanes, and standing
  laws. The addendum adds:
  - Platform attachments (Geoffrey's ruling): Skuld -> GitHub Copilot
    (stack also F-Droid, GitHub, Google AI); Belldandy -> Google;
    Urd -> dev stuff. All three overlap on the same OpenAI platform:
    they communicate, swap back and forth, and monitor each other's
    chats.
  - Mini-agent stacks: dumb-as-bricks single-function helpers (like the
    Instagram post-cleanup baby robot) tied to terminal bot, agent
    workflow, agent reasoning, agent work, or agent skills, used most
    effectively through each goddess's canon, cabinets, and 4x4
    alignment of her AI logic/reasoning.
  - Four passes all the time (AI is seldom correct on the first pass);
    the goddesses constantly monitor the chat to keep Lum, the AI boss
    orchestrator, on task — the boss toolchain. Mesh communication via
    RSS pipeline, JSON + Base64 manifest passes, SQL database holding
    candidate state (pointers + sigHex only, never raw secrets) and
    checking drift against canon.
  - The new video production workflow the seats serve: Writing ->
    Production -> Commercial Release, departments separated,
    razor-sharp focus, one skill one job, gates between phases,
    Geoffrey director and Crown. Phase roles: Urd audits
    drift/hallucination per clip at each gate; Skuld R&D / architecture
    / build config; Belldandy Commercial Release only (paperwork,
    branding, cards, SEO).
- `config.json` gained additive metadata only: top-level `reroll`
  record, and per-seat `platform_attachment`, `platform_stack`
  (Skuld), and `mini_agent_stack` keys.
- **Belldandy stays QUARANTINED.** Her prompt file was updated only.
  She was not enabled, her `quarantined`/`enabled` flags were not
  flipped, and no API call was made to her seat. Release is Geoffrey's
  Crown act alone and he did not give it.

Verification (Dec 24, 2026; transcripts in `tests/` with
`dec24-reroll` names): models check PASS (4 models, gpt-5.6-luna
present); `goddess.py list` PASS (Urd + Skuld enabled, Belldandy
QUARANTINED); Urd ask PASS — she stated name, canon ID
`urdDoctorGoddess`, lane, and "dev stuff" attachment in one sentence;
Skuld ask PASS — she stated name, canon ID `skuldResearch`, lane, and
GitHub Copilot attachment in one sentence; Belldandy ask REFUSED with
exit 3 and no API call. Total inference calls: 2, model gpt-5.6-luna.
