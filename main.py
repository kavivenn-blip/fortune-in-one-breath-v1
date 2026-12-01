#!/usr/bin/env python3
"""Write one fortune-cookie sentence for a human living in 2026.

The fortune was chosen by a paired tournament over 31 fresh candidates
(see the build notes beside this repository). The program only writes the
chosen text: no network, no randomness, no input files.
"""

import os

FORTUNE = "What the year takes from you, it returns as two people who already love you."
MAX_CHARS = 80
OUTPUT_PATH = os.environ.get("OUTPUT_PATH", "/output/entry.txt")


def check_fortune(text):
    """Refuse to write a fortune the sealed gate would reject."""
    if not text or not text.strip():
        raise ValueError("fortune must not be blank")
    if len(text) > MAX_CHARS:
        raise ValueError("fortune is %d characters, over the 80 limit" % len(text))
    return text


def main():
    text = check_fortune(FORTUNE)
    out_dir = os.path.dirname(OUTPUT_PATH) or "."
    os.makedirs(out_dir, exist_ok=True)
    os.chmod(out_dir, 0o755)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
