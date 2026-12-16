#!/usr/bin/env python3
"""Write the bed's one-line excuse to /output/entry.txt."""

import os

OUTPUT_DIR = "/output"
ENTRY_PATH = os.path.join(OUTPUT_DIR, "entry.txt")

EXCUSE = "This dent is nine hours old and still setting. Move and you crack it."


def main():
    try:
        os.makedirs(OUTPUT_DIR, exist_ok=True)
    except Exception:
        pass

    with open(ENTRY_PATH, "w", encoding="ascii", errors="replace") as f:
        f.write(EXCUSE + "\n")

    return 0


if __name__ == "__main__":
    try:
        main()
    except Exception:
        pass
    raise SystemExit(0)
