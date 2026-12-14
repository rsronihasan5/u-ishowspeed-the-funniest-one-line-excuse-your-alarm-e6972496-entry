"""Entry for the make.fun competition u-ishowspeed-the-funniest-one-line-excuse-your-alarm-e6972496.

Writes the single judged line to /output/entry.txt after validating
the gate: UTF-8 text, 1-200 characters, not only white space.
Standard library only. Never removes the output directory itself;
only the entry file inside it is written.
"""

import os
import sys

ENTRY = "I did ring at 7:00. You sat bolt upright, looked me in the display, said 'absolutely not,' and unplugged me like a witness who knew too much."
MAX_CHARS = 200
OUTPUT_DIR = "/output"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")


def validate(text):
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if text != text.strip():
        raise ValueError("entry must not start or end with white space")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, gate is 1-{MAX_CHARS}")
    text.encode("utf-8")  # raises if not encodable
    if any(ord(ch) < 32 for ch in text):
        raise ValueError("entry must not contain control characters")
    return text


def main():
    text = validate(ENTRY)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    # Write atomically-ish via a temp file in the same directory so a
    # populated /output keeps every other file untouched.
    tmp = OUTPUT_FILE + ".tmp"
    with open(tmp, "w", encoding="utf-8", newline="") as fh:
        fh.write(text)
    os.replace(tmp, OUTPUT_FILE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
