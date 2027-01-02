# Crown Cathedral Studio — the 3D MetaHuman studio build, in the record

The merged Lum 3D Stage / Crown Cathedral build (Aoi's lane, built under
Geoffrey's full green / full Crown approval, Jan 1 2027), landed from the
ephemeral bench staging (`/tmp/lumverify/`) into the GitHub record on
Jan 1 2027 by Skuld's seat, so the workshop — not a temp dir — is what a
clone carries.

## Contents

- `assets/lum-v2-slim.glb` — 41,152,820 bytes. The slim Lum actor.
  sha256 `4877d8e6e3c6004be82e0000aea18f76f373b059a3fb05797f9bf5b421a7a07e`,
  md5 `fdc74028772136aaad5e5b9306c10f7e`.
- `assets/crown-cathedral-set.glb` — 650,604 bytes. The Crown Cathedral
  set (original procedural Blender build: nave columns + pointed arches,
  stained-glass lancets + rose window, altar dais, candle stands, pews,
  chandelier, crimson aisle runner; emissive palette gold `0xffd98a` /
  violet `0x7c5cff` matching the Cathedral lighting preset).
  sha256 `efbc2aacef18771c49ad1423a4c4585d77235bd9abd2a69e3aa21e2b6416e6d8`,
  md5 `ab6d0e45eea2e245e889da6b717850b1`.
- `build/` — the bench scripts that produced and verified the assets
  (`optimize_glb.py`, `build_cathedral.py`, `proof_cathedral.py`,
  `render.py`).
- `proof/` — the verification renders: `cathedral_proof.png` (composite),
  `out-cur/` (original 83.7 MB actor: rest + dance-mid frames),
  `out-opt/` (slim actor: rest + dance-mid frames).
- `DEPLOY-BRIEF.md` — the staged Space deploy (load-path repair +
  Cathedral scene), gated on the widget lane's PiP smoke-test result per
  Geoffrey's consolidated sequence. The brief is the deploy of record for
  the `3d-model-stub` stage; this directory is the asset record it fires
  from.

## Verification (Aoi bench, Jan 1 2027; addendum re-verified same night)

- Slim actor is a proven functional twin of the original 83,748,264-byte
  `lum-v2.glb`: identical 14 meshes, identical world bounds (1.34 height),
  identical 94-bone armature; the dance test's head-bone position matched
  the original **exactly** — (0.033, 0.055, 1.187) — coordinate for
  coordinate.
- What changed in the slimming, and nothing else: textures downscaled
  ≤1024px and re-encoded (36 MB → ~0.5 MB), `WEIGHTS_0` float32 →
  ubyte-normalized, `JOINTS_0` ushort → ubyte.
- Actor renders confirm full-body Lum (horns, lower fangs, long black
  hair, red/black corset, fishnets, boots, tattoos), posed mid-dance
  under the donor "Dance 3 - Club" clip at 40% — animated, not a still,
  not a T-pose.
- The original `lum-v2.glb` stays in place untouched in the stage Space;
  nothing in this package overwrites it.

## Provenance chain

Bench build (Aoi) → verified in `/tmp/lumverify/` → rsync'd byte-identical
into this directory (md5-verified against the bench copies at landing) →
committed to Colossus. The Oracle clone package
(`mirror/deploy/oci-bot/STUDIO-CLONE-PACKAGE.md`) carries these assets to
the VM via the Colossus clone at first boot.
