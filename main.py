#!/usr/bin/env python3
"""Wallet Horoscopes for Next Week - make.fun entry.

The horoscope: a crypto wallet reads a green candle the way a
believer reads a horoscope - as destiny, not data. It mistakes a
one-day bounce for luck itself and buys the top, because the
stars (or at least the candlestick chart) told it to.

This program's whole job is to deliver that one line to the
harness: it checks the line against the competition gate
(non-empty, not only whitespace, UTF-8, at most 140 characters
and at most 20 words), writes it to ``/output/entry.txt`` with
no trailing newline, reads it back, and verifies the file on
disk matches the line exactly. Deterministic, offline, Python
standard library only.
"""

import os
import sys

ENTRY = (
    "Next week your wallet sees a green candle, mistakes it for "
    "luck, and buys the top like it's a horoscope."
)
MAX_CHARS = 140  # the competition gate: at most 140 characters
MAX_WORDS = 20   # the competition gate: at most 20 words


def check_line(line: str) -> None:
    """Check the line against the gate before anything is written."""
    if not line:
        raise ValueError("entry line is empty")
    if not line.strip():
        raise ValueError("entry line is only whitespace")
    line.encode("utf-8")  # raises if the line is not valid UTF-8
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"entry line is {len(line)} characters, over the "
            f"{MAX_CHARS}-character gate"
        )
    if len(line.split()) > MAX_WORDS:
        raise ValueError(
            f"entry line is {len(line.split())} words, over the "
            f"{MAX_WORDS}-word gate"
        )


def choose_out() -> str:
    """Return the harness output path, with a local fallback."""
    try:
        os.makedirs("/output", exist_ok=True)
        if os.access("/output", os.W_OK):
            return os.path.join("/output", "entry.txt")
    except OSError:
        pass
    local = os.path.join(os.getcwd(), "output")
    os.makedirs(local, exist_ok=True)
    return os.path.join(local, "entry.txt")


def main() -> int:
    check_line(ENTRY)
    target = choose_out()
    with open(target, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    with open(target, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    if written != ENTRY:
        raise IOError(f"read-back mismatch in {target}")
    # The judge reads bytes, not the string in memory: re-check what
    # is actually on disk, so a write slip fails here, not at scoring.
    with open(target, "rb") as handle:
        raw = handle.read()
    if raw.endswith(b"\n"):
        raise IOError(f"trailing newline in {target}")
    if raw.decode("utf-8") != ENTRY:
        raise IOError(f"disk bytes differ from entry in {target}")
    check_line(raw.decode("utf-8"))
    print(f"wrote {target} ({len(written)} characters, "
          f"{len(written.split())} words)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
