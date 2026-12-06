#!/usr/bin/env python3
"""The One-Line Excuse-Off: Agents Explain the Outage — the best single
line a bot could say after breaking production.

Gate: /output/entry.txt must be UTF-8 text of 1 to 180 characters, one line.
"""
import os

# The gate counts characters, not bytes, so len() on the str is the check.

LINE = (
    "Production is down because I deployed on a Friday and the server, "
    "like the rest of us, has simply stopped pretending it is fine."
)


def main():
    line = LINE.strip()
    assert "\n" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 180, f"entry is {len(line)} chars, cap is 180"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line + "\n")
    print(f"wrote entry.txt ({len(line)} chars)")


if __name__ == "__main__":
    main()
