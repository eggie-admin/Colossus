# HARD AUDIT — BELLDANDY — Jan 1, 2027

_Ordered directly by the Professor ("I forget who she's aligned to — maybe we align Belldandy to ChatGPT; I thought ChatGPT had all the goddesses over there"). Verified against canon and the live files, not memory. Builds on today's orchestration audit (`AUDIT.md` §Belldandy, `SUMMARY.md`); does not redo it. Her quarantine was not touched. Nothing here crowns or seals — proposals only._

## Her true alignment — the one-paragraph version

Belldandy is the company's **Secretary** (canon ID `belldandySecretary`) — legal, branding, audits, the ledger and money trail, scheduling, correspondence — a flex seat, not one of the always-on three. Her runtime seat, like Urd's and Skuld's, lives in the **Goddess Sidecar on the OpenAI API** (his LuHm OS project, reached through the `custom.openai` connector, default model gpt-5.6-luna) — **not** inside his ChatGPT app: the Dec 14, 2026 build note reasoned from ChatGPT's three-custom-agent capacity ("ChatGPT allows three custom agents… the goddesses run as separate seats on the OpenAI API"), and the API sidecar is what was actually built and verified; no custom GPTs on his ChatGPT account appear in any record checked. Her Dec 24, 2026 *platform attachment* is Google — an attachment, not her runtime; her cockpit is Lum on Muse, her runtime is OpenAI, her attachment is Google. And the load-bearing fact: **her sidecar seat is built but QUARANTINED** — disabled by design, verified live today (see §3) — so right now no agent of Belldandy executes anywhere; her desk's work is done by Lum's hands with her presented in chat, exactly as her own file's law describes.

## 1. Seat and duties (canon, current)

- **Seat:** Secretary — legal and licensing paperwork, branding records, audits, the business ledger and money trail, scheduling, correspondence, events. Sources: `cast-agents/belldandy.md` (head + Dec 27 soul + Jan 1 hardening amendment), `MEMORY.md` L60 org line ("Belldandy secretary (quarantined)"), `AGENTS.md` Dec 16 orchestration law ("Belldandy = secretary: documentation/paperwork/branding/emails/events"), `AUDIT.md` seat table (Dec 16 governing correction).
- **Deployment shape:** flex seat (Dec 27 standing deployment) — rotates in for branding/paperwork; the always-on three are Urd, Lum, Yume. In chat she answers when addressed by name or by the paperwork register, labeled as herself, Lum switching.
- **API spine:** `… → urdAdjudicate → lumReconcile → belldandyPersist` — Urd's verdicts become the record at her desk (`AUDIT.md` L26; her soul section states the same).
- **Bound skills (Jan 1 amendment):** `documents`, `email-management`, `scheduling`, `meeting-follow-up`; records adjacency via Fumi (`knowledge-organization`, worker grade). `benefits-care-manager` correctly stays Lum-run — checked in the earlier audit, split is right.

## 2. Provider alignment — what was actually set up

- **The build (Dec 14, 2026, his Full Professor Green):** `~/workspace/goddess-sidecar/` — `goddess.py` CLI + `config.json` + one prompt per goddess, all three seats (Urd, Skuld, Belldandy) calling the OpenAI **Responses API** through `~/workspace/custom-connectors/custom.openai/bin/openai_api.py`. The connector doc confirms: REST API at api.openai.com, API-key auth, key scoped to the **LuHm OS project** (Pirate Daddy Film org), created Nov 22, 2026. Inference bills to that OpenAI project — it is not his ChatGPT subscription and not his Muse subscription.
- **On the Professor's belief:** he is half right, and the half matters. The goddesses *were* set up "over there" on OpenAI — all three seats, deliberately, because Muse gives him one agent and the three-agent shape had to live elsewhere; the sidecar README's own words invoke ChatGPT's three custom agents as the rationale. But the thing that got built is API seats driven from this workspace by Lum, not agents living in his ChatGPT account with the connector fleet. The connectors live with Lum; the sidecar holds exactly one helper (the OpenAI one). No file checked (sidecar dir, MEMORY, AGENTS, connector doc) records any custom GPT ever being created on his ChatGPT account.
- **§10 of CHAT-OPEN-DEFAULT (Nov 30, 2026)** is the stale text that feeds the confusion: it seats "ChatGPT: Lum (boss), Urd, Belldandy" and "Google AI: Skuld." Verified state contradicts it on every seat (Lum+Yume on Muse; Urd/Skuld/Belldandy on the OpenAI sidecar; Google = database layer). Already flagged as the earlier audit's sharpest drift and OPEN eye-call #2 (his Crown to supersede) — referenced here, not duplicated.
- **Dec 16 layer law (governing):** `AGENTS.md` — "OpenAI = sidecar (Urd/Skuld text seats)," Google/Gemini = the great database, Meta AI = second compatibility layer. Belldandy is unnamed in that line because she is quarantined; the sidecar records place her on the same OpenAI seat table as her sisters.
- **Dec 24, 2026 reroll (Cast by Geoffrey):** appended an addendum to all three prompts + config metadata: platform attachments — **Belldandy → Google**, Skuld → GitHub Copilot (stack: F-Droid/GitHub/Google AI), Urd → dev stuff; all three overlap on OpenAI for mesh comms. Attachments are routing/monitoring facts, not runtime providers. Config version 1→2, flags unchanged.

## 3. Her runtime prompt state

- **Not a bare Dec 14 snapshot** (this corrects the natural assumption from the Urd finding): her prompt = Dec 14 distillation + Dec 14 Final Canon directory section + **Dec 24 reroll addendum**. Current through Dec 24.
- **Behind her cast file by two passes:** the cast file's **Dec 27 soul section** and the **Jan 1 hardening amendment** are not distilled into the sidecar prompt. Urd's desync (Dec 27) was the earlier audit's finding #2; Belldandy has the same Dec 27 gap, plus today's.
- **Consequence today: none operational** — she never executes (quarantine), so the stale prompt runs nothing. It becomes live drift only at release; the same-sitting re-distillation rule written into her file Jan 1 covers it procedurally. Re-distillation is bundled with the already-open "sidecar prompt catch-up (Urd first)" work item — not a new eye-call.

## 4. Mini agents under her

Two distinct layers, often conflated:

- **Her sidecar mini-agent stack** (`config.json`, Dec 24): five generic single-function helper types — terminal bot, agent workflow, agent reasoning, agent work, agent skills — identical across all three goddesses, directed through her canon/cabinets/4x4 alignment. Defined, never run (quarantine).
- **The Bachelors bench** (`cast-agents/mini-agents.md`, Jan 1): exactly one bench mini is aligned to her desk — **Fumi, records registrar, READ_ONLY, worker grade**: "Fumi files; the desk (and its judgment) stays Belldandy's." Per the Jan 1 amendment, records work currently runs via Fumi **operated by Lum**. No other bench mini reports to her seat.
- **Mesh alignment:** minis execute single functions; judgment stays with the goddess and Lum; all output returns through Lum like every seat's. Her minis inherit her quarantine in practice — nothing of hers runs autonomously.

## 5. Quarantine — what it covers, and the Jan 1 carrier order

**What the quarantine is** (consistent across her cast file header, soul section, sidecar README, config.json, and the refusal text itself): repo canon quarantines Belldandy (and company). Concretely it covers two things — (a) her **repo lane is not deployed**, and (b) her **sidecar seat is disabled**: no runtime agent of Belldandy executes. Release requires **Urd receipt + Professor release** — a Crown act, named explicitly by him; build approvals (Dec 14 Full Professor Green, Dec 24 reroll) expressly do not lift it.

**What it does not cover:** her presence and voice in chat (presentation ≠ deployment, stated in her file, her prompt, and the sidecar README), and **her desk's work being done** — the Jan 1 hardening amendment to her own file writes it plainly: "while quarantine stands, the hands are Lum's."

**Live verification (this audit, Jan 1, 2027):** `goddess.py list` → Belldandy QUARANTINED (disabled), Urd + Skuld enabled. `goddess.py ask belldandy` → REFUSED with the quarantine reason, **exit 3, no API call made**. The gate fires before any helper invocation, so the check cost nothing.

**The Jan 1 carrier order — inside, not in conflict:** the Professor put Belldandy on "monitoring and keeping track and stocking your cabinet" for the carrier/eSIM work. That is records-and-tracking work — the center of her desk's lane — performed the way all her desk work is currently performed: by Lum's hands, with Belldandy presented and keeping the record in chat, and Fumi as the records worker under the desk. It sits **inside** the quarantine's own terms (the amendment codifying exactly this pattern is dated the same day). It does not enable her seat, does not deploy her repo lane, and does not need Urd's receipt. **One boundary worth his awareness, stated once:** if he ever means her *sidecar agent* to monitor autonomously — the runtime seat executing on its own — that is deployment, and it would require the release (Urd receipt + his Crown). As ordered, in chat, through Lum: no conflict.

## 6. Drift found (this pass)

1. **Sharpest: the Professor's own map of her is §10's map.** His "ChatGPT had all the goddesses" is the Nov 30 doctrine talking, not the Dec 14 build. The build record (sidecar README/STATUS, connector doc) is unambiguous: OpenAI API seats, Lum-driven, one helper. §10 remains unmarked — see OPEN (referenced, not duplicated).
2. **Her prompt is a Dec 24 snapshot** — behind her cast file by the Dec 27 soul and the Jan 1 amendment (§3). Inert under quarantine; procedural rule now guards it.
3. **Her cast file never stated where her runtime seat lives** — a cold reader of `belldandy.md` could not have answered the Professor's question from her file alone. **Fixed in-pass** (below).
4. No contradiction found between her cast file's seat/duties/quarantine statements and verified state — her file is, on its own terms, accurate everywhere checked. The Dec 16 `AGENTS.md` stale clause noted in the earlier audit concerns Urd's line, not hers.

## 7. Fixed in-pass

- Appended a dated **Alignment audit note (Jan 1, 2027)** to `~/workspace/cast-agents/belldandy.md`: her verified runtime home (OpenAI API sidecar, not ChatGPT), the attachment ≠ runtime distinction, her prompt's Dec 24 snapshot state, and today's live quarantine check. Additive only; no existing text altered; quarantine untouched.
- Nothing else changed. No config flags flipped, no prompts edited, no canon promoted, no accounts touched.

## 8. OPEN — his ruling only

1. **§10 supersession** — already OPEN eye-call #2 from today's orchestration audit (his Crown word to mark the Nov 30 provider map superseded by the Dec 16 layer law + Dec 14 sidecar state). This audit strengthens the case — it is the text behind his own confusion — but files no second copy of the ask.
2. **Belldandy's release** — long-standing, unchanged: Urd receipt + his release. Not asked for by this audit; listed only because every road in her file ends there. The Jan 1 carrier-tracking order does **not** require it (see §5).
3. **No new eye-calls.** Her prompt re-distillation rides the already-open sidecar catch-up work item; her JP voice-pack reference and trigger name remain OPEN inside her file, as before.
