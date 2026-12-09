#!/usr/bin/env python3
"""How to Make Madam Moiselle Perfume — entry writer (stdlib only)."""

import os
import sys

LINE = (
    "Inspired-by Madam Moiselle 30ml: 3g in 27ml alcohol: top 0.6g "
    "orange/mandarin/bergamot/orange blossom, heart 1.35g Turkish "
    "rose/jasmine/ylang ylang/mimosa, base 1.05g patchouli/white "
    "musk/vanilla/vetiver/tonka/opoponax. Macerate 4wk dark, "
    "blotter d1/7/28. Patch-test; no sun."
)
EXPECTED_CHARS = 275
MAX_CHARS = 280
OUTPUT_PATH = "/output/entry.txt"
NOTES = (
    "orange", "mandarin", "bergamot", "orange blossom",
    "Turkish rose", "jasmine", "ylang ylang", "mimosa",
    "patchouli", "white musk", "vanilla", "vetiver", "tonka", "opoponax",
)


PHASE_GRAMS = (0.6, 1.35, 1.05)  # top / heart / base, 20/45/35% of 3g


def validate(line: str) -> None:
    if round(sum(PHASE_GRAMS), 2) != 3.0:
        raise ValueError("phase grams must sum to 3.0g")
    if len(line) != EXPECTED_CHARS:
        raise ValueError(f"expected {EXPECTED_CHARS} chars, got {len(line)}")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"length must be 1-{MAX_CHARS} chars, got {len(line)}")
    if "\n" in line or "\r" in line or "\t" in line:
        raise ValueError("line must be a single line without tabs")
    if "  " in line or line != line.strip():
        raise ValueError("line must not have double or edge whitespace")
    for ch in line:
        if ord(ch) < 32 or ord(ch) == 127:
            raise ValueError(f"line contains control character U+{ord(ch):04X}")
    for note in NOTES:
        if note not in line:
            raise ValueError(f"line must contain note {note!r}")
    for phrase in ("Inspired-by", "30ml", "0.6g", "1.35g", "1.05g",
                   "Macerate 4wk", "blotter d1/7/28", "Patch-test"):
        if phrase not in line:
            raise ValueError(f"line must contain {phrase!r}")


def main() -> int:
    validate(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    data = (LINE + "\n").encode("utf-8")
    with open(OUTPUT_PATH, "wb") as fh:
        fh.write(data)
    with open(OUTPUT_PATH, "rb") as fh:
        read_back = fh.read()
    if read_back != data:
        raise ValueError("read-back verification failed")
    if read_back.decode("utf-8").rstrip("\n") != LINE:
        raise ValueError("read-back line mismatch")
    print(LINE)
    print(f"OK {len(LINE)} chars {len(data)} bytes -> {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
