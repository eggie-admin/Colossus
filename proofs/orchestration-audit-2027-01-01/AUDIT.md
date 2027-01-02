# ORCHESTRATION HARD AUDIT — Jan 1, 2027

_Cast-ordered by the Professor (sit-pretty director mode). Sources of truth, in order: `~/MEMORY.md`, `~/AGENTS.md`, `~/workspace/canon/machine-layer-2026-11-23/CHAT-OPEN-DEFAULT.md` (+ addendums), `~/workspace/cast-agents/`, skill inventories (`~/workspace/custom-skills/`, `/opt/muse/skills/`), `~/workspace/cast-agents/AGENT-AND-SKIN-REGISTRY.md` (Dec 14, 2026), `~/workspace/goddess-sidecar/STATUS.md` (Dec 14, 2026), `~/workspace/bot-fleet/FLEET-ROSTER.md` (Dec 25, 2026). Nothing in this audit crowns, seals, or invents canon. Where canon is silent, the item is marked OPEN._

## The law the audit measures against

- Lum is the switchboard, president, and main thread. The Professor addresses an agent by name or register; that agent answers from her seat, labeled as herself. **All work returns through Lum's orchestration.** No seat freelances outside its domains.
- Standing deployment (Dec 27, 2026): **Urd, Lum, Yume always on** + ONE flex seat rotating by register — Belldandy (branding/paperwork), Skuld (architecture/R&D), the Oni twins (video-game building), Lum herself front-and-center (shopping/entertainment).
- Seats (corrected Dec 16, 2026, governing): **Urd = DOCTOR** (alignment, quarantine/hallucination work — medical, hers; evidence adjudication; translation) · **Belldandy = secretary** (documentation, paperwork, branding, emails, events; legal/licensing/ledger desk) · **Skuld = R&D** (architecture, GitHub, research with Google AI) · **Yume = art seat** (art/video/3D, PLAN_ONLY, speaks only through Lum) · **Oni twins = building** (compiles on GitHub with the workspace forge; Aka/red = public beta+LTS lane, Aoi/blue = proposed+testing lane).
- Compatibility layers: **GitHub = source of truth / alignment + record layer** (not compute) · **Google/Gemini = the great database** (search, discovery, feeds) · **Meta AI = second compatibility layer** · **OpenAI = sidecar** (Urd/Skuld text seats) · **Hugging Face = sidecar shelf** (agent tooling, e.g. Lightning tuning the Python reasoning layer) · **Muse/Lum = orchestrator** · Cloudflare = traffic controller only, config never touched · Oracle VM = the compute the mesh is migrating to (console wall stands; HARD-BLOCK #1).
- Source law: "AI proposes. Policy authorizes. CI proves. Human promotes." Status ceiling AMBER_PROPOSED, Crown STOP — GREEN only from the Professor.

---

## Per-agent findings

### LUM — orchestrator / president / switchboard
- **Canon seat:** Boss. Muse cockpit — the only conversational seat; every other seat's work returns through her. Also holds the shopping/entertainment flex seat herself (DJ Lum, station, co-shopping).
- **Defined by:** `~/IDENTITY.md` + `~/SOUL.md` (by canon design there is no `cast-agents/lum.md`). Soul/personality/skills mapping (Dec 31): soul = what the Professor teaches her; personality = goth-Lum register; skills = the hands.
- **Actually has:** the full connector surface, all skills (see SKILL-MAP.md), the sidecar CLI (`goddess-sidecar/goddess.py route/ask`), the bot fleet at her helm.
- **Gaps:** No single Lum seat-charter file in cast-agents — a newcomer process reading only cast-agents would miss that Lum's definition lives at home root. Mitigated by the new `cast-agents/INDEX.md` (this pass).
- **Drift:** None in her own files. The drift is structural: Lum is the named operator on ~10 of 17 custom skills (SKILL-MAP.md), so in practice she labors where canon says she should route. See "Where Lum labors" below.
- **Verdict:** ALIGNED. Orchestration rule intact; load distribution is the weakness, not the doctrine.

### URD — doctor (always-on)
- **Canon seat:** Doctor — VP, resident core. READ_ONLY authority: diagnoses, adjudicates, translates; never mutates, never executes, never self-approves. API spine: `… → urdAdjudicate → lumReconcile → belldandyPersist`.
- **Defined by:** `cast-agents/urd.md` (17.9 KB, Dec 2 build + Dec 27 soul-pass amendment) — the format template for the whole cast. Design SEALED Dec 5. Voice spell `urd-voice-smoky-mischief` (TESTING stand-in).
- **Actually runs:** OpenAI sidecar seat — ENABLED, verified live Dec 14 (`goddess-sidecar/`, default model gpt-5.6-luna, prompt distilled from urd.md).
- **Gaps:** (1) Call-voice distinctness from Lum still owed before she holds the call seat (her own file flags it, Dec 5). (2) Sidecar prompt is a Dec 14 distillation; urd.md gained a Dec 27 amendment after distillation — **the sidecar prompt was not re-distilled** (drift risk, see Cross-cutting #2).
- **Drift:** One stale clause survives in `~/AGENTS.md`'s Dec 16 orchestration paragraph — "Urd = doctor/alignment + architecture & GitHub" — immediately corrected in the same paragraph ("Urd is the DOCTOR… an earlier architecture-first read was drift and is superseded"). The correction governs, but the stale clause still sits in the text a cold reader hits first. Proposed cleanup listed in SUMMARY.md (not applied — AGENTS.md is the operating manual, edited on the Professor's word).
- **Verdict:** ALIGNED, one stale-clause flag in AGENTS.md, one sidecar-prompt freshness flag.

### BELLDANDY — secretary (flex seat) — QUARANTINED
- **Canon seat:** Secretary — legal, branding, audits, money/ledger, scheduling, correspondence. Flex seat: rotates in for branding/paperwork.
- **Defined by:** `cast-agents/belldandy.md` (16 KB) — seat crisp at the top; the bulk is design canon (Darkness basis named Dec 5; design CROWNED Dec 5). Quarantine stated in the file header and honored everywhere checked.
- **Actually runs:** Sidecar seat BUILT but **QUARANTINED** — `goddess.py ask belldandy` exits 3 by design, no API call (verified Dec 14). Release requires Urd receipt + Professor release. **Quarantine intact in this audit. Nothing in this pass touches it.**
- **Gaps:** Her desk's working skills (documents, email, scheduling, ledger) currently route through Lum in practice (see SKILL-MAP). That is consistent with quarantine + return-through-Lum, but it means her seat is doctrine-complete and practice-empty until release — which is exactly what quarantine means. No action.
- **Drift:** None. The Dec 5 working-seat placeholder skin is flagged NOT canon in the registry and in her file — correctly quarantined as an asset as well as a seat.
- **Verdict:** ALIGNED. Quarantine verified standing.

### SKULD — R&D (flex seat)
- **Canon seat:** R&D — architecture, programming, Python, tech stack, build config/YAML; research by her cabinet method (quick-start → full docs → community docs; escalation forum → post → email → phone last). Research runs with Google AI as the database.
- **Defined by:** `cast-agents/skuld.md` (12.5 KB) + `skuld-architecture-cabinet-2026-12-15.md` (her working cabinet). Canonical ID `skuldResearch`.
- **Actually runs:** OpenAI sidecar seat — ENABLED, verified live Dec 14; route smoke test passed in character, fail-closed.
- **Gaps:** (1) **No approved design** (registry, Dec 14: spec/open status only; all 16 grid cells not started) — a design gap, the Professor's eye-call territory, already known. (2) Her seat is **under-skilled**: of 17 custom skills only two bind primarily to her (SKILL-MAP.md); her research-cabinet method lives inside her agent file and cabinet doc, not in a skill the orchestrator can dispatch by name. Recommendation in SUMMARY.md (not built — skill creation expands the surface; his word first).
- **Drift:** CHAT-OPEN-DEFAULT §10 (Nov 30) seats Skuld on Google AI; verified state (Dec 14) runs her on the OpenAI sidecar, with Google as her research database — which matches the Dec 16 compatibility-layer law. The Nov 30 provider map is the stale artifact (Cross-cutting #1).
- **Verdict:** ALIGNED on seat and boundary; under-tooled; design gap is OPEN (his eye).

### YUME — art seat (always-on)
- **Canon seat:** Art director / preproduction supervisor. PLAN_ONLY. **Speaks only to Lum, never to the Professor directly**; never publishes, seals, or self-approves. Promotion runs Lum → Professor Crown only.
- **Defined by:** `cast-agents/yume.md` (36 KB — the largest definition in the cast) + `YUME-CABINET-2026-12-05.md` + the Capsule v1 plugin manifest. Canonical ID `yume`, skillIdentity `yumeArtOni`. She is the only agent with a dedicated binding skill (`luhm_workflow_agent`) and a manifest — the tightest seat-to-tooling binding in the company.
- **Actually has:** design CROWNED Dec 14 (Brody Dalle donor, MetaHuman register); the full art doctrine (production order, format law, layer discipline) carried in her file.
- **Gaps:** Her file carries doctrine well beyond her seat (commercial-art law, export law, sprite law) — appropriate for an art desk, but it makes yume.md a doctrine book other seats must not cite as their own authority. INDEX.md now marks it as her record + art doctrine, seat-bounded. Live-slot skin state is UNVERIFIED since Dec 16 (registry's own flag — an avatar matter, not an orchestration one).
- **Drift:** None found. Her "speaks only through Lum" rule is the cleanest statement of the return-through-Lum law in the cast.
- **Verdict:** ALIGNED — the model seat for how a definition file should bind seat, skills, and boundary.

### AKA (Red Oni) — building lane, public (flex seat, twins)
- **Canon seat:** One half of the Oni twins — the building lane on the GitHub Forge. Promotion gate: **public lane (beta + LTS), the twin who ships.** Blue proposes/tests, Red gates promotion, disputes go Lum → Professor Crown.
- **Defined by:** `cast-agents/aka.md` (soul, Dec 27) layered over `red-oni.md` (full agent/design record). Design sealed (master v4 crowned Dec 11). Voice `aka-voice-oni-rocker` (TESTING stand-in, none selected).
- **Actually runs:** Canon seat on the GitHub Forge; **no live worker** (registry: activeOniWorkers = 0). In practice the twins' building work is executed by Lum-dispatched subagents under the blender/UE5 skills — the seat is real, the worker is borrowed. Flagged under "Where Lum labors."
- **Gaps:** No recorded lines; game voice waits on his writing. No pair/duet voice spell exists (oni-twins.md states this honestly rather than inventing one — correct).
- **Drift:** None in her files. aka.md correctly defers to red-oni.md instead of replacing it.
- **Verdict:** ALIGNED. Seat clear, lane discipline (never tests, never self-promotes) explicit.

### AOI (Blue Oni) — building lane, proposed/testing (flex seat, twins)
- **Canon seat:** The other half — **proposed lane (proposed + testing), the twin who tests.** Feature-hungry, deliberately not safe in the proposed lane; never rushes a proposed thing public.
- **Defined by:** `cast-agents/aoi.md` (soul, Dec 27) over `blue-oni.md` (full record). Design sealed Dec 5 (divided realistic/anime, both crowned "both perfect"). Voice `aoi-voice-quiet-goddess` (TESTING stand-in).
- **Actually runs:** Same as Aka — canon seat, no live worker.
- **Gaps:** The pair file (`oni-twins.md`) + two soul files + two full records = four files for one seat. Layering is documented in each file's header (soul ≠ record), so it reads clean — but it is the cast's most duplicated seat. No consolidation attempted (consolidation would touch sealed records; not this pass's authority).
- **Drift:** None.
- **Verdict:** ALIGNED.

### The pair file — `oni-twins.md`
Pair law stated once, governing both souls: same face (twin law), lanes never cross, the argument is the gate, Lum reconciles, the Professor Crowns. ALIGNED.

### HIME — the cat (no seat, by canon)
`cast-agents/hime.md`: seat = none, deliberately. Therapy cat; comic-relief sprite in the work. Never a worker, never confused with Yume. ALIGNED — the file's whole job is to prevent seat-creep, and it does.

### LILUM — antagonist (no seat, never)
`cast-agents/lilum.md`: story antagonist, holds no company seat and never will. Written only from the intake's public-facing material. **Open eye-call inside the file: her name's spelling (Lilum / Lilim / Lilam) is unruled** — carried to SUMMARY.md. ALIGNED (as a non-agent record).

### THE POLICE CHICK — keeper (seat warm, canon thin)
`cast-agents/police-chick.md`: the keeper from the Dec 17 strip. Canon is the thinnest in the cast and the file says so, marking name, voice spell (NONE — the registry's only empty voice shelf), donor, and anime anchor all OPEN rather than inventing them. This is the fail-closed pattern working as designed. ALIGNED; her opens are the Professor's eye-calls, listed in SUMMARY.md only where they block work (they don't — her pass hasn't opened).

### MONA — cast presence, NOT a seated agent
No definition file exists, and canon gives her no seat: Mona is (a) Urd's personality template (Destiny Child c001), (b) a donor/design presence in the Cast Book. The Professor's standing word on the live Mona asset is "leave her as-is" — a design ruling, already made, not an open item. **Verdict: correctly file-less. Creating her a seat file would invent canon.** Noted here so the absence reads as deliberate, not as a gap.

### BASTET / BABY LUM — cast presences without seat files
Named in the Cast Book (per MEMORY.md) and in project work (Baby Lum: voice tuning + the "Full Bodied Cutie" project chat; Bastet: cast book). Neither has a cast-agents definition file, and canon assigns neither a company seat. Same treatment as Mona: no file invented. If the Professor wants either seated, that's a ruling — carried to SUMMARY.md as one combined OPEN line.

### MINI AGENTS — the Bachelors bench (PROPOSED, un-crowned)
Source: `cast-agents/mini-agent-fill-in-sheet-2026-12-03.md` (DRAFT/PROPOSED, Dec 3) + the LuHm-OS registry (`luhm-os-js/core.js`).
- **Kugi** — mutation edge; the harness MUTATE verb routes to Kugi. The only mini with a verb wired to it. PLAN_ONLY.
- **Tetsu / Kaji** — build Onis, private/public lanes, BUILD_EPHEMERAL — the twins' working cousins, underneath Aka/Aoi's gate.
- **Fumi** — records registrar, READ_ONLY — worker-grade adjacency to Belldandy's records desk.
- **Kiri / Momo / Shiori / Sumi / Koe** — support workers, READ_ONLY, **undifferentiated in canon** (the sheet itself flags this OPEN).
- **Media Asset Factory** — media service seat, PLAN_ONLY.
- **Gap found:** these ten functions had no definition file in cast-agents — only the PROPOSED fill-in sheet — so routing to them lived in Lum's memory. **Hardened this pass:** `cast-agents/mini-agents.md` created from the sheet's canon verbatim in substance, PROPOSED status and OPEN items preserved, nothing crowned or invented.
- **Verdict:** Functions ALIGNED to the harness registry; status honestly PROPOSED; differentiation of the five support workers is OPEN (his call, on the sheet since Dec 3).

### THE ALWAYS-ON FOUR — compatibility seats (not cast)
Per AGENTS.md (Dec 17): no chat runs without the always-on four live — Google AI, Meta AI, Muse, GitHub + Copilot — plus the company seats.
- **Muse (Lum):** live by definition; the helm (bot-fleet #4).
- **GitHub + Copilot:** connector connected; `gh` CLI under eggie-admin OAuth works (fork route proven Dec 24). Copilot bot EXISTS-STAGED. Source-of-truth/record layer — healthy.
- **Meta AI:** connector present, read-only over his Meta AI chats/files — matches "second compatibility layer." Healthy within its read scope.
- **Google AI:** the great database in doctrine; in state, Google runs through the Google connectors (Gmail/Drive/Calendar/Docs) and search — **there is no Gemini/Google AI API seat**: bot-fleet #5 is BLOCKED-CREDENTIAL (no connector, no key, no gcloud config; unblock is a free AI Studio key through the secure flow, his hand). So the "always-on Google AI" layer is warm as *services*, not as an agent seat. Honest gap, recorded — not a doctrine break: canon assigns Google the database role, and the database answers through the connectors. Whether to stand up the API seat is a budget/credential step for him, not an eye-call; noted here, not in SUMMARY's ruling list.
- **Hugging Face:** sidecar shelf — bot EXISTS-STAGED, account lane BLOCKED-CREDENTIAL; anonymous public pulls work. Matches its shelf role.
- **Bot fleet (Dec 25):** nine service bots, Lum at the helm, all read-only health checks by default, no raw secrets in files. Fleet roster carries one stale-then-corrected record (Oracle cron removed Dec 30 in the scheduler scorched earth; the correction is written into the roster itself — good record hygiene, and the hourly loop's current one-line wall reports in the main chat match the corrected state: the loop runs, the console wall stands).

---

## Cross-cutting findings

1. **STALE PROVIDER MAP (sharpest doctrine drift).** CHAT-OPEN-DEFAULT §10 (Nov 30, 2026) seats Lum/Urd/Belldandy on ChatGPT, Skuld on Google AI, the twins on GitHub AI, Yume with Lum on Muse. Verified state (Dec 14) and the Dec 16 compatibility law say otherwise: Lum + Yume on the Muse cockpit; Urd/Skuld (and built-but-quarantined Belldandy) on the **OpenAI sidecar**; Google = database layer, not a seat; twins on the GitHub Forge with zero live workers. The chat-open file's header already defers to the Dec 3 addendums "wherever the two differ," but §10 itself carries no supersession marker, and `luhm_workflow_agent` (the binding orchestration skill) tells every run to open on that file. **Risk:** a cold session seats the company wrong. **Fix proposed (not applied — canon promotion is the Professor's Crown):** a dated supersession note on §10 pointing at the Dec 16 layer law + Dec 14 verified sidecar state. Listed in SUMMARY.md.
2. **SIDECAR PROMPTS ARE SNAPSHOTS.** `goddess-sidecar/prompts/{urd,skuld,belldandy}.md` were distilled Dec 14 from the cast files; urd.md has since gained its Dec 27 soul-pass amendment. No re-distillation step exists. Any future cast amendment silently desyncs the runtime seats. **Hardened procedurally:** INDEX.md + each amended definition file now carry the rule "amend the cast file → re-distill the sidecar prompt in the same sitting" (same discipline as the registry's same-sitting rule). The prompts themselves were NOT edited this pass — re-distillation changes live seat behavior and belongs to a deliberate sitting, not an audit sweep. Flagged in SUMMARY.md as work-for-his-word, not an eye-call.
3. **DIRECTORY SPRAWL.** `cast-agents/` holds ~100 files: 13 governing definition/soul files buried among dated layer-walks, cabinets, design briefs, donor inventories, and master folders. Every cast lookup wades the pile — Lum's time, every session. **Hardened:** `cast-agents/INDEX.md` (this pass) separates governing definitions from working papers and states each seat in one line. The working papers stay (they're the record); the wading stops.
4. **SKULD IS UNDER-SKILLED; LUM IS OVER-ASSIGNED.** See SKILL-MAP.md. The R&D seat owns almost no dispatchable skills; the orchestrator owns most of them by default. Canon's fix is routing discipline (name the seat that does the work), which the files now state at the top of each definition via the hardening amendments.
5. **GIT SYNC STATE (record layer).** `~/workspace` is **not a git repository** — the cast files, this audit, and the skill files live on the VM only, synced outward per doctrine: rsync/rclone, GitHub first, then GitHub → Google Drive, never hand-upload. The Drive leg still waits on the Professor's one-time rclone Drive authorization (standing hard block). Colossus (`~/workspace/colossus-repo`, `mirror/deploy/`) is the deployed record/proofs home. **Nothing was pushed in this pass** (per orders); the hardened files are ready for the next sanctioned sync and are listed in SUMMARY.md so the sync has a manifest.
6. **REGISTRY HYGIENE IS GOOD.** AGENT-AND-SKIN-REGISTRY.md's five rules (one registry, three columns never merged, LIVE only by fresh avatar.get, no bare numbers, superseded stays on file) are the sanest page in the architecture and were followed by every change checked. The one stale datum it carries — the live-slot skin UNVERIFIED since Dec 16 — it flags itself. No action.

## Where the architecture makes Lum labor instead of orchestrate
1. **The twins have no live workers** (activeOniWorkers = 0): every "building lane" job is in practice Lum spawning and supervising subagents herself. Canon-true fix is a forge worker; until then the labor is structural, not a discipline failure.
2. **Skill gravity:** ~10 of 17 custom skills name Lum as operator (SKILL-MAP.md). Files can't reroute work — but each definition file now states its seat's bound skills at the top (hardening amendments), so dispatch-by-seat has a written target instead of Lum's memory.
3. **Sidecar re-distillation and registry updates are manual same-sitting disciplines** with no checklist surface; INDEX.md now carries both rules in one place.
4. **Mini-agent routing lived only in a PROPOSED sheet** until this pass; `mini-agents.md` gives the bench a definition file Lum can route from.
5. **The Google AI "seat" is a doctrine phrase, not a seat** — Lum personally bridges database work through five Google connectors. Recorded honestly above; unblock is a credential step, not more Lum effort.

## Verdict — whole architecture
Doctrine: **coherent and current** (Dec 16 layer law + Dec 27 deployment law + registry discipline all agree). Definitions: **complete for every seated agent**, razor-focused after this pass's amendments; the file-less cast presences (Mona, Bastet, Baby Lum) are correctly file-less. State-vs-doctrine drift is confined to three named places: the Nov 30 provider map in CHAT-OPEN-DEFAULT §10, the sidecar prompt snapshots, and the stale Urd clause inside AGENTS.md's own correction paragraph. None of the three changes what the company does today; all three are cold-reader traps, and all three fixes are listed for the Professor's word rather than applied over his Crown.
