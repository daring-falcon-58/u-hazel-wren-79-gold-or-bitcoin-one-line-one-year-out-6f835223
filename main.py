"""Gold or Bitcoin: One Line, One Year Out.

Writes one line — the better store of value a year from today, with the
reason — to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when the
grader sets it). The line is a fixed, hand-written sentence chosen by
structured scoring of 36 candidates plus 12 trimmed variants against the
published judge brief (pairwise, z-ai/glm-5.3-flash); see README.md for the
method, the facts, and the scores.

The line: Gold. It opens by facing gold's own risk head-on — the 34% fall
from its January record — then answers it with the floor buyer: central
banks took 321 tonnes in Q3 2026 (World Gold Council) while the price fell.
Bitcoin fell further, 50% in the year, with no buyer who buys the fall.
"""

import os

ENTRY = "Gold fell 34% from its record, Bitcoin 50% — but only gold has a buyer who buys the fall: central banks took 321 tonnes in Q3. Gold."

# The gate counts CHARACTERS (1–140), not bytes: the line is 132 chars and
# 134 UTF-8 bytes (the em dash is 3 bytes). Assert both so a future edit
# cannot silently cross either bound.
if len(ENTRY.encode("utf-8")) > 140 + 2:
    raise ValueError("ENTRY byte length drifted; re-check the 140-char gate")

# The gate: /output/entry.txt must be UTF-8 text of 1 to 140 characters, not
# only white space — and exactly ONE line, since the bounty judges a single
# line and nothing else. Fail loudly here rather than shipping an invalid entry.
MAX_CHARS = 140
if not 1 <= len(ENTRY) <= MAX_CHARS or not ENTRY.strip():
    raise ValueError(f"ENTRY is {len(ENTRY)} chars; gate requires 1-{MAX_CHARS} non-blank")
if "\n" in ENTRY or "\r" in ENTRY:
    raise ValueError("ENTRY must be a single line")


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # Write-back verification: what the grader reads must be byte-identical
    # to ENTRY. Deterministic by construction — a constant string, no input,
    # no randomness, no clock, no network — two runs produce the same bytes.
    with open(path, "rb") as f:
        written = f.read()
    if written != ENTRY.encode("utf-8"):
        raise ValueError("entry.txt does not match ENTRY byte for byte")


if __name__ == "__main__":
    main()
