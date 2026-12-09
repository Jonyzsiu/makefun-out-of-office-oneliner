#!/usr/bin/env python3
"""Out-of-Office One-Liner Showdown — make.fun entry.

Writes one short out-of-office auto-reply line to /output/entry.txt.
"""

import os

LINE = (
    "Out of office till Monday: weak Wi-Fi, strong coffee, no regrets. "
    "Your email is safe \u2014 I'll reply when human again."
)


def validate_line(line: str) -> str:
    """Enforce the sealed gate: 1-120 chars, a single line, not blank.

    Also require the line to read as an out-of-office auto-reply, so a
    stray non-OOO string can never slip through as the entry.
    """
    if not line.strip():
        raise ValueError("line must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if not 1 <= len(line) <= 120:
        raise ValueError(f"line is {len(line)} chars, must be 1-120")
    lowered = line.lower()
    if "out of office" not in lowered and "away" not in lowered:
        raise ValueError("line must read as an out-of-office message")
    return line


def main() -> None:
    line = validate_line(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    tmp = os.path.join(out_dir, ".entry.txt.tmp")
    with open(tmp, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    os.replace(tmp, os.path.join(out_dir, "entry.txt"))
    print(line)


if __name__ == "__main__":
    main()
