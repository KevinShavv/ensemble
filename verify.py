#!/usr/bin/env python3
"""Verify downloaded Ensemble files against SHA256SUMS.txt.

Usage:
    python verify.py [download_directory]

Compares the SHA256 of each file listed in SHA256SUMS.txt against the
published digest. Exits 0 if all match, 1 on any mismatch or missing file.
This proves the file you downloaded is byte-identical to the published
original. It does NOT prove authorship or protect against a repackaged
binary signed by someone else.
"""

import hashlib
import os
import sys

LIST = "SHA256SUMS.txt"
CHUNK = 1 << 20


def verify(directory):
    list_path = os.path.join(directory, LIST)
    if not os.path.exists(list_path):
        print(f"FAIL: {list_path} not found")
        return 1

    failures = 0
    checked = 0
    with open(list_path, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            parts = line.split(None, 1)
            if len(parts) != 2:
                print(f"SKIP malformed line: {line}")
                continue
            expected, name = parts[0].lower(), parts[1].lstrip("*")
            path = os.path.join(directory, name)

            if not os.path.exists(path):
                print(f"MISSING  {name}")
                failures += 1
                continue

            h = hashlib.sha256()
            with open(path, "rb") as fp:
                while True:
                    chunk = fp.read(CHUNK)
                    if not chunk:
                        break
                    h.update(chunk)
            actual = h.hexdigest()
            checked += 1
            if actual == expected:
                print(f"OK       {name}")
            else:
                print(f"MISMATCH {name}")
                print(f"  expected {expected}")
                print(f"  actual   {actual}")
                failures += 1

    print(f"\n{checked} checked, {failures} failed")
    return 1 if failures else 0


if __name__ == "__main__":
    target = sys.argv[1] if len(sys.argv) > 1 else "."
    sys.exit(verify(target))
