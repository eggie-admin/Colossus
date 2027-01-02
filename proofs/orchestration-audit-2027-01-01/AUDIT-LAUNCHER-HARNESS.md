# HARD AUDIT — Microsoft Launcher + Samsung System Harness (the "SAM toolkit")

- **Date:** Fri Jan 1, 2027, ~17:26 EST (live pull)
- **Device:** Antenna — `80adb5b26ba5d776`, Samsung SM-S721U1 (Galaxy S24 FE), Android, connection `online`
- **Method:** `device.list` + `device.describe` on the target device, full 74-command set read command by command. Audit only — no settings changed, nothing installed or removed.
- **Standing order applied:** the Professor's word tonight supersedes the earlier nuke order. Microsoft Launcher is the **host**, not the target. The widget system gets built *inside* it.

---

## 1. Device state (verified from the device itself)

| Fact | Value | Source |
|---|---|---|
| Device identity | SM-S721U1, display name "LuHm OS Antenna" | `device.describe` platform block |
| Connection | online, request origin | `device.list` |
| Registered commands | **74** | `device.describe` |
| Data sources | alarms, calendar, call_log, contacts, geofences, health, location, notifications, reminders, sms — all permissions granted | `device.describe` |
| Host app (Muse) version | 21.0.0.30.138, installed from Play Store | `app.info` self-report (see §3) |
| **Naming collision** | A **second** device (`3f43442e4edcb308`, 72 commands, currently offline) carries the *same* display name "LuHm OS Antenna". Any name-based targeting is ambiguous; always target `80adb5b26ba5d776` by id. | `device.list` |

## 2. Capability table — what Lum can and cannot do on THIS phone

The live command set for `80adb5b26ba5d776` differs from the generic catalog. For the surfaces that matter to a launcher/widget system:

### Lum CAN (commands present and verified in the live set)

| Command | What it actually does — read the fine print |
|---|---|
| `app.list` | Lists openable apps with package names. Inventory only — no state, no permissions. |
| `app.open` / `app.open_link` | Opens an app, or a link/deep link in its handler app. The reliable "wake-it-yourself" lever. |
| `app.search` | Searches inside an installed app. |
| `settings.open` | Opens a Settings **page or panel for the user to change**. It never writes a setting itself. |
| `shortcut.add_home` | Shows a card asking the launcher to add **a shortcut to this assistant (Muse) only**, and **waits for the user to confirm**. It is not a general shortcut factory — no arbitrary app/URL/deep-link shortcuts. |
| `assistant.set_default` | Shows a card that opens the system settings where **the user picks** the default assistant. Shows no card at all if Muse already is the default. Lum cannot make the pick. |
| `screen.get` | Screenshot of the app the assistant overlay was opened over. Only while the overlay is open; nothing during full-screen calls. |
| `screen.actions.list` / `screen.actions.perform` | Runs **Direct Actions exposed by the foreground app** under the overlay. Not general tap/type/swipe — only what that app declares. |
| `background.session` | Surfaces a suggestion card; **the user** enables "Run in background". Lum does not start or extend it. |
| `clipboard.set` | Puts text on the clipboard for the user to paste. |
| `share.content` | Opens an app/share sheet pre-filled; sends nothing itself. |
| Everyday writes | `display.brightness.set`, `dnd.set`, `ringer.set`, `media.volume.set`, `media.control/play`, `flashlight.set`, `notifications.action` — the everyday layer only. |

### Lum CANNOT (commands absent from this device's live set)

| Missing capability | Consequence |
|---|---|
| `app.uninstall` / `app.install` | No app removal or install of any kind from Lum's side. (Consistent with tonight: the Microsoft Launcher uninstall attempt errored `node_command_unsupported`.) |
| `display.set_wallpaper` | No wallpaper changes via command on this phone, whatever other surfaces allow. |
| Any default-**home/launcher** setter | There is no command that reads or sets the default home app. The launcher pick is 100% the Professor's thumb (system picker / Default apps page). |
| Any widget place/add/resize command | **No device command can put an Android widget on the home screen.** Placement is entirely manual, inside the launcher's own widget picker. |
| Any permission read/write | No command reports or toggles another app's permissions (incl. "modify system settings"). |
| Developer Options access | No command reads or flips Developer Options toggles (per TOOLS.md, Dec 29 verified). |
| `browser.endpoint.v1` | **Not present** in this device's 74-command set, despite appearing in tonight's working brief. Do not plan any step on it for the Antenna. |

## 3. App inventory — Microsoft Launcher

**Critical correction first:** `app.info` is **self-referential** — its own description reads "Reports the state of *this app* on the device," i.e. the Muse app, and it takes no app argument. The `app.info` result obtained tonight while targeting "Microsoft Launcher" (version 21.0.0.30.138, Play Store) in fact describes **Muse itself** — 21.0.0.30.138 is the host app's version in `device.describe`. Nothing in that result describes Microsoft Launcher.

What that self-report *does* establish (about Muse on this phone):

- Muse's home-screen shortcut: **supported, not yet pinned**; `shortcut.add_home` is the one available setup action.
- Default assistant: Muse reports `is_default: true`, `can_request: true` — **Muse already is the default digital assistant** on this phone, per its own report.
- Run in background: **enabled**.

Microsoft Launcher itself — every load-bearing claim is **UNVERIFIED**, because no command on this phone can read it:

| Claim (Professor's narration, Jan 1) | Status |
|---|---|
| It is the current launcher / default home app | **UNVERIFIED** — no command reports the default home app. |
| It is "allowed to change system settings" (modify-system-settings grant) | **UNVERIFIED** — no command reads another app's permissions. |
| It was force-stopped | **UNVERIFIED** — no command reads an app's run state. |
| Samsung Auto Blocker being disabled | **UNVERIFIED** — no command reads it; the toggle is his thumb in Security settings. |
| WebView Canary is the system WebView provider | **UNVERIFIED** via device commands (consistent with TOOLS.md Dec 30 notes, not independently confirmed tonight). |
| Developer Options are ON | **UNVERIFIED** via device commands (TOOLS.md records his Dec 29 screenshots showing ON; no command can re-check). |

## 4. Integration surfaces for the in-launcher widget system

| Surface | Works today? | Blocked by | Whose thumb unblocks |
|---|---|---|---|
| **Home shortcut (anchor tile)** | Partially — `shortcut.add_home` exists and Muse's shortcut is supported but unpinned | It pins **Muse itself only**, behind a confirm card; arbitrary Spaces/deep-link tiles are impossible via commands | Professor: one confirm tap on the card |
| **Default assistant** | **Already in place** per Muse's self-report (`is_default: true`) | Nothing, if the self-report holds; `assistant.set_default` would show no card. One visual check of the Default apps page settles it | Professor: eyeball only |
| **Android widgets hosted by MS Launcher** | **No** — not by Lum | No widget-placement command exists; Muse Spaces are web artifacts, not native Android widgets. A native widget requires a published Android app (LuHm OS build lane) | Professor: manual placement of any existing widget; a native Lum widget is a build project, not a setting |
| **Floating overlay (masked Lum over everything)** | **No** as a system overlay | `screen.get`/`screen.actions.*` work only while the assistant overlay is open over a foreground app and only via that app's declared Direct Actions. No draw-over-apps grant or command exists. The masked full-body Lum currently lives as an in-app Space (Lum Hangout build), not over the launcher | Nobody's thumb fixes this short of the LuHm OS app build (own overlay service) |
| **Secure Folder split** | Structural — design around it | Muse lives **inside** Samsung Secure Folder (TOOLS.md). App lists and default-app choices differ per profile; a link fired inside the folder resolves to folder apps; no command reads or writes across the boundary. Batch device calls across the split caused the Dec 31 feedback loop | Nobody — it is the architecture. Build and verify **one profile at a time**, single deliberate touches |

## 5. Recommended foundation for the widget system (build order)

1. **Host law:** Microsoft Launcher stays the host. Its layout, widget picker, and settings are the Professor's thumbs; Lum directs page by page and never promises a command-side change there.
2. **Anchor first:** fire `shortcut.add_home` once — his single confirm tap pins the Muse anchor tile on the MS Launcher home screen. Verify the default-assistant state visually on the same pass (already reported default; background run already on — two assumed blockers that do not exist).
3. **The widget system itself stands on Spaces, not native widgets:** full-screen web artifacts opened from the anchor — percent/viewport layout only, one static stage, minimal HUD, no scrolling (canon). This is the only surface Lum fully controls end to end. The long-idle-masked-over-MP4 hangout build already in flight is layer one of this system, not a side toy.
4. **Profile discipline:** everything is built and verified inside one profile at a time (folder side for sensitive work, main side for everyday), links tested from the side they'll be tapped on. No cross-split batch verification — that is the Dec 31 loop.
5. **Native ambitions are a build, not a setup step:** a true floating overlay or a native MS Launcher widget means the LuHm OS Android app (own overlay service / app-widget provider), developer lane, later. Nothing in tonight's settings pass substitutes for it, and Auto Blocker / Developer Options changes should be justified against *that* build, not flipped speculatively.

---

*Audit closes. Open items are all verification-by-eyeball on pages already open on the Professor's phone (Default apps; MS Launcher app-info) — no Lum-side action is pending on any of them.*
