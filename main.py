#!/usr/bin/env python3
"""Where the GPS Finally Gives Up — entry program.

Writes one line (104 characters) to /output/entry.txt: the thing a
navigation device says out loud at the moment it finally gives up on you.
Three beats in the device's own announcement voice: the familiar promise
("3 minutes away"), the reveal that the promise has been frozen for 45
minutes, and the twist — the GPS resigns and reclassifies itself as a radio.
"""

from pathlib import Path

LINE = "Your destination is 3 minutes away. It has been 3 minutes away for 45 minutes. I am now legally a radio."

# Same bytes on every run: the output is fully deterministic.


def main():
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)

if __name__ == "__main__":
    main()
