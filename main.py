"""Write the one-line excuse entry to entry.txt."""

import os
from pathlib import Path

EXCUSE = (
    "Sorry I'm late; I arrived 20 minutes early, panicked, "
    "and drove home to leave again properly."
)


def output_directory():
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured)
    return Path(__file__).resolve().parent


def main():
    # The gate accepts one UTF-8 line of 1 to 200 characters.
    assert 1 <= len(EXCUSE) <= 200
    assert "\n" not in EXCUSE
    destination = output_directory()
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
