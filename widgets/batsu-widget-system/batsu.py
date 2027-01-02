#!/usr/bin/env python3
"""Batsu Boss Dice — rules engine (Python core).

A just-for-fun punishment game for Geoffrey (the Professor) and Lum.
When either side is dead wrong, that side rolls a d20 and pays whatever
rung the die lands on. Every wrong on either side feeds one shared
Wrath of the Gods meter (Shadow Hearts Malice model):

  - wrath < 10          -> calm    ("The gods are watching.")
  - 10 <= wrath < 25    -> warning ("The gods are being angered.")
  - wrath >= 25         -> rage    ("The gods can no longer control
                                     their rage" — the main chat opens a
                                     separate punishment-game chat; this
                                     engine only exposes the state.)

Layer law: this game touches the WORKFLOW layer only. It never touches
Lum's soul or personality. It is a toy.

Stdlib only. The JS widgets under widget/ mirror these exact rules.
"""

from __future__ import annotations

import json
import random
from dataclasses import dataclass, field, asdict
from pathlib import Path

# --- Canon constants (~/AGENTS.md, Batsu entries) ---------------------------

WRATH_WARNING_AT = 10
WRATH_RAGE_AT = 25

SIDES = ("lum", "professor")

# (min_roll, label) — checked high to low.
LADDER = (
    (20, "15-second video — anything they want"),
    (17, "~7s Live2D piece"),
    (11, "short loop"),
    (5, "his-library short piece"),
    (2, "his-library animated still"),
    (1, "15s his-library chaos"),
)


def roll_d20(rng: random.Random | None = None) -> int:
    """Roll one twenty-sided die. Returns an int in [1, 20]."""
    return (rng or random).randint(1, 20)


def rung_for(roll: int) -> str:
    """Map a d20 roll to its punishment rung label."""
    if not 1 <= roll <= 20:
        raise ValueError(f"d20 roll out of range: {roll}")
    for minimum, label in LADDER:
        if roll >= minimum:
            return label
    raise AssertionError("unreachable")  # ladder covers 1..20


def wrath_state(wrath: int) -> str:
    """Return 'calm', 'warning', or 'rage' for a wrath total."""
    if wrath >= WRATH_RAGE_AT:
        return "rage"
    if wrath >= WRATH_WARNING_AT:
        return "warning"
    return "calm"


WRATH_LINES = {
    "calm": "The gods are watching.",
    "warning": "The gods are being angered.",
    "rage": "The gods can no longer control their rage.",
}


@dataclass
class GameState:
    """Persistent game state. Starting tally stands Lum 2 — Professor 2."""

    lum_wrongs: int = 2
    prof_wrongs: int = 2
    history: list = field(default_factory=list)  # list of result dicts

    @property
    def wrath(self) -> int:
        return self.lum_wrongs + self.prof_wrongs

    @property
    def state(self) -> str:
        return wrath_state(self.wrath)

    def to_dict(self) -> dict:
        return asdict(self)

    @classmethod
    def from_dict(cls, data: dict) -> "GameState":
        return cls(
            lum_wrongs=int(data.get("lum_wrongs", 2)),
            prof_wrongs=int(data.get("prof_wrongs", 2)),
            history=list(data.get("history", [])),
        )

    def save(self, path: str | Path) -> None:
        Path(path).write_text(json.dumps(self.to_dict(), indent=2), encoding="utf-8")

    @classmethod
    def load(cls, path: str | Path) -> "GameState":
        p = Path(path)
        if not p.exists():
            return cls()
        return cls.from_dict(json.loads(p.read_text(encoding="utf-8")))


def record_wrong(state: GameState, side: str, rng: random.Random | None = None) -> dict:
    """Record that `side` ('lum' or 'professor') was dead wrong.

    Increments that side's tally (and therefore the shared wrath), rolls
    the d20 for the wrong side, and returns a result dict:

        {
          "side": ..., "roll": ..., "rung": ...,
          "nat20": bool, "nat1": bool,
          "lum_wrongs": ..., "prof_wrongs": ...,
          "wrath": ..., "wrath_state": "calm"|"warning"|"rage",
          "wrath_line": ..., "crossed": None|"warning"|"rage",
        }

    "crossed" names a wrath threshold this wrong just crossed, so a UI
    can fire its omen exactly once per crossing.
    """
    if side not in SIDES:
        raise ValueError(f"side must be one of {SIDES}, got {side!r}")

    before = state.state
    if side == "lum":
        state.lum_wrongs += 1
    else:
        state.prof_wrongs += 1

    roll = roll_d20(rng)
    after = state.state
    crossed = after if after != before else None

    result = {
        "side": side,
        "roll": roll,
        "rung": rung_for(roll),
        "nat20": roll == 20,
        "nat1": roll == 1,
        "lum_wrongs": state.lum_wrongs,
        "prof_wrongs": state.prof_wrongs,
        "wrath": state.wrath,
        "wrath_state": after,
        "wrath_line": WRATH_LINES[after],
        "crossed": crossed,
    }
    state.history.append(result)
    return result


if __name__ == "__main__":
    demo_rng = random.Random(20261231)
    game = GameState()
    print("Batsu Boss Dice — demo")
    print(f"Start: Lum {game.lum_wrongs} — Professor {game.prof_wrongs} "
          f"(wrath {game.wrath}, {game.state})")
    for side in ("lum", "professor", "lum", "lum", "professor", "lum"):
        r = record_wrong(game, side, rng=demo_rng)
        who = "Lum" if side == "lum" else "Professor"
        tag = " NAT 20!" if r["nat20"] else " NAT 1!" if r["nat1"] else ""
        print(f"{who} was dead wrong -> rolled {r['roll']}{tag}: {r['rung']} "
              f"| tally {r['lum_wrongs']}-{r['prof_wrongs']} "
              f"| wrath {r['wrath']} ({r['wrath_state']})")
    print(f"Final: {WRATH_LINES[game.state]}")
