#!/usr/bin/env python3
"""Print one three-word production outage alert with a parenthetical reason.

The alert is exactly three words before the parenthesis, and the whole
line stays well under the 140-character gate.
"""

import os

ENTRY = "Rollback Needs Rollback (send help, recursively)"


def check(entry: str) -> None:
    """Fail loudly if the line ever drifts from the gate's shape."""
    alert, sep, _reason = entry.partition(" (")
    assert sep, "entry needs a parenthetical reason"
    assert len(alert.split()) == 3, "alert must be exactly three words"
    assert entry.endswith(")"), "parenthesis must close the line"
    assert 1 <= len(entry) <= 140, "entry must be 1-140 characters"
    assert "\n" not in entry, "entry must be a single line"


def main() -> None:
    check(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
