# Dance shelf — collection state (Jan 1 2027, Yume art / Aoi build)

Rule: FO4 out of the box, aligned to FO4/SLOOT body as it ships. No invented
animation, no rig/spine work. Screened against 140 BPM / 70 half-time grid.

## Already ON the shelf (~/workspace/fo4-shelf/animations/)
- dancecyclopedia/ — 79 Mixamo-converted looping dances, extracted HKX.
  Stage-fit picks by routine: Dancing_The_Twerk, Hip_Hop_Dancing_Shimmy,
  Female_Hip_Hop_Body_Wave_Dancing, Female_Hip_Hop_Rib_Pops_Dancing,
  Female_Jazz_Dancing_Rockette_Kick, Belly_Dancing_Variation_One,
  Bellydance_Variation_2, Northern_Soul_Dance_Spin. (Nexus: Dancecyclopedia,
  nexusmods.com/fallout4/mods/55712)
- lets-dance/ — Let's Dance BA2+ESP: Skyrim Dance 44s, Booty Shake 30s,
  Magnolia 124s, Fan Dance (long) + idles. (Nexus 17796; NPC version 17852)
- girly/ — MODGirlyAnimation BA2+ESP (girly idles/moves pack).
- california-gurls/ — NCRdance.hkx + NCRdanceNS.hkx + sound, ESL.
- naf/ — Native Animation Framework (playback framework, 14 files).
- Stages with dance infrastructure: stages/black-cat-club (incl.
  "The Black Cat - Alex Stripper Pole Addon.esp"), stages/third-rail-nightclub,
  stages/commonwealth-after-dark.

## Renderable TONIGHT (Blender lane)
- belldandy-dance-clips.glb "Club" dance (in madness-femme-fatale/assets/) —
  rendered as 240 transparent frames @30fps (parallax-loops/figwork/
  frames_spinefix/). Motion-phrase cycle measured ~1.37s. Retimed to the
  19-beat grid for proof v1. This is the ONLY dance currently renderable:
  all HKX routines are blocked by the standing Havok/HKX decompression gap
  (no HKX->Blender bridge on this bench; known since the Sloot build).

## BPM-fit screening status
- GLB club dance: ON GRID after retime (19 beats/loop @140). ✔
- HKX routines (79 + Let's Dance + NCR): tempo NOT measurable until the HKX
  bridge exists — screening pending, not passed, not failed. Stated plainly.

## Collection gaps / next grabs (free/clean first)
- FO76 house/building + goth bar scene mods for NUMB stocking (per brief) —
  hunt not yet run; Nexus FO76 lane + fork-to-GitHub where repos exist.
- LoversLab Stripper Pole 3.3: STOPPED per standing record — resumes only on
  Geoffrey's explicit go (fresh signup, phone browser). NOT collected.
- A Sex Metal Barbie outfit skin (Brink-style costume) as a skin swap on the
  forever template — not yet on shelf; the dance GLB figure wears the Aka
  template dress (red/black, horns, tattoos, lace-up pants).
