# CATHEDRAL DEPLOY BRIEF — ready to fire the moment the widget-lane PiP smoke test reports

Gate: Geoffrey's consolidated sequence (Jan 1, 2027 20:17 EST) — (1) widget system into canon + reconcile, (2) PiP smoke test, (3) merge/build/deploy the crowned Cathedral. Deploy does NOT fire before the smoke-test result.

## Verified build inputs (Aoi bench, /tmp/lumverify/)
- `lum-v2-opt.glb` — 41,152,820 bytes (original 83,748,264). Same geometry, same 94-bone BelldandyV6 rig, same 14 meshes. Changes: textures downscaled ≤1024px and re-encoded (36MB → ~0.5MB), WEIGHTS_0 float32→ubyte-normalized, JOINTS_0 ushort→ubyte. Original lum-v2.glb stays in place untouched.
- `crown-cathedral-set.glb` — 650,604 bytes. Original procedural cathedral interior built in Blender at stage scale (14×10 floor, floor top at y=0): nave columns + pointed arches, three stained-glass lancets + rose window on the altar wall, side lancets, altar dais with gold-trim altar and cross, candle stands with flame cones, pews, chandelier, crimson aisle runner. Emissive palette matches the existing Cathedral lighting preset (gold 0xffd98a / violet 0x7c5cff).
- Actor verification (original file, Blender renders in /tmp/lumverify/out-cur/): full-body Lum confirmed visually (horns, lower fangs, long black hair, red/black corset, fishnets, boots, tattoos); donor "Dance 3 - Club" applied at 40% — body posed mid-dance, head bone displaced from bind. NOT a still, NOT a T-pose.
- Optimized-file render verification: /tmp/lumverify/out-opt/ (pending at brief-writing time — confirm before deploy).
- Cathedral composite proof: /tmp/lumverify/cathedral_proof.png (pending at brief-writing time — confirm before deploy).

## Staging (at deploy time, new files only — originals preserved)
- Copy `lum-v2-opt.glb` → space source `assets/lum-v2-slim.glb`
- Copy `crown-cathedral-set.glb` → space source `assets/crown-cathedral-set.glb`
- Do NOT delete or overwrite: lum-v2.glb, lum-v2.glb.unverified.bak, city-club-set.glb, belldandy-dance-clips.glb, city-club-plate.webp.

## Deploy call
`artifact.inspect(slug="3d-model-stub", repair_authorized=true, verbatim_request=<below>)`

verbatim_request text:
"Geoffrey's full green / full Crown approval is on the record for the Crown Cathedral build (Jan 1, 2027). Repair and complete the Lum 3D Stage (3d-model-stub) as the merged Crown milestone:

1) LOAD-PATH REPAIR (the diagnosed malfunction): the stage never shows Lum because the ~84 MB model load is gated on window load and stalls behind the plate + spinner. Fix: (a) load the new staged asset assets/lum-v2-slim.glb (41 MB, byte-verified same model/rig, optimized textures and skin attributes) instead of assets/lum-v2.glb; (b) start all loads immediately when the page script runs — do not wait for the window load event; (c) show real percent progress in the existing status pill across all three GLB loads; (d) bounded timeout that resolves to the existing error banner instead of an indefinite spinner; (e) Lum becomes visible and starts her idle/sway the moment her model and the set are ready — the dance-clip showcase must not gate her first appearance; if dance clips fail, she still shows with the sway fallback.

2) CROWN CATHEDRAL IS A REAL SCENE: assets/crown-cathedral-set.glb is now staged. Selecting the existing Crown Cathedral scene button must load and show that cathedral set geometry (swapping out the City Club set), with the existing Cathedral lighting preset (gold key, violet fill). City Club — Main Floor stays the default scene on load, unchanged.

3) PRESERVE EXACTLY: default state (City Club — Main Floor, Black-and-Blue Tiger look, World Catch Fire tint, Ember aura, Pouty Princess voice, readout wording), the plate fallback (stage never a black void), hidden-by-default error banner, raw JSON only behind the View-panel details toggle, all XMB panels/controls and every existing button/ID/data hook, percent-only no-scroll layout, minimal HUD. Do not delete or overwrite any existing asset file, including lum-v2.glb and lum-v2.glb.unverified.bak.

4) VERIFY BEFORE CALLING IT DONE: capture sequential screenshots with a long settle window proving (a) full-body Lum rendered and animated (two frames showing different poses) on the default City Club scene, and (b) Lum rendered inside the Crown Cathedral set after selecting that scene. If the captures still show plate-only, report that plainly instead of claiming success."
