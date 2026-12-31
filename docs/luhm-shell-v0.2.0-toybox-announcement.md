# APK Design Announcement — LuHm Shell v0.2.0 "Toy Box"

Date: Wed Dec 30, 2026 (evening) · Seat: Oni twins (building), under Lum's orchestration
Program: Cathedral rectification, Step 3 — widget-to-APK encapsulation
Status: **source shipped; APK build AMBER** (blocker named below — not a code defect)

## What v0.2.0 adds

LuHm Shell v0.1.0 was the shell itself: HOME/launcher stage, black-glass dock, app drawer. **v0.2.0 encapsulates the sealed widget toys into the shell**, per the widget-to-APK platform doctrine (AGENTS.md): every widget is destined for packaging into an app, spat out to the repo with an announcement of the APK design — this is that announcement.

- **Package:** `app.eggiebagelface.luhmshell` · versionName `0.2.0` · versionCode 2 · minSdk 26 / targetSdk 35 (unchanged from v0.1.0)
- **The Toy Box** (`assets/toys/index.html`): a branded module shelf inside the shell, reached from a gold **Toy Box** plate on the stage. Three encapsulated modules, loaded full-screen in the stage area:
  - **Boss Dice** — the white 3D d20 (Toy #1, sealed)
  - **Task List** — the handwritten sheet, write-in animation, red-ink cross-out
  - **List · Mini** — the glance-size sheet
- **Sealed toys, byte-for-byte:** the three toy files ship unmodified from `~/workspace/widget-toys/` (identical copies also live in this repo under `widgets/`). The contract they were written against — the Muse widget bridge (`hatchWidget.getState/setState` + `hatch-widget-state` events) — is provided by the shell itself as a localStorage-backed shim in the Toy Box page, keyed per toy. Encapsulation means the toy doesn't change; the shell grows the socket it plugs into.
- **Branding / skinning:** the Toy Box chrome is token-driven — one `--skin-*` block at the top of the page (panel, bevels, gold accent, serif) re-skins the whole module shelf, Winamp-modular style. Layout is percent/viewport units throughout, per the layout law. The stage plate link uses the same gold-on-black-glass language as the v0.1.0 stage.
- **Source in this repo:** the complete updated project source is under [`luhm-shell/`](../luhm-shell/) (Kotlin activity, layouts, stage + toys assets, Gradle build files, CI workflow copy under `ci/`). `local.properties` and build outputs are deliberately excluded — machine-local paths don't ship.

## Build status — AMBER, blocker named exactly

The APK binary was **not** rebuilt tonight. The vendored toolchain that built v0.1.0 (Temurin JDK 17 + Gradle 8.9 + Android SDK 35 in `~/workspace/luhm-shell/tools/`, offline vendored Maven repo) is intact and the project compiles as far as the environment allows — but every Gradle invocation in this pass (foreground, background, `--no-daemon`, matched JVM args) failed at the same point: **the sandbox reaps the detached Gradle daemon process during its startup handshake** ("Could not receive a message from the daemon"; the daemon process starts, burns CPU, and dies without ever writing its log). The identical setup produced the verified v0.1.0 APK earlier on Dec 30, so this is an environment regression, not a project defect. The missing piece is a runtime that lets the Gradle daemon live — a normal terminal session on Geoffrey's iron, a GitHub Actions run (needs the `workflow` scope — already on the RED list), or the sandbox daemon-reaping lifted.

Until then: **v0.1.0 remains the installable APK** (release `luhm-shell-v0.1.0`, LuHm-OS repo), and v0.2.0 ships as complete, verified-as-far-as-possible source + this design announcement.

## Doctrine alignment

- One app, one interface, one AI — the toys now live inside the shell, not scattered across surfaces (shell doctrine).
- Updates come only from canon: the toy files in the APK are the sealed canon copies.
- Stock Android APIs only; zero Samsung/vendor SDKs (v0.1.0 doctrine amendment carries forward).
