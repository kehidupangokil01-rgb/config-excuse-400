#!/usr/bin/env python3
"""Print the one-line excuse for a 400-line config file."""

import os
from pathlib import Path

ENTRY = (
    "Hello world printed naked once and HR booked a 47-minute meeting, "
    "so 399 lines are now its dress code and one line says hello."
)
MAX_CHARS = 300


def write_entry() -> Path:
    candidates = []
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        candidates.append(Path(configured))
    candidates.extend([Path("/output"), Path("output")])

    last_error = None
    for directory in candidates:
        try:
            directory.mkdir(parents=True, exist_ok=True)
            destination = directory / "entry.txt"
            destination.write_text(ENTRY + "\n", encoding="utf-8")
            return destination
        except OSError as error:
            last_error = error
    raise last_error


def main() -> None:
    assert ENTRY
    assert "\n" not in ENTRY
    assert len(ENTRY) <= MAX_CHARS
    assert "399 lines" in ENTRY
    assert "47-minute meeting" in ENTRY
    assert "one line says hello" in ENTRY
    write_entry()
    print(ENTRY)


if __name__ == "__main__":
    main()
