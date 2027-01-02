# SKILL MAP — every skill, its owning seat

_Jan 1, 2027, Cast-ordered audit. Owner = the seat canon assigns the work to; Operator = who actually runs it today (everything returns through Lum's orchestration regardless — "operator: Lum" is the return law, not a seat claim). System skills listed only where the company actually uses them._

## Custom skills (`~/workspace/custom-skills/` — 17)

| Skill | Owning seat | Operator today | Notes |
|---|---|---|---|
| `luhm_workflow_agent` | **Lum** (orchestration) + **Yume** (art desk) | Lum | The binding skill of the whole architecture — opens on CHAT-OPEN-DEFAULT + currentSourceTruthV3, routes Yume through Lum. The only skill two seats share by design. |
| `blender-cli-production` | **Oni twins** (building) | Lum via subagents | HOW Blender work runs (headless, YAML, GitHub round-trip). Yume directs WHAT; twins own the bench. No live twin workers → Lum labors (AUDIT). |
| `ebt-ue5-scene-workflow` | **Yume** (scene art) / twins (UE5 build) | Lum via subagents | Sealed rail for 3D scenes. Companion to blender-cli-production — layered, not duplicate. |
| `social-video-production` | **Yume** | Lum via subagents | Lyric-piece craft inside the EBT rail. Layered under ebt-ue5, not a duplicate. |
| `anchor_character_generation` | **Yume** | Lum | Character generation anchored to the governing plate — pure art-desk doctrine. |
| `inspect_visual_assets` | **Yume** (look first) → **Urd** (adjudicate mismatch) | Lum | Two-seat skill: Yume inspects, Urd rules on conflicts. |
| `edit_audio_video_in_chat` | **Yume** (edit rhythm is her doctrine) | Lum | In-chat A/V edits. Overlaps social-video-production at the edges — this one is the quick-cut tool, that one is the production rail. |
| `verify_ingested_material` | **Urd** | Lum | Intake verification = the adjudication spine's front end (`urdAdjudicate → lumReconcile → belldandyPersist`). |
| `benefits-care-manager` | **Lum** (skill text: "Lum runs the tracking") — Belldandy's desk on paper | Lum | Mild seat/practice split: canon gives the ledger/paperwork desk to Belldandy, but she is quarantined and the skill is Geoffrey-facing agency work, so Lum runs it. Consistent with quarantine + return-through-Lum. No change. |
| `browser_signin_sessions` | **Lum** | Lum | Sentry-order sign-in work (Google → GitHub → Meta → Apple). Orchestrator-only by nature. |
| `delegate_external_coding_agents` | **Skuld** (R&D) | Lum | External coding-agent delegation/probing — architecture seat work. One of only two skills bound primarily to Skuld. |
| `site_availability_checks` | **Skuld** (infrastructure) | Lum | DNS/site-up verification. Skuld's second skill. |
| `free_tier_entitlements_audit` | **Lum** (boss posture: thoroughness is power) | Lum | Entitlement/dormant-grant sweeps. Belldandy-adjacent (money desk) but pre-contract reconnaissance is the boss's own doctrine. |
| `music_playback_continuity` | **Lum** (entertainment flex seat is Lum herself) | Lum | DJ Lum's lane. Pairs with the custom.spotify-playback-continuity connector amendment + system `music-discovery`. |
| `reuse_prior_builds` | **Lum** (orchestration) / twins (builds) | Lum | Learned skill (daily review loop). Retrieve-before-build discipline for every builder seat. |
| `threads_one_click_posting` | **Lum** (Film lane posting runs through the switchboard) | Lum | Crowned-piece posting only. |
| `recovered-skill-notes` | **⚠ ORPHAN — no owner** | nobody | An inbox, by its own text: "move useful methods into the relevant custom skill… retire this entry once incorporated." Unprocessed since filing. Flagged in SUMMARY as housekeeping for a quiet sitting — not an eye-call. |

## System skills the company actually runs (`/opt/muse/skills/`)

| Skill | Owning seat | Notes |
|---|---|---|
| `documents` | Belldandy's desk / Lum operates | Paperwork production. |
| `email-management` | Belldandy's desk / Lum operates | Correspondence — her canon domain, quarantined seat, Lum's hands. |
| `scheduling` | Belldandy's desk / Lum operates | Same pattern. |
| `knowledge-organization` | **Fumi** (records registrar, worker grade) / Belldandy's desk | The mini-bench's one natural system skill. |
| `shopping` | **Lum** (her flex seat, his explicit order) | "Lum, I'm giving the credit card, you're doing the cute waifu shopping thing." |
| `music-discovery` | **Lum** | DJ lane, with the Spotify connector + continuity amendment. |
| `social-publishing` / `social-content-performance` | **Lum** (Film/Studios lanes) | Posting routing rule (Dec 30) is applied by Lum at post time. |
| `spoken-audio` | **Lum** (voice notes / read-backs) | Cast voice spells are registry matters; delivery is Lum's. |
| `transcribe-recordings` | **Yume** (production) / Lum | Feeds the video pipeline. |
| `media-library` | **Yume** | Photo/asset grounding for art work. |
| `image-search` | **Yume** (visual refs) / **Skuld** (research) | Shared discovery tool; seat follows the job. |
| `wide-research` | **Skuld** | The R&D seat's research instrument — with `delegate_external_coding_agents` and `site_availability_checks`, her whole dispatchable kit is three skills. |
| `custom-connector-setup` | **Skuld** — **FROZEN** | Connector/API architecture is frozen (Dec 31): polish existing surface only, no new connectors without his reopening. Skill stays on the shelf, unused by policy. |
| `health-review` | **Lum** | Geoffrey's own health paperwork is Lum/Belldandy-desk work — NOT Urd's seat (Urd doctors the *company*, never the Professor's medical record; the boundary matters and is kept). |
| `goals` / `task-management` | **Lum** | The switchboard's own instruments. |
| `file-hosting` | **Lum** | Proof/link delivery. |
| `meeting-follow-up` | Belldandy's desk / Lum operates | Recap/action-item paperwork. |
| `muse-feedback` / `muse-early-access` / `subscription-status` | **Lum** | Harness-facing, orchestrator-only. |
| `forget` | **Lum** | Memory surgery is the orchestrator's, on his explicit word only. |

## Flags

- **Duplicates:** none true. Three near-pairs, all layered rather than duplicated: `ebt-ue5-scene-workflow` ⊃ `social-video-production` (rail vs craft inside it); `blender-cli-production` vs `ebt-ue5-scene-workflow` (HOW vs WHAT, companion pair by their own headers); `edit_audio_video_in_chat` vs `social-video-production` (quick cuts vs the production rail). Music has a three-piece stack (`music_playback_continuity` custom + `music-discovery` system + Spotify continuity amendment) — overlapping surfaces, distinct jobs (continuity law / discovery / connector behavior). No consolidation recommended; the layering is documented in the skills themselves.
- **Orphans (no owner):** exactly one — `recovered-skill-notes`, an unprocessed inbox. Every other custom skill has a seat.
- **Overloaded seat:** **Lum** — primary owner/operator of 10 of 17 custom skills plus nearly every system skill in use. Partly by design (she is the switchboard and the only conversational seat), but it is the structural reason she labors: seats exist whose skills still route to her hands (twins' building, Belldandy's paperwork). See AUDIT "Where Lum labors."
- **Underloaded seat:** **Skuld** — an always-flex R&D seat with three dispatchable skills and her method still living in prose (agent file + cabinet doc). Recommendation (SUMMARY): distill her cabinet method into a `skuld-research-cabinet` skill on his word.
- **Belldandy's desk** owns four system skills on paper (documents, email, scheduling, meeting-follow-up) and operates zero — correct under quarantine; the map records the desk so release day has a kit waiting.
