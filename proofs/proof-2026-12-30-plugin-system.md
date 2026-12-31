# Proof — the plugin system: manifests, SQL registry, and manifest swapping

*Wed Dec 30, 2026 (run ~22:37–22:50 EST), under final-form authority.
Ordered by the Professor at the witching hour, in his definition:
"a plug in system with AI JSON base 64 logic, SQL, Python, JavaScript
as well as enterprise approach to swapping AI manifests." Built from
the ground up ON the proven spine — the manifest pass
(`mirror/manifest_pass.py`, 6/6), the SQL source of truth
(`luhm_admin.py`), the lane, the sealed widget toys — nothing proven
was rebuilt. A substrate note from the Professor (22:38 EST) was
folded into the spec and the JS modules' shape during the run (see §5).*

## 1. Plugin manifest schema (v1) — strict, fail closed

`mirror/plugin_system.py` defines schema `luhm.plugin/1`: id (kebab
slug), name, owning seat, kind (`widget` / `service` / `bot` /
`generation`), semver version, entry points for Python and/or
JavaScript (lane refs only), capabilities, and the plugin's SoT
pointer + sigHex — sealed by a SHA-256 digest over the canonical body,
the same digest law as the pass. The field set is closed: an unknown
field rejects the manifest, as do a bad kind, a bad semver, empty or
mis-keyed entry points, a malformed sigHex, or a digest that doesn't
match the bytes.

## 2. Registry in SQL — five real plugins, through the tooling only

`mirror/plugins/build_registry.py` generated the first registry from
the plugins' actual files: for each, it hashed the real artifact
bytes, wrote and Tier-3-signed a candidate-state statement (ECDSA
P-521/SHA-512 via openssl; statements + signatures in
`~/workspace/luhm-dev/plugin-system-2026-12-30-sigs/`), built the
plugin manifest carrying the receipt, and registered pointer + sigHex
+ one-line summary via `luhm_admin.py register-hex` — the only write
path used; the DB was never hand-edited. SoT audit after: **PASS**.
hexRegistry: 14 → **19** rows.

| Plugin | Kind | Seat | Ver. | hexKey (first 16) | Artifact SHA-256 (first 16) |
|---|---|---|---|---|---|
| dice-3d | widget | lum | 1.0.0 | 32696fbff4679ffb | cdf413bb9306ee07 |
| task-list | widget | lum | 1.0.0 | 1d9ff5f0c553199b | fac9dc15bd2e70fd |
| task-list-mini | widget | lum | 1.0.0 | 4a52ef77ebe5fce9 | 4654d8bc26cc20ce |
| mirror-stream | service | local-ai | 0.2.0 | aeaebe6b6b2fcca4 | 3e1f047416400282 |
| generation-dispatcher | generation | local-ai | 0.2.0 | ce70642db749434f | 742b12c1cea73948 |

(Node-service versions are their package home's — the mirror package
at 0.2.0; the toys are at their first sealed version, 1.0.0.) The
local index `mirror/plugins/registry.json` mirrors the SoT entries;
the SoT remains the authority.

**Where the existing tooling shaped the extension:** the hexRegistry
`kind` column carries a CHECK constraint (ECDSA_RECEIPT / SSL_CERT /
FIRMWARE_DRIVER / OTHER), so a first registration attempt with kind
PLUGIN_MANIFEST was rejected by the DB itself. Plugin receipts
register as **OTHER**, with the pointer naming them as plugin
manifests — recorded here rather than worked around.

## 3. Manifest swapping — the enterprise approach

`accept_swap` in `plugin_system.py`: a swap package is a pass envelope
(task `plugin swap: <id>@<version>`, payload ref vouching for the
plugin's digest) plus the plugin manifest, both on the Base64 wire.
Acceptance requires, in order: envelope digest verifies → plugin
manifest validates and its digest verifies → the envelope vouches for
exactly these bytes → the plugin's sigHex is present in the SoT
(hexRegistry, read read-only at verification time) under a pointer
naming this plugin → the sigHex matches the registry index → the
version is not a downgrade. Every attempt writes one JSON audit line
(sender, receiver, plugin, version, digest, verdict, reason).

## 4. JavaScript counterpart + cross-implementation proof

`mirror/manifest_pass.js` and `mirror/plugin_system.js` — Node,
standard library only, dependency-free modules in the LuHm-OS
JavaScript library pattern (CommonJS under npm, browser globals under
a CDN-style script tag). The wire is one contract: **a manifest
encoded by JavaScript is byte-identical to the same manifest encoded
by Python**, and each side decodes and verifies the other's output.

Test battery, run live this run (full output in the run log):

- `test_manifest_pass.py` — **PASS (6/6)** (the pre-existing spine, untouched)
- `test_plugin_system.py` — **PASS (14/14)**: schema fail-closed set
  (8), swap ACCEPT against the real registry + real SoT index with its
  audit line, and swap REJECTs for a plugin swapped under another's
  envelope, a sigHex absent from the SoT, a registry sigHex mismatch,
  a downgrade, and a self-swap — each reject with its audit line.
- `test_cross_impl.py` — **PASS (5/5)**: Python→Node and Node→Python
  for both manifest kinds, byte-identical wires, and tamper rejected
  across the boundary in both directions.

All three are wired into the mirror package: `npm test` (plus
`npm run plugin:test` / `npm run cross:test` individually).

## 5. Substrate folded in (Professor's note, 22:38 EST)

Per his substrate note: the spec ([`mirror/PLUGIN-SYSTEM.md`](../mirror/PLUGIN-SYSTEM.md))
gains a substrate section naming the stack — the jQuery-based LuHm-OS
JavaScript library plus the Cloudflare-served CDN library (the JS
modules are shaped for exactly that library pattern), HTML5 + NGINX
custom little server apps, the Python + NPM backend, a Space holding
the NPM files, Gradle (APK side) and uv (Python side) encapsulation,
Google Drive as the file server feeding the workspace, and the
**auto-install fast path (Drive → workspace → widget system)** as the
plugins' distribution route. The tested core — schema, swap,
cross-implementation contract — was not changed for it; the alignment
is in the spec and in the modules' loadable shape.

## 6. Honest limits

- Swap acceptance lives in the Python authority; the JS layer
  deliberately does not accept swaps (declaration and carriage only).
- The registry index is a cache of the SoT, regenerated by the
  builder; if the two ever disagree, the SoT wins and the index is
  regenerated — that is written into the spec.
- Nothing here deploys a plugin to a node: no VM stands yet (the
  standing Oracle RED gate). What is proven is the contract — schema,
  registry, swap, and the two implementations agreeing on the wire.
- Candidate state only throughout; no Crown, no promotion.
