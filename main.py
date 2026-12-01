#!/usr/bin/env python3
"""One-Line Tech Roast entry.

Writes a single roasting line about a software update to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt in the sandbox).
"""

import os
import sys

LINE = (
    "My laptop spent 47 minutes updating to fix one bug, "
    "then proudly introduced three new ones and a subscription."
)


def main() -> int:
    text = LINE.strip()
    if not (1 <= len(text) <= 160):
        print(f"entry must be 1-160 chars, got {len(text)}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(path, 0o644)
    print(f"wrote {len(text)} chars to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
