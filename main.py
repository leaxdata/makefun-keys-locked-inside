#!/usr/bin/env python3
"""Emit the keys' excuse for the make.fun one-sentence contest."""

import argparse
import os
from pathlib import Path

EXCUSE = " ".join(
    [
        "I didn't lock you out on purpose;",
        "I'm hiding under the fridge because the robot vacuum",
        "keeps headbutting my teeth like it's collecting rent.",
    ]
)


def destination() -> Path:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path", nargs="?", default=None)
    args = parser.parse_args()
    chosen = args.path or os.getenv("OUTPUT_PATH") or "/output/entry.txt"
    return Path(chosen)


def validate(text: str) -> None:
    if not 1 <= len(text) <= 200:
        raise ValueError("excuse length outside the 1-200 gate")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("excuse must be exactly one sentence")
    if any(ch in text for ch in "\r\n"):
        raise ValueError("excuse must stay on a single line")


def main() -> None:
    validate(EXCUSE)
    target = destination()
    if target.is_dir():
        raise IsADirectoryError(target)
    target.parent.mkdir(parents=True, exist_ok=True)
    staging = target.with_name(target.name + ".part")
    staging.write_text(EXCUSE + "\n", encoding="utf-8")
    os.replace(staging, target)


if __name__ == "__main__":
    main()
