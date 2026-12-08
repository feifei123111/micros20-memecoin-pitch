#!/usr/bin/env python3
"""One-Line Memecoin Pitch.

Writes one sentence (at most 160 characters) to /output/entry.txt,
pitching an invented memecoin with a completely straight face. Gate:
UTF-8 text of 1 to 160 characters, not only white space. No coin is
bought, sold or promoted; the coin is made up.
"""

import os

def build_entry():
    """Assemble the pitch from name and line.

    The name and the pitch need each other: REGRET only works because
    the pitch sells hindsight as its utility, with a straight face.
    """
    name = "REGRET ($RGRT)"
    pitch = (
        "the memecoin that guarantees you will wish you had bought more, "
        "or less, because its only utility is hindsight."
    )
    return f"{name}: {pitch}"


def main():
    entry = build_entry()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(entry)
    print(f"Wrote {len(entry)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()
