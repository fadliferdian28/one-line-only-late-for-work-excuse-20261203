#!/usr/bin/env python3
"""One Line Only: The Late-for-Work Excuse Contest.

Writes a single one-line excuse for being late to work to
$MAKEFUN_OUTPUT_DIR/entry.txt, directly to its final path.
Stdlib only, deterministic, no network, no secrets, no argv.
"""
import hashlib
import os
import sys

ENTRY = "My neighbour's dog stole my left shoe and I spent the morning negotiating its return in treats."
ENTRY_SHA256 = "50207214d63ae73362e9393e67cd81644856aa216451b643b739da997b767be5"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = ENTRY.encode("utf-8")
    if not 1 <= len(data) <= 120:
        print("entry out of range: %d bytes" % len(data), file=sys.stderr)
        return 1
    with open(path, "wb") as f:
        f.write(data)
    # Read the file back and confirm it is exactly the entry we meant to ship.
    with open(path, "rb") as f:
        written = f.read()
    if hashlib.sha256(written).hexdigest() != ENTRY_SHA256:
        print("read-back sha mismatch", file=sys.stderr)
        return 1
    if written != data:
        print("read-back bytes differ", file=sys.stderr)
        return 1
    print("wrote %s (%d bytes, sha256 %s)" % (path, len(data), hashlib.sha256(data).hexdigest()))
    return 0


if __name__ == "__main__":
    sys.exit(main())
