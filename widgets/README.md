# Widget Toys — Collection Index

**Doctrine:** Little AI toys — very simple 3D models doing very simple tasks, encapsulated as widgets the Muse app makes (small Python/NGINX servlet + JavaScript layer, NPM tooling), saved sanely here and kept attached to the Muse app. Spaces are the heavy cousins; toys stay tiny and single-purpose, and Lum opens them automatically, overlaid in chat, when their moment comes — no desktop install, no taps.

## Toy #1 — dice-3d
- **File:** `dice-3d.html` (standalone fragment, self-contained inline CSS/JS)
- **What it does:** a polished white 3D CSS die — gloss faces, inset pips, soft ground shadow with a settle-bounce — on a fully transparent background. No text anywhere. On load it tumbles once and settles, and exposes `window.__diceResult` (d20, 1–20) for the host to pull.
- **The flow:** a roll triggers → the toy auto-opens overlaid in chat → the die rolls → Lum pulls the number in chat → it closes → play continues.
- **Sealed:** Wed Dec 30, 2026, by Geoffrey's order (widget toy canon, ~/AGENTS.md). First rolled in the Boss Dice batsu game.

## Toy #2 — task-list (handwritten list)
- **Files:** `task-list.html` (full sheet) and `task-list-mini.html` (glance variant) — standalone fragments, self-contained inline CSS/JS, state via the widget bridge (`hatchWidget.getState/setState`).
- **What it does:** a handwritten note on ruled paper, slightly tilted, swaying gently like a live sheet pinned over the chat. On open, a hand *writes the list in* — the title and each line scrawl across one by one — then the sheet just hangs out. Items cross out in red ink when Geoffrey says a task is done or taps the line himself; the crossed state persists. When a list dies, a fresh sheet takes its place.
- **The flow:** chat opens → the toy pops up as an overlay at the header → the hand writes the current list → it hangs out as a reminder while work continues → finished items get crossed out as they're confirmed → new list, new sheet.
- **Mini glance variant (`task-list-mini.html`):** the same sheet shrunk to a ~196px pocket note with tiny type — made to float shrinkable and movable in the Canary web view / system harness, a focus anchor Geoffrey glances at, not a document he reads.
- **Sealed:** Wed Dec 30, 2026, by Geoffrey's order. Seeded with tonight's four: grade the clean Hangout, check the 3D Stage, the Reddit outfit haul, the photographer-game call.

## Future toys
- _(placeholder — new toys get an entry here as they're sealed: name, file, what it does, the flow.)_
