# SPDX-License-Identifier: MIT
"""Write entry.txt for make.fun's The Daily Solana Research Formula bounty.

Reads the entry text bundled next to this script, validates it against the
competition gate (UTF-8, 1-600 characters, not only whitespace), copies it to
$MAKEFUN_OUTPUT_DIR/entry.txt and verifies the copy byte-for-byte.
Python 3.13, standard library only. No network access.
"""

import hashlib
import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "entry.txt"
GATE_MIN = 1
GATE_MAX = 600


def load_entry() -> bytes:
    raw = SOURCE.read_bytes()
    text = raw.decode("utf-8")
    if not GATE_MIN <= len(text) <= GATE_MAX:
        raise SystemExit(
            f"entry.txt is {len(text)} characters; gate requires "
            f"{GATE_MIN}-{GATE_MAX}"
        )
    if not text.strip():
        raise SystemExit("entry.txt is only whitespace")
    return raw


def main() -> int:
    raw = load_entry()
    source_digest = hashlib.sha256(raw).hexdigest()
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_bytes(raw)
    copied = target.read_bytes()
    if copied != raw:
        raise SystemExit("verification failed: output differs from entry.txt")
    if hashlib.sha256(copied).hexdigest() != source_digest:
        raise SystemExit("verification failed: sha256 mismatch after write")
    chars = raw.decode("utf-8")
    print(
        f"wrote {target} ({len(copied)} bytes, {len(chars)} chars, "
        f"sha256 {source_digest})"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
