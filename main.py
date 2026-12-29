#!/usr/bin/env python3
"""Write the one-sentence keys-locked-inside excuse entry."""

import os
import sys
from pathlib import Path

SENTENCE = (
    "I didn't lock you out on purpose; I'm hiding under the fridge "
    "because the robot vacuum keeps headbutting my teeth like it's "
    "collecting rent."
)


def main() -> None:
    assert 1 <= len(SENTENCE) <= 200, "entry must be 1-200 characters"
    assert "\n" not in SENTENCE and "\r" not in SENTENCE, "one line only"
    assert SENTENCE[-1] in ".!?", "entry must end with punctuation"
    assert not any(mark in SENTENCE[:-1] for mark in ".!?"), (
        "entry must contain exactly one terminal punctuation mark"
    )

    output_path = (
        sys.argv[1]
        if len(sys.argv) > 1
        else os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    )
    path = Path(output_path)
    if path.is_dir():
        raise IsADirectoryError(f"output path is a directory: {path}")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(SENTENCE + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
