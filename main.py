#!/usr/bin/env python3
"""Where the GPS Finally Gives Up — entry program.

Writes a single line (104 characters) to /output/entry.txt: the thing a
navigation device says out loud at the moment it finally gives up on you.
"""

import os

LINE = "Your destination is 3 minutes away. It has been 3 minutes away for 45 minutes. I am now legally a radio."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)

if __name__ == "__main__":
    main()
