# Proof — the read-back sidecar, absorbed as a plugin

*Wed Dec 30, 2026 (~22:48 EST order; built same night), under
final-form authority. Ordered by the Professor: "Can't you absorb
opening eyes read the chat back thing as a sidecar?" — resolved
against canon as the read-back capability, absorbed under the Blue
Mage rule: learn the spell, make it ours. The spell was proven live
earlier that night — a 4-minute-21-second voice note of the
Professor's notes, synthesized via `tts synthesize-script` with the
default voice. This run makes it a first-class plugin of the
witching-hour plugin system; nothing proven was rebuilt.*

## 1. The module

`mirror/plugins/readback_sidecar.py` — Python, stdlib only, the one
external call being the tts CLI via subprocess. It takes chat text
(or a script file, labeled or plain), chunks the text into speaker
turns capped at 1100 chars (under the synthesizer's 1200-char chunk
size, so a turn never straddles a chunk boundary; an over-long single
sentence is hard-split on word boundaries, never dropped), renders
through `/opt/hatch/bin/tts synthesize-script` with
`--speaker Lum=default` — the speaking voice — to a uniquely named
MP3 under the workspace output dir, and returns the artifact path
plus the byte count and duration the CLI reports. `--dry-run` prints
the chunking and synthesizes nothing.

Live tests, this run:

- **Dry run** (4 sentences, 317 chars): 1 turn reported, target path
  printed, nothing synthesized.
- **Chunking checks**: 40 sentences → 4 turns, max 1055 chars, all
  ≤ 1100; one 2500-char unbroken sentence → 3 turns, max 1099 chars.
- **Real render** (2 sentences): end-to-end through the module —
  `/home/hatch/workspace/your_files/readback/readback-20261231-034901-47315b.mp3`,
  **173,540 bytes, 9 seconds**, spoken in the default voice.

## 2. Registration — the sixth plugin, through the tooling only

Added as a row in `mirror/plugins/build_registry.py` (facts from its
real file: the module itself is the artifact) and registered by the
builder, exactly as the first five: SHA-256 of the module's bytes,
a Tier-3-signed candidate-state statement (ECDSA P-521/SHA-512;
statement + signature in
`~/workspace/luhm-dev/plugin-system-2026-12-30-sigs/plugin-readback-sidecar.*`),
manifest built by `plugin_system.py`, pointer + sigHex + one-line
summary registered via `luhm_admin.py register-hex` — the only write
path; the DB was never hand-edited.

| Plugin | Kind | Seat | Ver. | hexKey (first 16) | Artifact SHA-256 (first 16) |
|---|---|---|---|---|---|
| readback-sidecar | service | lum | 1.0.0 | 1e7b95658c3cf8af | 98064a037a8c8a6b |

As with the first five, the receipt lands in hexRegistry as kind
**OTHER** — the column's CHECK constraint admits only ECDSA_RECEIPT /
SSL_CERT / FIRMWARE_DRIVER / OTHER, and the pointerRef names it as a
plugin manifest. hexRegistry: 19 → **20** rows. The builder's re-run
re-signed the existing five (ECDSA is randomised; their statements
and hexKeys are unchanged, INSERT OR REPLACE semantics) — the index
`plugins/registry.json` was regenerated to match and now holds six
plugins.

## 3. Verification after registration

- SoT audit (`luhm_admin.py audit`): **PASS** — no secret columns,
  hex valid, no un-Crowned GREEN.
- Full test battery (`npm test`): manifest pass **6/6**, plugin
  system **14/14** (including swap ACCEPT against the real registry +
  real SoT), cross-implementation **5/5**. Exit 0.

## 4. Spec

`mirror/PLUGIN-SYSTEM.md` gains a "Read-back sidecar" section: what
it does, its manifest/registry identity, and the honest platform
note — inside our own shell surfaces autoplay is our design choice;
inside the Muse app an attached voice note still starts on the
listener's tap, which no sidecar can override.

Candidate state throughout, Crown STOP — registration is not
promotion, exactly as doctrine requires.
