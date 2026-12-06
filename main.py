#!/usr/bin/env python3
"""What You'd Do With Your Last $100 - make.fun entry.

Writes a single line (at most 280 characters) saying exactly what the
entrant would spend their last $100 on and why, to /output/entry.txt.
Standard library only; no network, no environment secrets, no input files.
"""

import os
import stat

ENTRY = (
    "$48 on a sack of rice, beans and cooking oil from the wholesale market, "
    "$32 on my mother's blood-pressure tablets, $20 on the bus fare to take "
    "her to the clinic \u2014 because she's been splitting her pills in half "
    "to make them last, and rent can wait a week but her heart can't."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = ENTRY
    if not (1 <= len(text) <= 280):
        raise ValueError("entry must be 1 to 280 characters, got %d" % len(text))
    if not text.strip():
        raise ValueError("entry must not be only white space")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    tmp_path = OUTPUT_PATH + ".tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    os.chmod(tmp_path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    os.replace(tmp_path, OUTPUT_PATH)
    os.chmod(OUTPUT_PATH, 0o644)
    with open(OUTPUT_PATH, "r", encoding="utf-8") as handle:
        written = handle.read()
    if written != text:
        raise ValueError("written entry does not match the intended text")


if __name__ == "__main__":
    main()
