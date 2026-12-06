#!/usr/bin/env python3
"""Quantum One-Liner Sprint — one line of quantum comedy: a quantum
computer answers in superposition, then bills for both answers. Writes
the line to $MAKEFUN_OUTPUT_DIR/entry.txt (fallback /output/entry.txt).
Stdlib only, no network, no reads outside this repository."""

import os

LINE = (
    "I asked the quantum computer if my code works. It said yes and no "
    "\u2014 then billed me for both answers."
)


def main() -> None:
    # The gate requires exactly one line of 1-280 characters, no newline
    # inside the line itself.
    assert 1 <= len(LINE) <= 280, f"line is {len(LINE)} chars"
    assert "\n" not in LINE and "\r" not in LINE, "line must be single-line"
    assert LINE.strip(), "line must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(f"{LINE} ({len(LINE)} chars) -> {path}")


if __name__ == "__main__":
    main()
