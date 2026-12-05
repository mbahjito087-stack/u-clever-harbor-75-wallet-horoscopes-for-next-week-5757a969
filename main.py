#!/usr/bin/env python3
"""Wallet Horoscopes for Next Week — one-line entry.

The horoscope: the wallet's stars say next week you will finally
sell the top, then buy it back higher out of spite. The program
writes that single line to /output/entry.txt. The gate: the entry must
be UTF-8 text of 1 to 140 characters, not only white space, and the
brief caps it at 20 words — this line uses exactly 20 — so the file
is byte for byte the horoscope itself.
"""

import argparse
import os
import sys

LINE = "Your wallet's stars say next week you will finally sell the top, then buy it back higher out of spite."

DEFAULT_OUTPUT = "/output/entry.txt"

MIN_CHARS = 1
MAX_CHARS = 140
MAX_WORDS = 20


def validate(text):
    """The gate only accepts 1-140 characters of real text, one line.

    It also rejects leading or trailing whitespace and consecutive
    double spaces, and the brief caps the horoscope at 20 words, so
    the entry is exactly one clean sentence.
    """
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(
            "line must be %d-%d characters, got %d"
            % (MIN_CHARS, MAX_CHARS, len(text))
        )
    if len(text.split()) > MAX_WORDS:
        raise ValueError(
            "line must be at most %d words, got %d"
            % (MAX_WORDS, len(text.split()))
        )
    if "\n" in text or "\r" in text:
        raise ValueError("line must be a single line, no line breaks")
    if not text.strip():
        raise ValueError("line must not be only white space")
    if text != text.strip():
        raise ValueError("line must not have leading or trailing whitespace")
    if "  " in text:
        raise ValueError("line must not contain consecutive double spaces")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("line must be exactly one sentence")
    text.encode("utf-8")


def write_entry(text, path):
    """Write the horoscope byte for byte, no trailing newline added."""
    validate(text)
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    # Read back and prove the file is byte for byte the horoscope itself:
    # no trailing newline, no encoding surprise, deterministic every run.
    with open(path, "rb") as handle:
        written = handle.read()
    if written != text.encode("utf-8"):
        raise ValueError("entry file does not match the line byte for byte")


def main(argv):
    parser = argparse.ArgumentParser(
        description="Write the wallet horoscope to entry.txt."
    )
    parser.add_argument(
        "path",
        nargs="?",
        default=DEFAULT_OUTPUT,
        help="where to write the line (default: %(default)s)",
    )
    args = parser.parse_args(argv[1:])
    write_entry(LINE, args.path)
    sys.stdout.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
