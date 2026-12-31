# House Blender — the mutation engine (Professor's vision, Dec 31, 2026 ~03:59 EST)

**The idea, his words in substance:** take the Blender source package, throw all our AI mutations at it — all our assets, all our projects, the whole system — and come up with our own Blender mutation. Installed in the GitHub workspace, coded by the company, run on the Oracle VM.

## What it is
A house fork of Blender (`eggie-admin/blender`, forked Dec 31, 2026, verified) carrying the Pirate Daddy mutation layer as first-class citizens instead of scattered scripts:

- **Mutation operators**: the outfit-mutation pipeline (locked base → outfit/makeup/decal/tattoo layers), chroma-mask prep, demux hand-offs (APNG + FLAC via FFmpeg), BodySlide-preset application, canon-shape application (heights/presets as data).
- **Alignment tooling**: FO4/RE-rig → MetaHuman/UE5 checks, bone-contract diffing (the 94-bone lesson), texture-link audits (the claire-stage scramble class of bug, caught by the tool instead of by eye).
- **Canon gates**: the eight-pass audit as panel checks inside the tool — likeness checklist against plates, layer separation enforced (base/clothing/animation/spine/rigging never flattened), donor/license marking on every asset it touches.
- **Asset-vault awareness**: reads the separated vault (base-models/clothing/animations/spine-and-rigging/textures/tools) as its library; every export lands layered, marked, and proof-rendered.

## The sane build order (never the hard way)
1. **Addon suite first.** 90% of the house behavior ships as a bundled addon + startup config on top of upstream Blender — versioned in the fork, installable anywhere. This is where the work concentrates.
2. **Source patches only where addons can't reach** (custom keymaps/splash/branding, any operator that must be core). Kept minimal and documented per patch, so upstream merges stay cheap.
3. **Deploy target: the Oracle VM** (when provisioned) as the render/mutation node — the VM does the work, GitHub holds the code, per the standing architecture. GPU node joins it for the heavy passes when it exists.
4. Blender CLI production (the existing skill) is the operating pattern: headless, scripted, proof-rendered — the house build extends it, never replaces it.
5. **Headless and terminal-driven on any remote service** (Professor, ~04:00): no GUI on the wire, ever — the house build runs from the terminal on a minimal Ubuntu install; the VM's Ubuntu 26 image is the reference target. If a step needs a GUI, it's the wrong step.

## Build-quality doctrine (Professor's final note, Dec 31, 2026 ~04:06 EST)
The focus, in his order: **textures · improving polygons · applying animations · spines double-checked against anatomy studies.** The method is the art-school approach: scan the model like a 3D print, read proportions against the **golden spiral** — that math matrix is what carries the work when it scales to 4K AI polygon levels beyond smart topology. Every audit grades: texture state, polygon state, animation application, spine-to-anatomy alignment, golden-spiral proportion read.

## The print-master pipeline (Professor, Dec 31, 2026 ~04:08 EST)
3D-print models are the high-polygon reference class — very-high-poly free community assets (anime models included) built for printing, hence static and unrigged. The house development line: **print master → art/anatomy analysis (golden-spiral read) → rigging developed and aligned → animations applied → textures developed to the MetaHuman technique → encapsulated as a Blender project aligned to the community plugins, to canon.** The vault keeps them on their own shelf (print-masters/) with per-asset development state along that line.

## Topology doctrine (Professor, Dec 31, 2026 ~04:10 EST)
Once rigging topology is in place (smart topology first), remember what low-poly IS in this house: **the low-poly version exists to generate the texture matrix** — it is the cage the high-poly print master's detail bakes down through (normals/AO/maps) so the MetaHuman-grade textures carry the detail while the rig stays light and animatable. Low-poly is a tool of the texture pipeline, never the product and never the quality ceiling.

## State
- Fork: LIVE (eggie-admin/blender, isFork verified Dec 31, 2026).
- Addon suite: NOT STARTED — first build target when Skuld's seat takes it up.
- VM deployment: waits on the Oracle provision (the one paste).
