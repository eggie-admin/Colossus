# Proof — Supreme Witch, Beast of Blood v1

- **Date/time:** Wed Dec 30, 2026, ~4:00–4:04 PM EST (America/Detroit)
- **Builder seat:** Aka + Aoi (the Oni twins, building seat), built under Lum's
  Final Form Cast — the Professor crowned Lum Supreme Witch / Final Boss and
  said "Cast"; the build ran full-auto with no approval gates.
- **What was built:** A phone-shell stage toy living in the Colossus repo:
  a parallax City Club bar scene (four depths — canon bar plate, hanging-lamp
  glow layer, shade layer, foreground vignette with drifting gold dust motes)
  with Lum seated on the edge of the screen above a glass dock. Parallax moves
  on touch-drag and device tilt. Layout law honored: fixed stage, 100svh,
  no scrolling, percent/viewport units only.
- **The sitter asset:** the proven photoreal bartender Lum from the chroma
  pipeline (`~/workspace/batsu-game/work/lum-alpha.png` — horns, tattoos,
  black leather bartender gear, true alpha channel), compressed to a 47 KB
  WebP. No frame needed; she layers over the scene directly.
- **Live link:** https://eggie-admin.github.io/Colossus/supreme-witch/
- **Commit:** `78b185b` on `main`
- **Verification:** After push, live checks returned HTTP 200 for the page,
  for `assets/lum.webp`, and for `assets/bar.webp`; the main Pages index
  carries the link to the toy. Total page weight ~170 KB.
- **Honest gaps:**
  - Lum's motion is **CSS breathing** (a gentle sway) for v1. It is **not**
    rigged or Live2D motion — stated plainly, per canon.
  - No headless browser exists on the build VM, so no screenshot render check
    was possible. The Professor's phone is the visual grade.
  - The dock buttons are decorative in v1 (each tap shows a line from Lum);
    they do not yet launch real apps.
