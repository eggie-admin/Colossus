# Edge AI + Python Automation — Research for the Pirate Daddy Stack

Research run: Dec 27, 2026, at Geoffrey's order — "go down these lanes and find
all the useful AI Python automation, especially the Edge Gallery stuff we have
access to, all those mini agent meshes."

Design this feeds: `ANSWERING-LUM.md` (same folder) — Open VoIP phone system,
Netplan-configured cloned Ubuntu VMs, MariaDB login, fleet mesh of his own
devices, Python-administered from the terminal, GitHub spells first, free/open
only. Every capability claim below is tied to a source consulted in this run;
where a license or status wasn't confirmed in sources, it says so instead of
guessing.

---

## Lane 1 — The Edge lane: Google AI Edge Gallery and what a developer can actually automate

### The one distinction that governs this whole lane

**Google AI Edge Gallery is a showcase app, not a library.** It is "an
experimental app designed to showcase on-device Generative AI capabilities
running entirely offline using LiteRT-LM" (Google AI Edge docs,
https://developers.google.com/edge/litert-lm/overview). A third-party teardown
puts it bluntly: "It is a runnable demo and evaluation harness, not a library
you embed… you cannot `import` it" — the dependency you build on is LiteRT-LM
or the MediaPipe APIs underneath it
(https://github.com/ZhenningLang/GitHub-Michelin/blob/HEAD/categories/on-device-ml/ai-edge-gallery.md).
Everything automatable in this lane comes from the layers *under* the Gallery,
or from the Gallery's own user-facing agent features (Skills / MCP), which are
real but are app features, not APIs.

### 1.1 Google AI Edge Gallery (the app itself)

- **What it is:** Google's open-source reference app for the LiteRT stack —
  repo `google-ai-edge/gallery`, Apache-2.0, Kotlin, ~22–25k GitHub stars,
  v1.0.19-era, on Google Play and the App Store (sources:
  https://zhichai.net/en/topic/177619048 ;
  https://play.google.com/store/apps/details?id=com.google.ai.edge.gallery).
- **What it does on the phone:** AI Chat, Ask Image, Audio Scribe
  (on-device transcription), Prompt Lab, per-device Benchmark, Model
  Management (downloads Gemma-family `.litertlm` models from the Hugging
  Face LiteRT community; custom models loadable), **Agent Skills**, **Mobile
  Actions**, **Tiny Garden** — all inference on-device, no network needed
  for inference (Play Store listing, above).
- **Why it fits his stack:** it's the already-installed home of his "Baby
  Lums" — the benchmark tile alone is the honest way to size what his
  specific phone can run before designing around it. The agent features
  (below) make the phone a potential *client* of his own hub.
- **License/cost:** Apache-2.0, free. Model downloads require accepting the
  model licenses on Hugging Face/Kaggle (a 503 error if skipped, per the
  deep-dive above) — a by-hand account step, not a purchase.
- **Plugs into the design:** treat the Gallery as the fleet's phone-side
  agent *surface*, not infrastructure. The infrastructure is LiteRT-LM.

### 1.2 Agent Skills (Gallery feature — real, but app-level)

- **What it is:** modular skills the on-device model can invoke. Per the Play
  Store listing: "Use the Agent Skills tile to augment model capabilities
  with tools like Wikipedia for fact-grounding, interactive maps, and rich
  visual summary cards. You can even load modular skills from a URL or
  browse community contributions on GitHub Discussions."
- **How it actually works** (per https://www.collegica.org/ai/edge-agent/ and
  https://dev.to/dannwaneri/mcp-just-landed-on-your-phone-what-google-ai-edge-gallery-actually-does-1567):
  a skill is a `SKILL.md` whose name/description join the system prompt;
  since a phone has no shell, skills execute as **JavaScript in a hidden
  WebView** or as **native Android intents** (send email, open a map).
  Skills load four ways: built-in, community list, URL, or local file
  import. Tool calls surface an approval card before executing.
- **Hard limit from the same sources:** Agent Skills only accepts **Gemma 4**
  models — Gemma 3, Qwen, DeepSeek in the same app are chat-only, locked out
  of agents.
- **Plugs into the design:** this is the same SKILL.md pattern his Muse
  skills already use — a skill authored once could in principle be served
  from his own hub by URL to the phone. But it is driven from the Gallery
  UI, by hand, per conversation. It is **not** a headless/automatable API.
  File under "nice surface," not "automation lane."

### 1.3 The Gallery as an MCP client (the sleeper find of this lane)

- **What it is:** the Gallery app is also an **MCP client**: it fetches a
  server's tool schemas, injects them into the on-device model's prompt,
  routes calls with per-invocation permission prompts (collegica.org,
  above). Announced at I/O 2026 (dev.to, above).
- **Constraints, stated candidly in the sources:** servers must speak
  **Streamable HTTP** (no stdio — a phone can't spawn your subprocess);
  auth is **None or request-header token only — OAuth is WIP**; and the
  phone needs a **publicly routable URL** for the server, so a hub sitting
  on a home LAN is not reachable as-is.
- **Why it matters for him:** this is the one bridge where his *own* Python
  server (an MCP server on the Pi/VM, see Lane 3) becomes a set of tools
  that the Gemma on his phone can call — tool selection happens on-device;
  only the structured call leaves the phone. The reachability constraint
  maps exactly onto his fleet-mesh design: the Tailscale/WireGuard overlay
  in `ANSWERING-LUM.md` is what would give the phone a route to the hub.
- **Plugs into the design:** hub exposes MCP over Streamable HTTP inside
  the mesh → phone's Baby Lum gains hub tools (PBX status, call logs,
  canon lookups) without any app of his being written.

### 1.4 FunctionGemma 270M — the tool-calling specialist

- **What it is:** a 270M-parameter model based on Gemma 3 270M, specialized
  to map natural language to structured function calls — "a phone-shaped
  trick: a 270M model that only calls tools" (collegica.org). Fine-tuned,
  it goes from 58% → 85% on Google's Mobile Actions benchmark and runs at
  ~142 tokens/sec on a Pixel 7 Pro CPU (same source — Google's numbers,
  not independently verified here).
- **In the Gallery:** the **Mobile Actions** tile (offline device controls)
  and **Tiny Garden** mini-game are both powered by fine-tunes of it (Play
  Store listing).
- **Why it fits:** this is the realistic shape of a "mini agent" on a
  phone — not a chatbot, a *router*: hear intent, emit one structured
  call, done. Sized for any modern phone, sips battery, works offline.
- **License/cost:** free download via the Gallery/HF; FunctionGemma is a
  Gemma-3 derivative — check its model card terms before redistributing
  anything built on it. (Gemma 4 proper moved to Apache-2.0 per
  https://zhichai.net/en/topic/177619048 — do not assume the same terms
  carry to the Gemma-3-based specialist.)
- **Plugs into the design:** the pattern to copy for fleet nodes — a tiny
  caller-of-tools on each device, the thinking done at the hub.

### 1.5 LiteRT-LM — the actual developer surface (and it speaks Python)

- **What it is:** "the production-ready orchestration layer to run LLMs
  with LiteRT" — Google's LLM runtime: one `.litertlm` file per model,
  engines for Android, iOS, web, desktop, and Raspberry Pi; runs Gemma,
  Llama, Phi-4, Qwen and more; supports tool use and multimodal embeddings
  for on-device RAG (https://developers.google.com/edge/litert-lm/overview ;
  collegica.org).
- **The Python API is real and current:** `pip install litert-lm-api`
  (v0.21.0, Dec 17 2026), Python 3.11+, wheels for Linux x86_64 **and
  ARM64**, macOS, Windows, and **Android** (PyPI:
  https://pypi.org/project/litert-lm-api/). The API has an `Engine`, and a
  documented **"Defining and Using Tools"** section — you define Python
  functions as tools and the on-device model calls them
  (https://developers.google.com/edge/litert-lm/python). GPU and NPU
  acceleration supported (Qualcomm NPU needs the separate
  `ai-edge-litert-sdk-qualcomm` package).
- **Sizing (Google's published table, same docs page):** Gemma-4-E2B
  (2.58 GB) on a Samsung S26 Ultra CPU: ~557 tok/s prefill, ~47 tok/s
  decode, 1.8 s to first token. E4B (3.65 GB): ~18–22 tok/s decode —
  usable, not snappy. His phone is a tier below the S26 Ultra; expect
  E2B-class to be the comfortable ceiling and FunctionGemma-class to be
  instant.
- **License/cost:** open source, `google-ai-edge/LiteRT-LM` on GitHub;
  free. (Repo license not re-verified line-by-line in this run — check
  the LICENSE file before forking, per his fork-winners doctrine.)
- **Plugs into the design:** **this is the bridge piece.** The same
  runtime that powers the Gallery on his phone runs from Python on the
  Pi and the Ubuntu VMs. One model file, one API, every tier of the
  fleet: FunctionGemma-class routers on phones, Gemma E2B on the Pi,
  bigger Gemma on the VMs — all driven by his Python automation, all
  offline-capable.

### 1.6 MediaPipe LLM Inference API + MediaPipe Tasks (Python)

- **What it is:** the older sibling API. The MediaPipe LLM Inference task
  (`mp.tasks.python.text.LlmInference`) runs quantized LLMs on-device and
  exists in the Python package; the broader MediaPipe Tasks suite offers
  22–23 prebuilt vision/text/audio/retrieval tasks with one API shape
  across Web, Android, iOS, **Python**, and Flutter
  (https://developers.google.com/edge/mediapipe/solutions/agents ;
  https://developers.google.com/edge/mediapipe/solutions).
- **Python specifics from the sources:** the PyPI `mediapipe` wheel covers
  Linux x86_64 and aarch64, "including 64-bit Raspberry Pi OS on
  Raspberry Pi 5 or newer from the prebuilt PyPI wheel" (agents skill
  card, first source). A course teardown adds honest caveats for the LLM
  task in Python: `generate_response()` is blocking (no built-in
  streaming), and CPU-only small devices need care with RAM
  (https://theneuralbase.com/mediapipe/learn/advanced/on-device-llm-with-mediapipe/).
- **Status honesty:** Google's own 2024 launch post called the Android
  LLM Inference API "experimental and research use only"
  (https://developers.googleblog.com/en/large-language-models-on-device-with-mediapipe-and-tensorflow-lite/).
  LiteRT-LM is positioned as the production successor — prefer it for
  new LLM work; MediaPipe Tasks remains the pragmatic pick for its
  non-LLM tasks (embeddings, audio classification, etc.) and for Pi 5
  Python wheels today.
- **Plugs into the design:** EmbeddingGemma-class retrieval tasks are
  the on-device RAG half (semantic search over local canon/transcripts);
  the LLM half belongs to LiteRT-LM.

---

---

## Lane 2 — Python AI automation for this stack: VoIP, network, declarative config

### 2.1 baresip-python + baresip-mcp (Daily) — a Python SIP endpoint, and a phone line for agents

- **What it is:** a pip-installable SIP stack for Python built on baresip —
  registration, inbound/outbound calls, programmatic PCM audio and VP8
  video, DTMF, transfer — with an **asyncio-native API**. The wheels
  statically bundle libre/libbaresip: "`pip install baresip-python` is
  the whole install, with no separate baresip, no system SIP stack and no
  compiler." Linux x86_64/aarch64 and macOS; Windows via WSL2 only. It is
  "the SIP stack behind Pipecat's SIP transport" (PyPI:
  https://pypi.org/project/baresip-python/0.8.4/).
- **License/cost:** BSD-2-Clause (bundled baresip/libre BSD-3); free.
  Current release v0.8.4 — **0.x caveat stated by the project itself:** a
  minor bump may break the API, breaks called out in the changelog.
- **The agent kicker:** the same repo ships **baresip-mcp**, "an MCP
  server, built on baresip-python" that gives an AI assistant "a phone
  line for your AI assistant: real SIP calls to test voice apps, IVRs and
  SIP trunks" (https://ai.tn/mcp/io-github-daily-co--baresip-mcp). The
  repo also carries an agent skill for writing baresip-python code.
- **Alternatives from the project's own comparison table (same PyPI page):**
  PJSUA2/pjproject — broadest features, 20+ years, but no official wheel
  (build pjproject with SWIG) and GPL-2.0-or-later/commercial licensing;
  pyVoIP — pure Python, easy to read, GPL-3.0, thread-based; PySIP —
  pure-Python asyncio with ready-made IVR helpers (speech, DTMF gather,
  answering-machine detection), MIT.
- **Plugs into the design:** two seats. (a) The Pi's SIP daemon in
  Rung 1/Rung 2 can be *this* — a Python process that registers to the
  Linphone account and hands PCM to the brain, no Asterisk required for
  the answering seat. (b) baresip-mcp turns "make a test call" into a
  tool any MCP-capable agent can call — including, via Lane 1.3, the
  phone. BSD licensing keeps it clean next to his commercial lanes,
  unlike the GPL options.

### 2.2 Pipecat (pipecat-ai) — the voice-agent pipeline framework

- **What it is:** an open-source Python framework for real-time voice and
  multimodal agents, maintained by Daily and the community
  (`pipecat-ai/pipecat`, ~17.8k stars, **BSD-2-Clause**, v1.19.0 released
  Dec 18, 2026 — actively maintained). Agents are pipelines of frame
  processors: transport → STT → context → LLM → TTS → transport, with
  multi-agent handoffs, parallel fan-out, and sidecar workers
  (https://github.com/pipecat-ai/pipecat ;
  https://followagents.com/en/agents/pipecat).
- **Telephony:** transports/serializers for Twilio, Telnyx, Plivo,
  Exotel, Vonage, Genesys, **Asterisk and FreeSWITCH**, plus Daily
  PSTN/SIP and plain WebSocket/WebRTC
  (http://dev.to/shubhampalriwala/pipecat-vs-livekit-agents-2026-architecture-latency-telephony-and-production-readiness-5hmf).
  Service integrations include Whisper/AssemblyAI STT, Piper TTS, and
  Ollama among 200+ providers — i.e., a fully self-hosted speech loop is
  composable from open parts (https://ossaihub.com/tool/pipecat/).
- **Limits from the sources:** Python 3.11–3.14 only (3.15 blocked on
  onnxruntime wheels); the framework is free self-hosted, but
  *production telephony through carriers and hosted speech APIs costs
  money* — his design avoids that by keeping the line on Linphone/SIP
  and the models local.
- **Plugs into the design:** this is the strongest off-the-shelf engine
  for Answering Lum Rung 2 — the greeting/transcribe/converse loop in
  the design doc is literally a Pipecat pipeline shape. It can front his
  own Asterisk/FreeSWITCH rather than replace them.

### 2.3 Asterisk from Python — ARI/AMI client reality check

Asterisk is in the design; its Python client landscape is a minefield,
so here it is mapped (sources:
https://github.com/whereiskurt/klanker-voice/blob/HEAD/.planning/phases/11-voip-ms-telephony-local-asterisk-edge/11-RESEARCH.md ;
https://docs.asterisk.org/Configuration/Interfaces/Asterisk-Manager-Interface-AMI/AMI-Libraries-and-Frameworks/ ;
https://celloip.com/blog/asterisk-agi-vs-ari/):

- **ari-py** (`asterisk/ari-py`) — the official Digium ARI client, but
  synchronous (built on requests + swagger-py) and effectively legacy;
  a 2024 Asterisk community thread reports it unmaintained and
  Python-3-incompatible in practice. **Do not build new work on it.**
- **asyncari** — async ARI (anyio/httpx), PyPI 0.20.6 (May 2025), small
  but the most current pure-ARI option per the klanker-voice research.
- **aioari** — asyncio clone of ari-py, BSD-3-Clause; old (PyPI page
  shows its lineage from 2016–2018) — verify before trusting.
- **panoramisk** (`gawel/panoramisk`) — asyncio **AMI** (Manager
  Interface) + FastAGI client, ~160 stars, last PyPI 1.4 (2021), repo
  pushed 2024. AMI is management/origination/monitoring, *not* in-call
  media control — useful for "originate a call, watch channel state,"
  useless for the conversation itself. Protocol confusion (AMI vs ARI)
  is the classic trap here; the sources are explicit about it.
- **StarPy** (`asterisk/starpy`) — AMI/FastAGI on Twisted, listed in
  Asterisk's own docs; mature but Twisted-shaped.
- **pyst2** — AMI/AGI, thread-based.
- **seaskirt** — newer entry surfaced in the Asterisk community thread:
  claims AMI + AGI + ARI with asyncio and TLS in one library. Young;
  listed here as one to watch, not yet a foundation stone.
- **The pattern serious projects land on** (klanker-voice research,
  above): skip the client libraries and drive ARI directly over
  `aiohttp` — REST + the events WebSocket — because ARI is just HTTP+WS.
  For a Python-administered stack with an LLM writing the glue, that is
  a legitimate, honest option.
- **Plugs into the design:** AMI (panoramisk) for PBX housekeeping —
  originate, reload, watch registrations — and ARI (asyncari or raw
  aiohttp) if/when call control moves into Python. MariaDB admin stays
  Python per his law; these are the PBX-side equivalents.

### 2.4 Kamailio KEMI — SIP routing logic written in Python

- **What it is:** Kamailio (named in the design doc as the Open VoIP
  bench) can run its SIP routing logic in Python 3 via the
  **app_python3** module and the KEMI framework: your Python class's
  `ksr_request_route()` executes on every SIP request, with the full
  KSR API into the SIP message. Scripts **reload at runtime via RPC
  (`app_python.reload`) without restarting Kamailio**
  (https://www.kamailio.org/docs/tutorials/stable/kamailio-kemi-framework/kemi/ ;
  https://www.kamailio.org/docs/modules/5.6.x/modules/app_python3.html).
- **License/cost:** Kamailio is open source and free (project license
  not re-verified in this run — check the repo before forking).
- **Plugs into the design:** this is where "AI tunes the phone system"
  stops being a slogan: routing policy (which door a call hits, Film vs
  Studios greeting, failover between VM-A/VM-B) becomes Python files
  under version control — generatable, reviewable, reloadable live.
  Fits the manifest-pass doctrine: one pass re-tunes the routing.

### 2.5 NAPALM + Netmiko + Nornir — the network-automation trio

- **NAPALM** — vendor-neutral Python API: structured getters
  (`get_facts()`, `get_interfaces()`, `get_bgp_neighbors()`…) and a
  transactional config workflow — `load_merge_candidate()` /
  `load_replace_candidate()`, `compare_config()` (diff before commit),
  `commit_config()` / `rollback()`, optional timed auto-revert on
  supported platforms. Core drivers: IOS, IOS-XR, NX-OS, EOS, Junos
  (https://relayrack1.com/napalm-explained-vendor-neutral-automation-with-safe-changes/ ;
  https://michealgarner.co.uk/blog/napalm-vs-netmiko-vendor-agnostic-config-vs-raw-cli-and-when-you-want-both/).
- **Netmiko** — the SSH layer underneath: `send_config_set()` and
  friends across a wide platform list; unstructured text in/out, no
  diff/commit concept (same sources).
- **Nornir** — the inventory + parallel task runner that drives
  Netmiko/NAPALM across a fleet (https://techknowledgehub.org/automating-network-devices-routers-switches-using-python/).
- **License/cost:** all open source and free; exact licenses not
  re-verified in this run.
- **Honest fit note:** his "network devices" are Ubuntu VMs and a Pi,
  not Cisco/Juniper iron — NAPALM's drivers don't target Linux hosts.
  What transfers is the **pattern**, and it's already his doctrine:
  candidate config → diff → commit-or-discard → rollback. Nornir's
  inventory model is also the right shape for "same change, three
  cloned VMs" if the fleet ever grows real network gear (an OpenWrt
  router, per the design doc, is where Netmiko-class tooling would
  actually bite).
- **Plugs into the design:** adopt the pattern for Netplan changes
  (next item); keep the trio on the shelf for the router layer.

### 2.6 python3-netplan (libnetplan bindings) — the validation half of the Net Plan

- **What it is:** since Netplan 0.107, Canonical ships **CFFI-based
  Python bindings over libnetplan** in the `python3-netplan` package:
  `Parser` loads the full YAML hierarchy, `State.import_parser_results()`
  validates it, and parse failures raise `NetplanParserException` with
  **filename, line, and column**
  (https://discourse.ubuntu.com/t/blog-netplan-developer-diaries/35932/6 ;
  https://blog.slyon.de/category/dists/page/2/). Netplan's own CLI is
  built on the same bindings (Debian sources, netplan.io 1.1.2
  `configmanager.py`).
- **Warning from the same research:** the unrelated PyPI package named
  `netplan` (and its `netplan-ebs` fork) is a stale 2018-era parser —
  **not** this. The real bindings come from the OS package
  `python3-netplan`, not pip.
- **Plugs into the design:** this closes the AI-config loop safely.
  LLM (or Lum) drafts netplan YAML to canon → `python3-netplan`
  validates with precise error locations → fix → only then
  `netplan apply`. It is the concrete mechanism behind the design
  doc's "fill it out to Canon" step and the NAPALM-style
  candidate/compare/commit discipline, for the declarative system he
  actually runs. An LLM generating YAML *without* a validator in the
  loop is the hype version; with libnetplan in the loop it's a tool.

---

---

## Lane 3 — The mini agent mesh: small agents at the edge, orchestration at the hub

His fleet design (design doc): phones/tablets/Pi as nodes, small models at
the edge, the thinking and the manifest at the hub. Here is what actually
exists to build that with, sized honestly.

### 3.1 MCP — Model Context Protocol (the tool bus)

- **What it is:** the open standard for agent↔tool wiring: a server
  exposes **tools, resources, and prompts**; any MCP host discovers and
  calls them over JSON-RPC (stdio for local subprocesses, **Streamable
  HTTP** for remote servers). Created by Anthropic (Nov 2024), now
  governed alongside A2A at the Agentic AI Foundation
  (https://py.sdk.modelcontextprotocol.io/ ;
  https://janaka.me/blog/posts/mcp-agent-integration.html).
- **Python SDK:** official, very widely used ("averages more than 10
  million downloads a day"; used by the Claude Agent SDK, FastMCP,
  Google ADK, OpenAI Agents SDK, Strands). A server is a decorated
  Python function — schemas generated from type hints. Python 3.11+
  for the current SDK line. Note the version trap from the sources:
  SDK v2 renamed the server class (`FastMCP` → `MCPServer`) — pin your
  version (https://nitinksingh.com/ai-resources/ai-dev-tools/mcp/).
- **License/cost:** open standard + open-source SDKs, free.
- **Plugs into the design:** MCP is the mesh's *nervous system*. Every
  capability in the stack becomes a tool on a Python MCP server at the
  hub: PBX status (via panoramisk/AMI), MariaDB lookups (pointers +
  sigHex only, per his law), netplan validation (Lane 2.6), baresip
  test calls (Lane 2.1's baresip-mcp already exists), canon reads.
  Then *every* agent surface can use them — Muse at the top, and via
  Lane 1.3 even the phone's on-device Gemma. One tool written once,
  callable from every seat. This is the concrete form of his
  JSON + Base64 manifest pass: agents re-tuned by re-pointing them at
  the same tool bus.

### 3.2 A2A — Agent2Agent protocol (the agent↔agent bus, later)

- **What it is:** the complement to MCP — where MCP wires agent→tool,
  A2A wires agent→agent: discovery via **Agent Cards** (JSON at a
  well-known URL), task delegation over JSON-RPC/gRPC/HTTP, agents
  staying opaque to each other. Launched by Google (Apr 2025), donated
  to the Linux Foundation (Jun 2025), **v1.0.0 stable Mar 12, 2026**,
  Apache-2.0, SDKs in five languages including Python, now at the
  Agentic AI Foundation next to MCP
  (https://www.linuxfoundation.org/press/linux-foundation-launches-the-agent2agent-protocol-project-to-enable-secure-intelligent-communication-between-ai-agents ;
  https://runtruffle.com/glossary/a2a-protocol).
- **Honest sizing:** A2A is enterprise-shaped — built for agents from
  *different vendors/orgs* delegating across trust boundaries. Inside
  one man's fleet, where one hub orchestrates his own nodes, MCP +
  plain HTTP/queues does the job with less ceremony. A2A earns its
  place if/when his agents start delegating to *outside* agents (a
  collaborator's studio agent, a service's agent) — the Agent Card is
  a genuinely good fit for his FQDN-identity doctrine: each business
  identity publishing its own card on its own domain.
- **Plugs into the design:** park it as the Phase-2 interop layer.
  Know it exists; don't build on it yet.

### 3.3 smolagents (Hugging Face) — the mini-agent worker library

- **What it is:** HF's barebones Python agent library — the agent loop
  in ~1,000 lines. Its `CodeAgent` writes its actions as **Python code**
  (HF reports ~30% fewer steps than JSON tool-calling), plus a classic
  `ToolCallingAgent`. **Model-agnostic:** HF Inference, LiteLLM
  (100+ providers), local `transformers`, or **Ollama**. Tools can come
  from **any MCP server**, LangChain, or a Hub Space. Apache-2.0,
  ~29k stars, v1.26.x current
  (https://github.com/huggingface/smolagents ;
  https://huggingface.co/docs/smolagents/v1.21.0/index).
- **Why it fits him specifically:** his doctrine is "Python-mutated
  admin" and "agents that think in code" is the same instinct — a
  CodeAgent's action trace *is* a Python script you can read, diff,
  and keep. A worker on the Pi running smolagents against a local
  Ollama/LiteRT-LM model, with tools pointed at the hub's MCP servers,
  is the smallest honest unit of his mesh.
- **Sizing honesty:** the library is tiny; the *model* is the weight.
  On a Pi that means small local models (1–4B class) for narrow jobs —
  triage, summarise, route — with hard jobs escalated to the hub/VMs.
  CodeAgent executing model-written code demands a sandbox on any
  node that matters; the sources note remote executors exist for this
  reason. Do not run unsandboxed code-agents against the PBX.
- **Plugs into the design:** the worker tier. Hub (Muse + manifest)
  → smolagents workers on Pi/VMs → MCP tools → the stack.

### 3.4 The edge brains, sized (what runs where)

| Tier | Runtime (from Lane 1) | Realistic model class | Jobs it can honestly do |
|---|---|---|---|
| His phone (Galaxy FE-class) | Gallery / LiteRT-LM | FunctionGemma 270M (instant); Gemma-4-E2B (comfortable); E4B (slow) | Intent routing, tool calls, offline Q&A, transcription |
| Raspberry Pi (Canton hub) | LiteRT-LM Python (Linux ARM64 wheels) or MediaPipe Tasks Python (Pi 5 wheel) | Gemma E2B-class; small Ollama models via smolagents | Call greeting/triage brain, transcript summaries, mesh node reports |
| Ubuntu VMs (Oracle free tier) | LiteRT-LM Python (Linux) / Ollama / transformers | E4B-class and up, still modest — free-tier VMs are CPU-thin | Batch work: nightly summaries, config drafting, validation loops |

- The pattern that makes the mesh real instead of a demo: **edge
  models route and sense; the hub reasons.** FunctionGemma's whole
  existence (Lane 1.4) is Google conceding this shape. His cast
  structure already mirrors it — Baby Lums at the edge, Lum at the
  switchboard.
- **Heavier frameworks, placed honestly:** LangGraph and CrewAI are
  named in the A2A ecosystem as agent frameworks, but they are
  hub/server-class orchestration, not edge runtimes — candidates for
  the VM tier if the mesh outgrows smolagents + MCP, not for phones
  or the Pi's front line.

---

## Honest gaps — hype vs real, gates, and what needs his hand

1. **The Gallery is not automatable.** No API, no headless mode, no
   `import`. Its Agent Skills and MCP client are operated from its UI.
   Anything in a pitch that says "automate Edge Gallery" is selling
   the demo as a dependency. The automatable surface is LiteRT-LM /
   MediaPipe *underneath* it. (Lane 1.1–1.2.)
2. **Gallery MCP has three real teeth:** Streamable HTTP only, no
   OAuth yet (header token at best), and the server needs a publicly
   routable URL. A Pi on his home LAN does not qualify until the mesh
   overlay (Tailscale/WireGuard class, already in his design) gives
   the phone a route — and exposing an MCP server beyond the mesh
   without auth would be against his own by-the-book law. Treat phone→
   hub MCP as *mesh-internal only*.
3. **Agent Skills are Gemma-4-only** in the Gallery today; the other
   models already on his phone can't use them. And per one hands-on
   deep-dive, GPU acceleration on Samsung hardware was unstable in
   testing (CPU stable, slower) — benchmark on *his* phone before
   promising speeds. (Sources in Lane 1.)
4. **Asterisk's Python clients are the weakest shelf in this report.**
   The official one is legacy; the async ones are small-community.
   Budget for the raw-aiohttp ARI pattern or AMI-only ambitions.
   Anyone claiming a polished, dominant Python ARI library is
   overselling.
5. **Pipecat is real and maintained, but its showcase paths run on
   paid carriers/speech APIs.** His design (own SIP line, local
   models) is the free path through it — composable, but it's the
   road less documented; expect the Twilio-shaped examples to
   outnumber the self-hosted ones.
6. **Free-tier VM reality:** the Oracle free VMs are CPU-thin. The
   mesh design survives this *because* the heavy reasoning already
   lives with Muse at the top; don't plan on VM-local models doing
   Rung-2 conversation alone at quality. Pi + phone + hub is the
   honest triangle.
7. **Model licenses are per-model, not per-runtime.** Gemma 4 is
   Apache-2.0 per Google sources; Gemma-3-derived specialists
   (FunctionGemma) carry their own card terms; HF downloads gate on
   license acknowledgment with *his* account. Fork/download decisions
   stay his Crown, per doctrine.
8. **Nothing here removes the two standing gates** from the design
   doc: the Linphone password card (the live line) and the Oracle
   console paste (the grown-up backbone). This research is the
   automation layer that lands *on* those rails once they open; the
   Pi-first path needs neither gate to start.

---

## Ranked top 5 — grab first

1. **LiteRT-LM Python API** (`pip install litert-lm-api`,
   `google-ai-edge/LiteRT-LM`) — the bridge piece: the same runtime
   as the Gallery on his phone, callable from Python on Pi, VMs, and
   Android, with native tool use. One model format across the whole
   fleet. *Grab: pip package now; fork the repo when the first
   Baby-Lum worker is written.*
2. **Pipecat** (`pipecat-ai/pipecat`, BSD-2) — the Answering Lum
   conversation engine: STT→LLM→TTS pipelines with Asterisk/
   FreeSWITCH/SIP transports and multi-agent handoffs, actively
   maintained (v1.19.0, Dec 2026). Rung 2 is a Pipecat-shaped hole.
3. **baresip-python + baresip-mcp** (Daily, BSD-2) — a complete
   Python SIP endpoint for the Pi with zero system stack to install,
   plus an MCP server that hands any agent a real phone line. The
   smallest path from "design doc" to "the phone actually rang."
4. **MCP Python SDK** (`mcp` package, official) — the fleet's tool
   bus. Wrap the PBX, the MariaDB pointers, the netplan validator,
   and canon as tools once; every agent seat — Muse, smolagents
   workers, even the phone's Gemma via the Gallery client — calls
   the same set. Pin the SDK version (v2 renamed the server class).
5. **python3-netplan (libnetplan Python bindings)** — the safety
   half of the Net Plan: programmatic parse + validation of canon
   YAML with line/column errors, so AI-drafted network config is
   machine-checked before `netplan apply`. OS package, not pip —
   and not the stale PyPI namesake.

**Immediate next grabs (the bench):** smolagents (worker tier,
Lane 3.3) · panoramisk (AMI housekeeping) + asyncari or raw-aiohttp
ARI (Lane 2.3) · Kamailio app_python3/KEMI when the SIP-routing
tier is built (Lane 2.4) · NAPALM-pattern discipline for all config
changes (Lane 2.5) · A2A parked for Phase-2 interop (Lane 3.2).

---

*Sources: all URLs inline, consulted Dec 27, 2026. Research only —
nothing installed, forked, or signed up for in this run.*
