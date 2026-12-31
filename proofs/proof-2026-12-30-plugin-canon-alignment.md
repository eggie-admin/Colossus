# Proof — plugin system canon alignment: the library plugin-class form

*Wed Dec 30, 2026 (~23:16 EST), under final-form authority. Ordered by
the Professor: "the witching hour is my baby — the jQuery plugin
system that I have taken and mutated to NPM and to AI Logic with JSON
AI manifest passes and the library plugin class variable system
that's kind of already in place. Go through Canon and set that up
real quick, make sure it's all aligned." The system checked is the
one built earlier the same night (`proof-2026-12-30-plugin-system.md`,
commit `3f447bf`; read-back sidecar `e0cac29`). Nothing proven was
rebuilt; what drifted from canon was aligned.*

## 1. JS library form — DRIFT FOUND, REFACTORED

Canon (the Professor's definition + `PLUGIN-SYSTEM.md`'s substrate)
describes the LuHm-OS JavaScript library's plugin system as a **plugin
class + variable system** — the mutated jQuery pattern: plugins are
classes registered on the library, and a class declares its variables
once. The built `mirror/plugin_system.js` was a flat function module
(`buildPluginManifest` / `validatePluginManifest` / `encodePlugin` /
`decodePlugin` on a plain object) — the library *posture* was claimed
in its header, but no class, registry, or variable system existed in
the code. **Verdict: looser than canon. Aligned by refactor:**

- `LuhmPlugin` — the base class. Its declared variables are the
  manifest fields (`LuhmPlugin.VARIABLES` = id, name, seat, kind,
  version, entry_points, capabilities, sot). An instance's manifest
  is built and validated by the unchanged wire core.
- `LuhmPlugin.define(variables)` — the class factory: returns a
  plugin class with those declared variables, a deterministic class
  name (`dice-3d` → `Dice3dPlugin`), and fail-closed define-time
  validation (declared variables that cannot build a valid manifest
  never become a class).
- `LuhmPluginRegistry` — the library's registry of plugin classes:
  `register` (plugin classes only), `define`, `fromManifest` (any
  validated manifest becomes a registered class — all six registry
  plugins register this way), `get` / `has` / `list` / `create`.
  Instances are constructed with overrides merged over the class's
  declared variables (the jQuery defaults pattern; variables are
  units, replaced whole, cloned per instance — overrides never
  mutate class variables).
- The wire core is byte-for-byte the same code path: an instance
  encodes through `encodePlugin`. A new test
  (`mirror/test_plugin_classes.js`, 5/5) proves the class layer:
  six classes registered, instance wire identical to the
  plain-function wire, variables = manifest fields, override merge,
  class variables immutable through instances, fail-closed layer.

`manifest_pass.js` was not refactored: the pass is the library's core
contract, not a plugin, and canon's class/variable language names the
plugin system. It already loads in the same library pattern
(CommonJS / `window.LuhmManifestPass`).

## 2. NPM surface — GAP FOUND, FILLED

`mirror/package.json` exposed the system only as test scripts; it had
no `main` and no `exports`, so the package could not be consumed the
way canon describes the library being consumed. Added:

- `"main": "plugin_system.js"` and `"exports"` — `.` →
  `plugin_system.js`, `./manifest-pass` → `manifest_pass.js`,
  `./plugin-system` → `plugin_system.js` (verified live: root export
  carries `LuhmPlugin` + the default registry; `./manifest-pass`
  resolves to schema `luhm.manifest/1`).
- `"plugin:test:js": "node test_plugin_classes.js"`, and `npm test`
  now runs all four suites.

Zero dependencies, as before; the lockfile needed no change.

## 3. Terminology — CHECKED, NO DRIFT

Pass, plugin manifest, registry, and swap name the same things in
AGENTS.md (the JSON + Base64 manifest pass law), `MANIFEST-PASS.md`,
`PLUGIN-SYSTEM.md`, `plugin_system.py` / `.js`, and the term book
(§8, Plugin System). No renames. The one drift was §1's: the spec's
substrate described the library pattern as built when only its
posture was — the refactor closed it, and `PLUGIN-SYSTEM.md` gained a
dated "Library alignment (Dec 30, 2026)" section recording all four
checks, plus a corrected test line in its header.

## 4. Registry completeness — GAP NOTED, SCHEMA NOT EXTENDED

The six manifests (`plugins/*.plugin.json`, index
`plugins/registry.json`) carry no explicit class-name or variables
fields. Canon locates the class/variable system in the **library
layer**, not on the wire, so class identity is a deterministic
library-layer derivation from the manifest (id → class name; fields
→ declared variables) and `luhm.plugin/1` is unchanged. Extending the
schema would alter every manifest's digest and void the six
SoT-signed registrations (verified this run, read-only: hexRegistry
holds 20 rows; all six plugins' sigHex are present) for a field the
wire never needed. The gap is recorded as open in `PLUGIN-SYSTEM.md`:
class identity on the wire is a future `luhm.plugin/2` act with
re-registration, if canon ever rules it — not invented here.

## Battery — actuals after alignment

- `MANIFEST PASS SELF-TEST: PASS (6/6)`
- `PLUGIN SYSTEM SELF-TEST: PASS (14/14)` (incl. swap ACCEPT against
  the real registry + real SoT)
- `CROSS-IMPLEMENTATION TEST: PASS (5/5)` — Node wires still
  byte-identical to Python's, both manifest kinds, tamper rejected
  across the boundary: the refactor did not move the wire.
- `PLUGIN CLASS TEST (JS): PASS (5/5)` — new.
- `npm test` exit 0, all four suites in one chain.

## Files changed

- `mirror/plugin_system.js` — class layer added; header alignment
  note; wire core untouched.
- `mirror/test_plugin_classes.js` — new.
- `mirror/package.json` — `main`, `exports`, `plugin:test:js`,
  four-suite `test`.
- `mirror/PLUGIN-SYSTEM.md` — dated Library alignment section;
  header test line corrected.
- This proof.
