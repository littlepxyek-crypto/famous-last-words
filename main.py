"""Famous Last Words Before Prod Breaks — entry writer.

Writes the single entry line to entry.txt inside the output directory
($MAKEFUN_OUTPUT_DIR when set, otherwise /output). The line is checked
before writing: it must be non-empty, a single line, and 1-140
characters long. After writing, the file is read back and compared
byte-for-byte so a truncated or altered write fails loudly.
"""

import os
import sys

ENTRY = (
    "Feature flag's at 100% and I deleted the old code path in the "
    "same commit. Rollback is just a concept now."
)

MAX_CHARS = 140


def validate(text):
    if not text or not text.strip():
        raise ValueError("entry is empty")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError("entry exceeds 140 characters")


def main():
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    payload = ENTRY.encode("utf-8")
    with open(path, "wb") as fh:
        fh.write(payload)
    with open(path, "rb") as fh:
        written = fh.read()
    if written != payload:
        print("read-back mismatch", file=sys.stderr)
        return 1
    if written.endswith(b"\n"):
        print("unexpected trailing newline", file=sys.stderr)
        return 1
    print(f"wrote {len(ENTRY)} characters to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
