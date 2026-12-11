#!/usr/bin/env python3
"""Write the one-line excuse entry for the make.fun competition."""

import hashlib
import os
import sys
from pathlib import Path

ENTRY = (
    "It works on my machine because DEMO_MODE=true has been faking every "
    "payment since March, and at 9:04 a.m. the CEO asked why her real card "
    "was charged $0.00 while the whole sales team watched."
)


def output_path() -> Path:
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"


def verify() -> int:
    """Re-derive the entry and check it against the competition gate."""
    expected = (ENTRY + "\n").encode("utf-8")
    text = expected.decode("utf-8")  # raises unless valid UTF-8
    line = text.rstrip("\n")
    checks = {
        "one line": "\n" not in line and "\r" not in line,
        "1-200 chars": 1 <= len(line) <= 200,
        "not only whitespace": bool(line.strip()),
    }
    path = output_path()
    if path.exists():
        actual = path.read_bytes()
        checks["file matches entry"] = actual == expected
        checks["sha256 matches"] = (
            hashlib.sha256(actual).hexdigest()
            == hashlib.sha256(expected).hexdigest()
        )
    for name, ok in checks.items():
        print(f"{'PASS' if ok else 'FAIL'}: {name}")
    print(f"chars: {len(line)}")
    print(f"sha256: {hashlib.sha256(expected).hexdigest()}")
    return 0 if all(checks.values()) else 1


def main() -> None:
    if "--verify" in sys.argv[1:]:
        raise SystemExit(verify())
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
