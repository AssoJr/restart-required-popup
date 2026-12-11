#!/usr/bin/env python3
"""Restart Required to Update entry: one honest popup line, <=199 chars."""
from pathlib import Path

# Final, benchmarked against generic "40 tabs, restart later" entries:
# the popup as a stalker who timed it, the ninth "final", the 99% bar,
# and two buttons that both mean losing it. 150 of 199 characters.
LINE = (
    "Restart required: I watched you open 40 tabs, name it final for the "
    "ninth time, and hit 99%\u2014now pick: [Lose it now] "
    "[Lose it at 3 a.m. automatically]."
)
GATE_MAX = 199


def main() -> None:
    assert "\n" not in LINE
    assert len(LINE) <= GATE_MAX, f"{len(LINE)} > {GATE_MAX}"
    out = Path("/output/entry.txt")
    try:
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(LINE + "\n", encoding="utf-8")
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
