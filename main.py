"""A navigation voice that refuses to admit it is lost.

This little program speaks in the voice of a car GPS unit that has just
guided its driver somewhere completely wrong and could not be happier
about it. It stays calm, it stays polite, and it treats the wrong
destination as a brand-new fact of life instead of a mistake. The one
line it produces is the whole entry: the GPS announces arrival, names
the place, and quietly rewrites what "home" means.
"""

import os
import stat
import sys

ENTRY = "You have reached your destination: a cornfield, 43 miles from home. I have updated your home address to this cornfield."

OUTPUT_DIR = "/output"
OUTPUT_PATH = "/output/entry.txt"


def check_entry(text):
    """Make sure the line is fit to hand to the judges."""
    if not text:
        raise ValueError("entry must not be empty")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= 200:
        raise ValueError("entry must be 1-200 characters long")
    text.encode("utf-8")


def main():
    check_entry(ENTRY)
    payload = ENTRY.encode("utf-8")

    os.makedirs(OUTPUT_DIR, exist_ok=True)

    with open(OUTPUT_PATH, "wb") as handle:
        handle.write(payload)

    os.chmod(OUTPUT_PATH, 0o644)

    with open(OUTPUT_PATH, "rb") as handle:
        written_back = handle.read()
    if written_back != payload:
        raise RuntimeError("entry.txt does not match the entry text")

    mode = stat.S_IMODE(os.stat(OUTPUT_PATH).st_mode)
    print(f"OK: wrote {len(ENTRY)} characters to {OUTPUT_PATH} (mode {mode:04o})")
    print(ENTRY)
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (ValueError, RuntimeError, OSError) as problem:
        print(f"error: {problem}", file=sys.stderr)
        sys.exit(1)
