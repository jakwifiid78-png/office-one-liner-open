"""Office one-liner entry: writes exactly one joke line to /output/entry.txt.

The program takes no input and needs no network. The harness runs it in a
sandbox and gates /output/entry.txt as a single short line.
"""

import os

LINE = "I cleaned my desk for the client visit, and by lunch IT disabled my badge — apparently a tidy desk here reads as a resignation."
# One spoken line, no trailing newline: the gate counts the raw bytes.


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
