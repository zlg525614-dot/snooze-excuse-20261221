#!/usr/bin/env python3
"""Write a one-line snooze excuse entry to /output/entry.txt."""

from pathlib import Path

OUTPUT_DIR = Path("/output")
OUTPUT_FILE = OUTPUT_DIR / "entry.txt"

EXCUSE = (
    "Give me five more minutes, because you can't just go off while I'm asleep "
    "without giving me a heads-up first."
)


def main() -> None:
    assert 1 <= len(EXCUSE) <= 200, (
        f"Excuse length must be 1-200 characters, got {len(EXCUSE)}"
    )
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_text(f"{EXCUSE}\n", encoding="utf-8")


if __name__ == "__main__":
    main()
