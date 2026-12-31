# The Plugin System — the witching hour's spine

*Wed Dec 30, 2026. Built from the ground up on the proven manifest
pass, at Geoffrey's definition: "a plug in system with AI JSON base 64
logic, SQL, Python, JavaScript as well as enterprise approach to
swapping AI manifests." Modules: [`plugin_system.py`](plugin_system.py)
+ [`plugin_system.js`](plugin_system.js), riding on
[`manifest_pass.py`](manifest_pass.py) + [`manifest_pass.js`](manifest_pass.js).
Tests: `test_plugin_system.py` (14/14), `test_cross_impl.py` (5/5),
`test_manifest_pass.py` (6/6), `test_plugin_classes.js` (5/5) — run
all four with `npm test`.*

## The four layers, in plain terms

**1. The pass (how seats talk).** Any seat handing work to any other
seat sends a *manifest*: a small JSON object (schema `luhm.manifest/1`),
carried as standard Base64 of its canonical encoding, digest-verified
on receipt, aligned to SQL by pointers + sigHex only. That layer was
already built and proven; the plugin system does not touch it — it
builds on it. (Full contract: [MANIFEST-PASS.md](MANIFEST-PASS.md).)

**2. The plugin manifest (how a thing declares itself).** Everything
the mesh loads as a unit — a sealed widget toy, a lane service, a bot,
a generation step — carries a *plugin manifest* (schema
`luhm.plugin/1`): its id, name, owning seat, kind (`widget`, `service`,
`bot`, `generation`), semver version, Python and/or JavaScript entry
points (lane references, never payloads), its capabilities, and its
**SoT pointer + sigHex** — the ECDSA receipt the SQL source of truth
holds for it. The field set is strict: an unknown field, a bad kind, a
bad version, a malformed receipt, or a digest that doesn't match the
bytes each reject the manifest whole. Fail closed, always.

**3. The registry (SQL is the authority).** Plugin manifests are
registered in the SQL source of truth (`luhm-dev/luhm-sot.db`) through
`luhm_admin.py register-hex` — the only write path — as pointer +
sigHex + one-line summary, never a payload, never a secret. Each
registration is an ECDSA-signed candidate-state statement (Tier-3 SHA
key, P-521/SHA-512; statements and signatures live in
`~/workspace/luhm-dev/plugin-system-2026-12-30-sigs/`). A local index,
[`plugins/registry.json`](plugins/registry.json), mirrors what the SoT
holds so a node can check a plugin fast; the index is a cache of the
authority, never a second authority. (One shaping note: the
hexRegistry `kind` column only allows ECDSA_RECEIPT / SSL_CERT /
FIRMWARE_DRIVER / OTHER, so plugin receipts register as OTHER with the
pointer naming them as plugin manifests.)

**4. The swap (how seats hand plugins to each other).** When seat A
gives a plugin to seat B, A sends a *swap package*: a pass envelope
(task: `plugin swap: <id>@<version>`, with a payload ref naming the
plugin and carrying its digest) plus the plugin manifest itself, both
on the Base64 wire. B accepts only if **all** of these hold, in order:

1. the envelope decodes and its digest verifies;
2. the plugin manifest decodes, validates, and its digest verifies;
3. the envelope vouches for exactly these plugin bytes (id + digest);
4. the plugin's sigHex is present in the SoT under a pointer that
   names this plugin — authority comes from SQL, never from the wire;
5. the version is not a downgrade against the registry.

Every attempt — accept or reject — writes one line to the swap audit
log (sender, receiver, plugin, version, digest, verdict, reason). On
the node the log lives in run space under the lane TTL law
(`deploy/ONE-LANE-RUNBOOK.md`). Acceptance is the Python authority's
job, next to the registry; the JavaScript layer declares, encodes,
decodes, and verifies digests, but does not accept swaps.

## The JavaScript counterpart

`manifest_pass.js` and `plugin_system.js` are Node, standard library
only, and speak the identical wire: a manifest encoded by JavaScript
is **byte-identical** to the same manifest encoded by Python, and each
implementation decodes and verifies the other's output (proven both
directions, both manifest kinds, in `test_cross_impl.py` — including
tamper rejection across the boundary). The widget servlet layer can
therefore declare and carry plugins in the same contract the Python
authority enforces, with no translation dialect.

## Library alignment (Dec 30, 2026)

A canon-alignment pass over this system, the same night it was built.
Canon describes the LuHm-OS JavaScript library's plugin system as a
**plugin class + variable system** — the mutated jQuery pattern:
plugins are *classes* registered on the library, and a class declares
its *variables* once. The first build's JS was a flat function module
that only gestured at that pattern. It is aligned now:

- **`plugin_system.js` carries the class layer.** `LuhmPlugin` is the
  base class; `LuhmPlugin.define(variables)` returns a plugin class
  whose declared variables are the manifest fields (`id`, `name`,
  `seat`, `kind`, `version`, `entry_points`, `capabilities`, `sot`);
  `LuhmPluginRegistry` is the library's registry of plugin classes,
  and `fromManifest` registers a class from any validated manifest —
  all six registry plugins register as classes this way. Instances
  are constructed with overrides merged over the class's declared
  variables (the jQuery defaults pattern; variables are units,
  replaced whole, cloned per instance). The wire core is untouched:
  an instance encodes through `encodePlugin`, and the full battery
  re-ran green after the refactor — manifest 6/6, plugin 14/14,
  cross-implementation 5/5 with wires still byte-identical, plus the
  new class-layer test (`test_plugin_classes.js`, 5/5).
- **The npm surface matches.** `package.json` now declares `main`
  and `exports` (`.` → the plugin system, `./manifest-pass`,
  `./plugin-system`), so the package resolves the way canon says the
  library is consumed, and `npm test` runs all four suites.
- **Terminology checked, no drift found.** Pass, plugin manifest,
  registry, and swap name the same things in canon, this spec, the
  code, and the term book; nothing was renamed.
- **Registry completeness — a noted gap, deliberately not a schema
  change.** The six manifests carry no explicit class-name or
  variables fields on the wire. Canon locates the class/variable
  system in the *library layer*, so the class identity is a
  deterministic derivation from the manifest there (class name from
  the plugin id — `dice-3d` → `Dice3dPlugin`; declared variables =
  the manifest fields), and `luhm.plugin/1` is unchanged: extending
  it would alter every manifest's digest and void the six SoT-signed
  registrations for a field the wire never needed. If a future canon
  ruling wants class identity on the wire, that is a `luhm.plugin/2`
  act with re-registration — recorded here as the open gap, dated
  Dec 30, 2026, not silently closed.

## The first registry entries

Registered Dec 30, 2026, generated from their actual files (statement
per plugin signs the SHA-256 of the real artifact bytes):

| Plugin | Kind | Seat | Version | Wraps |
|---|---|---|---|---|
| `dice-3d` | widget | lum | 1.0.0 | `widgets/dice-3d.html` — Boss Dice, the white d20 |
| `task-list` | widget | lum | 1.0.0 | `widgets/task-list.html` — the handwritten sheet |
| `task-list-mini` | widget | lum | 1.0.0 | `widgets/task-list-mini.html` — the glance variant |
| `mirror-stream` | service | local-ai | 0.2.0 | `mirror/service/stream_server.py` — the custom stream |
| `generation-dispatcher` | generation | local-ai | 0.2.0 | `mirror/generation/comfyui/dispatcher/dispatch.py` |
| `readback-sidecar` | service | lum | 1.0.0 | `mirror/plugins/readback_sidecar.py` — the read-back voice note (below) |

(Node-service versions are their package home's version — the mirror
package, `@luhm/mirror-tools` 0.2.0; the toys are at their first sealed
version.) Regenerate or extend the registry with
`python3 plugins/build_registry.py`.

## The read-back sidecar

Registered Dec 30, 2026 as the sixth plugin (`readback-sidecar`,
service, seat **lum**, v1.0.0) — the Blue Mage absorption of the
read-back spell the Professor cast that night: a 4-minute-21-second
voice note of his own notes, synthesized from a speaker-labeled
script through the tts CLI. The sidecar
([`plugins/readback_sidecar.py`](plugins/readback_sidecar.py), stdlib
only) takes chat text — or a ready script file — chunks it into
speaker turns sized under the synthesizer's chunk limit, renders
through `tts synthesize-script` with the default (speaking) voice to
a uniquely named MP3, and returns the artifact path with its byte
count and duration. A `--dry-run` mode prints the chunking without
synthesizing, so the shape is checkable before a render is spent.
Its registry identity is the same shape as every plugin's: a Tier-3
signed candidate-state statement over the SHA-256 of the module's own
bytes, pointer + sigHex in the SoT (hexRegistry, kind OTHER per the
column's constraint), manifest at
`plugins/readback-sidecar.plugin.json`, index entry in
`plugins/registry.json`.

The honest platform note, stated once and plainly: **inside our own
shell surfaces, autoplay is our design choice** — the LuHm Shell can
start a voice note the moment it lands, because the surface is ours.
**Inside the Muse app, an attached voice note still starts on the
listener's tap.** That is the host app's playback gesture, and no
sidecar, plugin, or manifest can override it from inside a chat. The
sidecar's job is to make the note — instantly, in the right voice,
every time the Professor asks for a read-back — not to reach through
a surface it doesn't own.

## The substrate it rides on

The stack the Professor named for this system, and how the pieces
above sit on it:

- **JavaScript library:** a jQuery-based **LuHm-OS JavaScript library**
  (our mutated JS library) plus a **CDN JavaScript library served on
  Cloudflare**. The JS counterparts here are written to that pattern:
  plain, dependency-free modules that load as CommonJS under npm *and*
  as browser globals (`window.LuhmManifestPass`, `window.LuhmPluginSystem`)
  under a CDN-style script tag, so they can be folded into the LuHm-OS
  library and served from the CDN shelf without a build step. Digest
  work runs on node:crypto; a bare browser defers verification to the
  node servlet layer, because the pass is a synchronous contract and
  SubtleCrypto is async-only.
- **Operating system: Ubuntu 26 LTS on both stacks** — the Oracle VM
  stack and the GitHub workspace stack are Ubuntu 26 LTS aligned and
  cloned as a pair: the VM is a clone of the GitHub workspace stack
  (the service-mirror canon), so the pair never drifts in kind.
- **Client layer: CSS, HTML5, JavaScript, WebGPU.** The sealed toys
  are the HTML5 face. **CSS parallax** is a named house technique —
  the Lum Hangout's layered-parallax trick is its reference build.
  The live layer aligns fully to **NPM JavaScript + WebGPU**, and
  **live 3D is the WebGPU lane's purpose**: its asset feed is the
  **Destiny Child mutation pipeline** (canon donor law — the Destiny
  Child Drive vault is the donor source; assets are mutated, never
  used raw as final).
- **Web server: NGINX, and only NGINX** — the encapsulated web server
  (the Professor's stack-completion correction, Dec 30, 2026): it
  serves the static FQDN showcase itself and reverse-proxies the
  mirror stream and every lane surface (`deploy/nginx-lane.conf.template`,
  primary; the Caddy template is retained as the documented
  alternative). **Certbot signs off at NGINX** — Let's Encrypt only.
- **Backend: Python + NPM** — Python is the authority (registry,
  swaps, the stream, the dispatcher); this package's `package.json`
  is the npm home, the test battery runs through it (`npm test`), and
  the enterprise install path runs through it too
  (`npm run deploy:bootstrap` → `deploy/bootstrap-lane.sh`).
- **Strict SQL database: MariaDB** on the node — strict modes,
  loopback-only bind, hardened as its own sealed step by the
  community DevSec hardening role taken from our fork
  (`deploy/install-mariadb.sh`, `deploy/mysql-hardening-playbook.yml`).
  The plugin registry's authority remains the SoT exactly as built
  above; MariaDB is the lane services' strict SQL store beside it.
- **Package home:** **a Space holds the NPM files** — the npm package
  for the widget system lives in its Space, the sanest shelf for it.
- **Encapsulation:** **Gradle** on the APK side (the LuHm Shell /
  Toy Box packaging route) and **uv** on the Python side — a plugin's
  Python entry point ships as a uv-packaged unit, its widget face as
  part of the Gradle-built shell.
- **Storage:** everything is stored on **Google Drive**, the file
  server feeding the workspace; Git is the control plane over it.
- **Distribution — the auto-install fast path:** a plugin travels
  **Drive → workspace → widget system**: the manifest and its artifact
  land from the Drive shelf into the GitHub workspace, the manifest is
  registered (or its existing registration verified) in the SoT, and
  the widget system can then load it by manifest — the swap protocol
  above is the same motion between seats. No hand-carried installs:
  if it isn't in the registry, it doesn't load.

### The three-stream refinement (Dec 30, 2026 ~23:57, Professor direction)

His hope, recorded as direction: work **inside the existing
proprietary app shell** through the surfaces it offers — plugins,
Spaces, MCP-style services served from the Oracle VM and the GitHub
workspace — staying aligned to what the platform lets us customize,
and replace **three streams only**:

1. **Image generation** — becomes a Space-hosted console fed by our
   own daemons (the ComfyUI/SwarmUI lane) once the node stands.
2. **Video generation** — becomes a Space-hosted console fed by our
   own video lane, same pattern.
3. **The avatar stream** — replaced at the **input side only**:
   generation happens on our lane and enters the shell through the
   app's allowed customization (the Outfit Mutation Pipeline
   pattern). The editor itself is **not** a swappable part from
   inside the shell, and this note does not pretend otherwise.

Everything else the shell offers stays the shell's. **Kai 9000 is
demoted further by this refinement** — from Plan B to
avoid-if-possible: it is built only if the shell route genuinely
cannot carry the three streams. ("I really don't want to build a
custom Kai 9000 app if we can avoid it." — his words, Dec 30, 2026
~23:57.) The Road's Horizon 10 carries a dated pointer to this
section; the Plan B text there stands as written for its moment.

## What a new plugin does

1. Ship the artifact (toy HTML, service, bot, dispatcher step).
2. Add its row to `plugins/build_registry.py` — facts from its files.
3. Run the builder: statement signed, manifest generated, SoT
   registration made, index regenerated.
4. From then on it can be swapped between seats under the protocol
   above, and the swap audit remembers every hand it passed through.
