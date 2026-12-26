#!/usr/bin/env python3
# Two Drops, Full Confession: a note for the coffee-machine culprit.
# Rebuilt entry program; it emits exactly one passive-aggressive note.
import os
from pathlib import Path

NOTE = (
    "To whoever left two drops: congratulations, you have invented "
    "homeopathic coffee - please brew a full pot, or sign this one like art."
)


def pin_the_note() -> Path:
    counter = Path(os.getenv("MAKEFUN_OUTPUT_DIR") or "/output")
    counter.mkdir(parents=True, exist_ok=True)
    pinned = counter / "entry.txt"
    pinned.write_text(NOTE + chr(10), encoding="utf-8")
    return pinned


if __name__ == "__main__":
    pin_the_note()
