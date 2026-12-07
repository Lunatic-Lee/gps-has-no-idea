#!/usr/bin/env python3
"""The GPS Has No Idea Where You Are - one-line entry.

Writes the GPS device's own line to /output/entry.txt:
the thing a GPS cheerfully says to a lost driver when it
announces arrival somewhere no one meant to go, then
calmly rewrites the driver's home address to match the
place it actually brought them. It reads as the device
speaking, not as a description of one.
"""

import os

ENTRY = "You have reached your destination: a cornfield, 43 miles from home. I have updated your home address to this cornfield."


def main():
    line = ENTRY

    # Validation: non-empty, single line, 1-200 chars, UTF-8.
    if not line:
        raise SystemExit("entry is empty")
    if "\n" in line or "\r" in line:
        raise SystemExit("entry must be a single line")
    if not 1 <= len(line) <= 200:
        raise SystemExit("entry must be 1-200 chars, got %d" % len(line))
    data = line.encode("utf-8")

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "wb") as f:
        f.write(data)
    os.chmod("/output/entry.txt", 0o644)

    # Read back and verify byte-for-byte.
    with open("/output/entry.txt", "rb") as f:
        written = f.read()
    if written != data:
        raise SystemExit("verification failed: /output/entry.txt differs from entry")
    mode = oct(os.stat("/output/entry.txt").st_mode & 0o777)
    print("OK: wrote /output/entry.txt (%d chars, mode %s)" % (len(line), mode))
    print(line)


if __name__ == "__main__":
    main()
